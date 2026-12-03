"""Direct root-level check of the zero-cell strata of the three-conic scheme (PART2 section 5).

PART2 (conic_boundary.py, value-space case analysis) states: with exactly one zero cell the
stratum has projective dimension at most one (9 patterns); with exactly two zero cells it is
empty (36 patterns).  Here each stratum is computed directly in the root ring of P^8: four
semi-magic cubics, three root quartics c(a+b)-a^2-ab-b^2 (c the diagonal paired product of
each omitted row), the chosen cells set to zero, saturated by the product of the other cells.
Characteristic 32003: a positive-dimensional or nonempty characteristic-zero stratum would
specialise to one of at least the same dimension (closure of a projective scheme over Z_(p)),
so "dimension <= d" or "empty" modulo p implies the same over Q.

Usage: python3 part2_boundary_direct.py [--discriminant] > boundary.sing ; Singular -q boundary.sing
(--discriminant adds the D = 0 stratum with all cells nonzero; that saturation is slow.)
"""

import sys

from itertools import combinations

cells = [f"g{r}{c}" for r in range(3) for c in range(3)]
G = [[f"g{r}{c}" for c in range(3)] for r in range(3)]
rows = [f"({'+'.join(x + '^3' for x in G[r])})" for r in range(3)]
cols = [f"({'+'.join(G[r][c] + '^3' for r in range(3))})" for c in range(3)]
eqs = [f"{rows[1]}-{rows[0]}", f"{rows[2]}-{rows[0]}", f"{cols[1]}-{cols[0]}", f"{cols[2]}-{cols[0]}"]
for r in range(3):
    s, u = [i for i in range(3) if i != r]
    P = [f"({G[s][c]}*{G[u][c]})" for c in range(3)]
    a, b, c = P[(r + 1) % 3], P[(r - 1) % 3], P[r]
    eqs.append(f"{c}*({a}+{b})-{a}^2-{a}*{b}-{b}^2")

print('LIB "elim.lib";')
print(f"ring R=32003,({','.join(cells)}),dp;")
print(f"ideal I0={','.join(eqs)};")
for k in (1, 2):
    for Z in combinations(range(9), k):
        zero = ",".join(cells[i] for i in Z)
        other = "*".join(cells[i] for i in range(9) if i not in Z)
        print(f'ideal J=I0,{zero}; def S=sat(J,{other}); ideal K; '
              f'if(typeof(S)=="list"){{K=S[1];}}else{{K=S;}} kill S; K=std(K); '
              f'"zero cells {zero}: affine cone dimension",dim(K); kill J; kill K;')
# the discriminant stratum with all cells nonzero (written argument in PART2: dimension <= 1)
if "--discriminant" not in sys.argv:
    print("quit;")
    raise SystemExit
P = [f"({G[1][c]}*{G[2][c]})" for c in range(3)]
A, B, C = (f"{x}^3" for x in P)
allcells = "*".join(cells)
print(f'ideal J=I0,({A}-{B}-{C})^2-4*{B}*{C}; def S=sat(J,{allcells}); ideal K; '
      f'if(typeof(S)=="list"){{K=S[1];}}else{{K=S;}} kill S; K=std(K); '
      f'"D = 0 with all cells nonzero: affine cone dimension",dim(K); kill J; kill K;')
print("quit;")
