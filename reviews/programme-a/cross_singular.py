"""Emit a Singular script: genus of each of the 40 cyclic cubic subcovers of the
frozen cross through seed 1 of small.csv, computed by Singular's normalisation
(normal.lib, genus) in characteristic 32003, then summed (Kani-Rosen).

Usage: python3 cross_singular.py ../../barrier/programme-a/small.csv > cross40.sing
       Singular -q cross40.sing
"""

import csv
import itertools
import sys
from fractions import Fraction

P = 32003


def seed(path, which=1):
    with open(path, newline="") as stream:
        for line in csv.reader(stream):
            idx, *rts = map(int, line)
            if idx != which:
                continue
            g = [[rts[3 * ((r + c) % 3) + (r - c) % 3] for c in range(3)] for r in range(3)]
            hr, hc = next((r, c) for r in range(3) for c in range(3) if g[r][c] < 0)
            return [[g[(r + hr) % 3][(c + hc) % 3] for c in range(3)] for r in range(3)]


g = seed(sys.argv[1])
m = Fraction(g[1][2], g[2][1]); n = Fraction(g[2][2], g[1][1])
a = Fraction(g[1][0] * g[2][0], g[1][1] * g[2][1])
M, N, A = m**3, n**3, a**3


def modp(q):
    return q.numerator * pow(q.denominator, -1, P) % P


Mp, Np, Ap = map(modp, (M, N, A))
# L = j (j+1-N) / (A-(M-1)j); h = j d0^3/(A-(M-1)j); z = (M j^2+(1-MN-A) j+NA)/(A-(M-1)j)
d0c = (Ap - (1 - Mp) * (1 - Np)) % P
den = f"({Ap}-({Mp}-1)*x)"
num = {
    "L": f"x*(x+1-{Np})",
    "j": "x",
    "h": f"{d0c}*x",
    "z": f"({Mp}*x^2+(1-{Mp}*{Np}-{Ap})*x+{Np}*{Ap})",
}
has_den = {"L": 1, "j": 0, "h": 1, "z": 1}
lines = sorted({min(ch, tuple((-c) % 3 for c in ch))
                for ch in itertools.product(range(3), repeat=4) if any(ch)})
assert len(lines) == 40
print('LIB "normal.lib";')
print(f"ring r = {P}, (x,y), dp;")
print("int total = 0; int gg;")
for ch in lines:
    factors = []
    dpow = 0
    for e, key in zip(ch, "Ljhz"):
        if e:
            factors.append(f"({num[key]})^{e}")
            dpow += e * has_den[key]
    # y^3 = num / den^dpow ; multiply by den^(3k) to clear: (y*den^k)^3 = num*den^(3k-dpow)
    k = -(-dpow // 3)
    rhs = "*".join(factors + ([f"{den}^{3 * k - dpow}"] if 3 * k - dpow else []))
    print(f"gg = genus(ideal(y^3 - {rhs})); total = total + gg; \"{ch}\", gg;")
print('"sum of genera (Kani-Rosen):", total;')
print("quit;")
