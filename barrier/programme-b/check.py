"""Recompute the relation bounds and shortest vectors in the archived rational spans.

Requires Python 3 and PARI/GP (set GP to its executable if necessary).
With no arguments, replay the primitive packets recorded in grid_samples.csv.
To start from the original audit, give --forms grid_pairs.gp --grams grid_pairs.out.
The shortest-vector search uses exact rational arithmetic on decimal Gram entries.
"""
import argparse
import ast
import csv
import math
import os
import re
import statistics
import subprocess
from fractions import Fraction as Q
from pathlib import Path


def shortest(matrix):
    """LDL transpose, then enumerate the entire ellipsoid below a diagonal entry."""
    n = len(matrix)
    lower = [[Q(i == j) for j in range(n)] for i in range(n)]
    diag = []
    for j in range(n):
        diag.append(matrix[j][j] - sum(lower[j][i] ** 2 * diag[i] for i in range(j)))
        assert diag[j] > 0
        for k in range(j + 1, n):
            residual = matrix[k][j] - sum(lower[j][i] * lower[k][i] * diag[i] for i in range(j))
            lower[k][j] = residual / diag[j]
    best = min(matrix[i][i] for i in range(n))
    index = next(i for i in range(n) if matrix[i][i] == best)
    witness = tuple(int(i == index) for i in range(n))
    z = [0] * n

    def visit(i, used):
        nonlocal best, witness
        if i < 0:
            if 0 < used < best:
                best, witness = used, tuple(z)
            return
        shift = sum((lower[k][i] * z[k] for k in range(i + 1, n)), Q(0))
        left, den = shift.numerator, shift.denominator
        sq = (best - used) * den**2 / diag[i]
        if sq < 0:
            return
        bound = math.isqrt(sq.numerator // sq.denominator)
        for t in range(-((left + bound) // den), (bound - left) // den + 1):
            z[i] = t
            visit(i - 1, used + diag[i] * (t + shift) ** 2)

    visit(n - 1, Q(0))
    return float(best), witness


def primitive(a):
    g = math.gcd(*a)
    return tuple(x // g for x in a)


def discr(line):
    a, b, c = line
    return (a**3 - b**3 - c**3) ** 2 - 4 * (b * c) ** 3


def gp(lines):
    proc = subprocess.run([os.environ.get("GP", "gp"), "-fq"], input="\n".join(lines) + "\n",
                          capture_output=True, text=True, check=True)
    if "***" in proc.stderr:
        raise ValueError(proc.stderr)
    return proc.stdout.splitlines()


def gram_archive(path):
    result = {}
    for line in path.read_text().splitlines():
        name, raw = line.split(" ", 1)
        result[name.split(":")[0]] = [
            [Q(x.replace(" ", "")) for x in row.split(", ")] for row in re.findall(r"\[([^\[\]]+)\]~", raw)]
    return result


def lattice_counts():
    hermite_powers = (1, 1, Q(4, 3), 2, 4, 8, Q(64, 3), 64, 256)
    for r in range(2, 9):
        bound = math.isqrt(int(hermite_powers[r] * 97**r))
        print("rank", r, "coefficient bound", bound)
        if 4 <= r <= 6:
            spheres = [1] + [0] * 96
            for _ in range(r):
                spheres = [sum(spheres[n-j*j] for j in range(-math.isqrt(n), math.isqrt(n)+1))
                           for n in range(97)]
            upper = 4 * math.comb(9, r) * 3**(r*(9-r)) * bound**9
            print("  norm-ball size", sum(spheres), "candidate ceiling digits", len(str(upper)))


def assess(lines, scales, matrix, keep):
    points, tdata = [], []
    for line in lines:
        D = discr(line)
        s = scales[D]
        d = D // s**6
        a, b, c = line
        for u, v in [(b, c), (c, a), (a, b)]:
            x = Q(4 * u * v, s**2)
            den = math.isqrt(x.denominator)
            assert den**2 == x.denominator
            points.append(den)
        tdata.append((max(map(abs, line)), s, D))
    assert len({D // s**6 for _, s, D in tdata}) == 1
    H, s, D = max(tdata)  # maximal primitive packet height, ties by scale
    rho = math.log(H) - math.log(abs(D)) / 6
    g = math.gcd(*points)
    F = math.log(g)
    wild = abs(16 * d)
    while (u := math.gcd(wild, g)) > 1:
        wild //= u
    K = F + math.log(abs(16 * d) // wild) / 6
    residual = math.log(s) - F
    T = max(1, math.log(abs(d))/6, F)
    regime = "good" if max(residual, rho) <= T else ("finite" if residual >= rho else "real")
    bound = (math.log(H) + math.log(5)/6 + math.log(3)/3) / max(
        .074, math.log(abs(d))/36-.265, K-.354)
    h = float(max(row[i] for i, row in enumerate(matrix)))
    sub = [[matrix[i][j] for j in keep] for i in keep]
    mu, v = shortest(sub)
    assert h/mu <= bound + 1e-8
    return [h, mu, h/mu, bound, d, s, F, residual, rho, regime, " ".join(map(str, v))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forms", type=Path)
    parser.add_argument("--grams", type=Path)
    parser.add_argument("--table", type=Path, default=Path(__file__).with_name("grid_samples.csv"))
    args = parser.parse_args()
    if bool(args.forms) != bool(args.grams):
        parser.error("--forms and --grams must be supplied together")
    lattice_counts()
    pairs = {}
    if args.forms:
        grams = gram_archive(args.grams)
        for line in args.forms.read_text().splitlines():
            if m := re.fullmatch(r'gr\((-?\d+),(\[[^\]]+\]),(\[[^\]]+\]),"(g\d+):[^"]+"\);', line):
                if m[4] in grams:
                    pairs[m[4]] = tuple(primitive(ast.literal_eval(m[j])) for j in (2, 3))
    else:
        grams = {}
        with args.table.open() as f:
            for row in csv.DictReader(f):
                pairs[row["id"]] = tuple(tuple(map(int, row[col].split())) for col in ("line1", "line2"))
    examples = {"cyclic": ((1,-2,-3),), "finite": ((1,1,25),), "real": ((10464,10464,1),)}
    for a, b in ((7,9),(44,71),(101,1000),(1009,1013),(10007,3),(100003,100019),
                 (1000003,7),(2**20,3**13)):
        examples[f"conic-{a}-{b}"] = (primitive((a*(a+b), b*(a+b), a*a+a*b+b*b)),)
    inputs = dict(pairs, **examples)
    unique = dict.fromkeys(discr(line) for lns in inputs.values() for line in lns)
    sf = ["default(nbthreads,1);", "sf(D)={my(m=factor(abs(D)));prod(i=1,matsize(m)[1],m[i,1]^(m[i,2]\\6))};"]
    scales = dict(zip(unique, map(int, gp(sf + [f"print(sf({D}));" for D in unique])), strict=True))
    setup = ["default(nbthreads,1);", "default(realprecision,38);",
             "marks(l,s)={my(a=l[1],b=l[2],c=l[3]);vector(3,i,[4*l[i%3+1]*l[(i+1)%3+1]/s^2,4*(2*l[i]^3-a^3-b^3-c^3)/s^3])};",
             "gr(d,P)={my(E=ellinit([0,0,0,0,16*d]),v,M=ellminimalmodel(E,&v));P=apply(q->ellchangepoint(q,v),P);matrix(#P,#P,i,j,ellheight(M,P[i],P[j])/2)};"]
    jobs, commands = {}, []
    for name, lns in inputs.items():
        if name in grams or lns in jobs:
            continue
        jobs[lns] = None
        D = discr(lns[0])
        calls = [f"marks({list(line)},{scales[discr(line)]})" for line in lns]
        points = calls[0] if len(calls) == 1 else f"concat({','.join(calls)})"
        commands.append(f"print(gr({D//scales[D]**6},{points}));")
    for name, (line,) in examples.items():
        D = discr(line)
        s = scales[D]
        if name == "cyclic":
            eq = "ellmul(E,P[1],2)==P[2] && ellmul(E,P[1],3)==P[3]"
        elif name.startswith("conic"):
            eq = "elladd(E,P[1],P[2])==P[3]"
        else:
            eq = "P[1]==P[2]"
        commands.append(f'E=ellinit([0,0,0,0,{16*(D//s**6)}]);P=marks({list(line)},{s});if(!({eq}),error("relation"));')
    for lns, raw in zip(jobs, gp(setup + commands), strict=True):
        jobs[lns] = [[Q(value.replace(" ", "")) for value in row.strip().split(", ")] for row in raw[1:-1].split(";")]
    headers = ["h", "mu", "ratio", "upper", "d", "s", "F", "S", "rho", "regime", "shortest_word"]
    results = []
    for name, lns in inputs.items():
        matrix = grams[name] if name in grams else jobs[lns]
        if name in pairs:
            # Raw packet ordering can permute the shared mark; remove its repeated row.
            idx = []
            for j, row in enumerate(matrix):
                if row not in [matrix[i] for i in idx]:
                    idx.append(j)
            assert len(idx) == 5
        elif name == "cyclic":
            idx = [0]  # the other points are twice and three times this point
        elif name.startswith("conic"):
            idx = [0,1]  # third mark equals their sum
        else:
            idx = [0,2]  # first two marks agree
        vals = assess(lns, scales, matrix, idx)
        if name in pairs:
            results.append([name, *[" ".join(map(str, l)) for l in lns], *vals])
        else:
            print(name, dict(zip(headers, vals)))
    if args.forms:
        with args.table.open("w") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["id", "line1", "line2", *headers])
            writer.writerows(results)
    else:
        with args.table.open() as f:
            for record, new in zip(csv.DictReader(f), results, strict=True):
                assert record["id"] == new[0]
                for i, col in enumerate(headers, start=3):
                    if col in ("d", "s"):
                        assert int(record[col]) == new[i]
                    elif col in ("regime", "shortest_word"):
                        assert record[col] == new[i]
                    else:
                        assert abs(float(record[col]) - new[i]) < 1e-8
    print("grid count:", len(results), "unique primitive pairs:", len(set(pairs.values())))
    for i, col in enumerate(headers[:4], start=3):
        data = [v[i] for v in results]
        print(col, min(data), statistics.median(data), max(data))
    print("grid regimes:", {k:sum(v[-2] == k for v in results) for k in ("good","finite","real")})


if __name__ == "__main__":
    main()

