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


def distinctness_factors(shifts):
    # Work in the four additive shifts x1,x2,y1,y2.
    values = [(int(i==1),int(i==2),int(j==1),int(j==2)) for i in range(3) for j in range(3)]
    differences = set()
    for i, a in enumerate(values):
        for b in values[i+1:]:
            delta = tuple(u-v for u,v in zip(a,b))
            differences.add(max(delta,tuple(-u for u in delta)))
    return ["(" + "+".join(f"({u})*{v}" for u,v in zip(d,shifts) if u) + ")"
            for d in sorted(differences)]


def emit_saturation(factors):
    print('proc remove_closed(ideal I, poly f){')
    print('  def S=sat(I,ideal(f)); if(typeof(S)=="list"){return(S[1]);}return(S);')
    print('}')
    print(f"list forbidden={','.join(factors)};")
    print('poly f;')
    print('for(int i=1;i<=size(forbidden);i++){')
    print('  f=reduce(forbidden[i],J); if(deg(f)>0){J=slimgb(remove_closed(J,f));}')
    print('  else{if(f==0){J=1;break;}}')
    print('  "completed saturation factor",i;')
    print('}')
    print('"dimension on the chart",dim(J); degree(J);')
    print('if(dim(J)==0){"quotient length",vdim(J);}')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rank", type=int, choices=(3, 5))
    parser.add_argument("family", choices=("conic", "torsion-cubic", "torsion-quartic"))
    parser.add_argument("--characteristic", default=0, type=int)
    parser.add_argument("--include-repeats", action="store_true")
    args = parser.parse_args()
    variables, equations, discriminant = ideal(args.rank, args.family)
    print('LIB "elim.lib";')
    print(f"ring R={args.characteristic},({','.join(variables)}),dp;")
    print(f"ideal I={','.join(equations)};")
    factors = variables + [f"({discriminant})"]
    if not args.include_repeats:
        factors += distinctness_factors(("(g22^3-1)", "(g11^3-1)", "(g21^3-1)", "(g12^3-1)"))
    print('"starting first basis";')
    print('ideal J=slimgb(I); "dimension before saturation",dim(J);')
    emit_saturation(factors)
    print("quit;")
