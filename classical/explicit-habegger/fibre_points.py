"""Check the identity-target fibre of row 229 in the Part 4 plane chart."""

import argparse
from ast import literal_eval
import subprocess

from fibre_plane import basis_weights, dimension, plane


ROWS = (78, 80, 81, 84, 86, 88, 96, 98, 112, 170, 172, 229)


def singular_polynomial(poly):
    return str(poly).replace("**", "^")


def singular_basis(equations, open_factors, executable):
    generators = ",".join(singular_polynomial(p) for p in equations)
    factors = sorted({str(p): p for p in open_factors}.values(),
                     key=lambda p: (p.total_degree(), str(p)))
    saturation = "\n".join(
        f"list satResult=sat(J,ideal({singular_polynomial(f)})); J=satResult[1];"
        for f in factors if not f.is_constant()
    )
    commands = f"""
ring hring=0,(t,z,w),dp;
LIB "elim.lib";
LIB "modstd.lib";
ideal J={generators};
J=modStd(homog(J,w),1);
ring r=0,(t,z),dp;
map dehom=hring,t,z,1;
ideal J=std(dehom(J));
if (dim(J)>0) {{ ERROR("dehomogenized basis has positive dimension"); }}
{saturation}
ring s=0,(t,z),lp;
option(redSB);
ideal G=std(imap(r,J));
print("BASIS");
print(G);
print("END");
quit;
"""
    run = subprocess.run(
        [executable, "-q"], input=commands, capture_output=True, text=True, check=True
    )
    assert not run.stderr and "?" not in run.stdout, (run.stdout, run.stderr)
    return run.stdout.split("BASIS\n", 1)[1].split("\nEND", 1)[0].strip().rstrip(",")


def read_boards(path):
    boards = []
    with open(path) as lines:
        for line in lines:
            if line.startswith("("):
                boards.append(literal_eval(line))
            if line.startswith("delta 4 "):
                break
    assert len(boards) == 283, len(boards)
    return boards


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="delta-four-only output of local_screen")
    parser.add_argument("row", nargs="*", type=int, default=(229,))
    parser.add_argument("--singular", default="Singular")
    args = parser.parse_args()
    boards = read_boards(args.input)
    for row in args.row:
        board = boards[row]
        weights = basis_weights(board)
        status, data = dimension(*plane(weights))
        if status == "empty":
            print(row, "1", flush=True)
            continue
        assert status == "finite-or-empty", (row, status)
        equations, factors = data
        equations.sort(key=lambda f: f.total_degree())
        print(row, [f.total_degree() for f in equations], weights, flush=True)
        print(singular_basis(equations, factors, args.singular), flush=True)


if __name__ == "__main__":
    main()
