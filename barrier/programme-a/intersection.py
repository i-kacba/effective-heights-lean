"""Emit Singular input for the supported rank-three and rank-five packet examples."""

import argparse


def ideal(rank, family):
    roots = [[f"g{r}{c}" for c in range(3)] for r in range(3)]
    roots[0][0] = "1"
    rows = ["(" + "+".join(f"{a}^3" for a in row) + ")" for row in roots]
    cols = ["(" + "+".join(f"{a}^3" for a in col) + ")" for col in zip(*roots)]
    equations = [f"{s}-{rows[0]}" for s in rows[1:] + cols[1:]]

    def row_products(r, table):
        s, t = ((r+1) % 3, (r+2) % 3)
        return [f"({table[s][c]}*{table[t][c]})" for c in ((r+1)%3, (r+2)%3, r)]

    packets = [row_products(r, roots) for r in range(3)]
    if rank == 5:
        packets += [row_products(c, list(zip(*roots))) for c in range(2)]
    for a, b, c in packets:
        if family == "conic":
            equations.append(f"{c}*({a}+{b})-{a}^2-{a}*{b}-{b}^2")
        elif family == "torsion-cubic":
            equations.append(f"{b}^3-({c}-{a})^2*({c}+{a})")
        elif family == "torsion-quartic":
            equations.append(f"({a}^2+{a}*{b}+{b}^2)^2-({a}+{b})*{c}^3")

    a, b, c = packets[0]
    discriminant = f"({a}^3-{b}^3-{c}^3)^2-4*{b}^3*{c}^3"
    variables = [root for row in roots for root in row if root != "1"]
    return variables, equations, discriminant


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, choices=(3, 5))
    parser.add_argument("family", choices=("conic", "torsion-cubic", "torsion-quartic"))
    parser.add_argument("--characteristic", default=0, type=int)
    args = parser.parse_args()
    variables, equations, discriminant = ideal(args.rank, args.family)
    print('LIB "elim.lib";')
    print(f"ring R={args.characteristic},({','.join(variables)}),dp;")
    print(f"ideal I={','.join(equations)};")
    print(f"poly nonzero=({discriminant})*{'*'.join(variables)};")
    print('ideal G=std(I); "dimension before saturation",dim(G);')
    print('ideal J=sat(G,ideal(nonzero))[1]; "dimension on the chart",dim(std(J));')
    print("quit;")
