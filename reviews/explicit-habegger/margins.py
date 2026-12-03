"""Referee recomputation of sections 2 and 3 of classical/explicit-habegger (own code).

1. Cotrees of K_{3,3} (complements of spanning trees) and the coordinate-set statistics
   u_I = #{cotrees B in I},  v_I = sum_B C(|B cap I|, 3)  for |I| = s; sharp minima theta_s = min u_I/v_I.
2. Identity (2) det(P_U)_{J,J} = sum_{I superset J} |det U_I|^2 and ratio (3) on random complex frames;
   bound (4) on random complex matrices with prescribed singular values.
3. Rounding (section 3): for a random 'point Gram matrix' H of rank 9-s, an orthonormal frame U of its kernel,
   Phi = Eisenstein rounding of Q U: tr(Phi H Phi^*) <= 3 s tr(H), singular values within Q +- sqrt(3s),
   entries in the box |a|,|b| <= 46.
Run: python margins.py   (numpy not needed; uses mpmath matrices)
"""
from itertools import combinations
from fractions import Fraction
from math import comb
import random
import cmath
import mpmath as mp

mp.mp.dps = 30
random.seed(5)
EDGES = [(a, 3 + b) for a in range(3) for b in range(3)]


def is_spanning_tree(es):
    parent = list(range(6))
    def f(u):
        while parent[u] != u:
            u = parent[u]
        return u
    for k in es:
        u, v = f(EDGES[k][0]), f(EDGES[k][1])
        if u == v:
            return False
        parent[u] = v
    return len(es) == 5

COT = [frozenset(B) for B in combinations(range(9), 4) if is_spanning_tree(set(range(9)) - set(B))]
assert len(COT) == 81

def uv(I):
    I = set(I)
    return sum(B <= I for B in COT), sum(comb(len(B & I), 3) for B in COT)

print("1. coordinate s-sets: (u_I, v_I): multiplicity, and the sharp minimum of u/v")
theta = {}
for s in (4, 5, 6, 7, 8):
    stats = {}
    for I in combinations(range(9), s):
        stats[uv(I)] = stats.get(uv(I), 0) + 1
    vals = [Fraction(u, v) for (u, v) in stats if v]
    theta[s] = min(vals)
    print(f"   s={s}: {dict(sorted(stats.items()))}  min u/v = {theta[s]}")
assert theta[6] == Fraction(4, 37) and theta[7] == Fraction(7, 44) and theta[5] == 0
# frozen crosses at s = 5: one row plus one column of the mark array (cells (a,*) and (*,b))
crosses = [set(3*a + j for j in range(3)) | set(3*i + b for i in range(3)) for a in range(3) for b in range(3)]
assert all(len(c) == 5 and uv(c) == (0, 32) for c in crosses)
print("   s=5: the nine frozen crosses (row a + column b) have (u,v) = (0,32): margin zero, as claimed")
for s in (6, 7):
    print(f"   s={s}: min u_I = {min(uv(I)[0] for I in combinations(range(9), s))}")

# helpers ------------------------------------------------------------------------------------
def rand_c():
    return mp.mpc(random.gauss(0, 1), random.gauss(0, 1))

def orthonormal_rows(s, n=9):
    rows = []
    while len(rows) < s:
        v = [rand_c() for _ in range(n)]
        for r in rows:
            c = sum(v[j]*mp.conj(r[j]) for j in range(n))
            v = [v[j] - c*r[j] for j in range(n)]
        nv = mp.sqrt(sum(abs(x)**2 for x in v))
        rows.append([x/nv for x in v])
    return rows

def principal_minor(G, J):
    return mp.re(mp.det(mp.matrix([[G[i][j] for j in J] for i in J]))) if J else mp.mpf(1)

def S(G, i):
    return sum(principal_minor(G, J) for B in COT for J in combinations(sorted(B), i))

print("2. identity (2), ratio (3) and bound (4) on random frames and matrices")
for s in (6, 7):
    worst = mp.inf
    for trial in range(30):
        U = orthonormal_rows(s)
        P = [[sum(mp.conj(U[k][i])*U[k][j] for k in range(s)) for j in range(9)] for i in range(9)]
        p = {I: abs(mp.det(mp.matrix([[U[k][j] for j in I] for k in range(s)])))**2
             for I in combinations(range(9), s)}
        assert abs(sum(p.values()) - 1) < 1e-20
        for J in [(0,), (2, 5), (1, 4, 8), (0, 3, 4, 7)]:
            lhs = principal_minor(P, J)
            rhs = sum(v for I, v in p.items() if set(J) <= set(I))
            assert abs(lhs - rhs) < 1e-20, (lhs, rhs)
        S4, S3 = S(P, 4), S(P, 3)
        ratio = S4/S3
        avg = sum(v*uv(I)[0] for I, v in p.items())/sum(v*uv(I)[1] for I, v in p.items())
        assert abs(ratio - avg) < 1e-18
        worst = min(worst, ratio)
    assert worst >= mp.mpf(theta[s].numerator)/theta[s].denominator
    # bound (4): Phi = diag(sigma) U' with sigma in [a,b]
    a, b = mp.mpf(35), mp.mpf(45)
    worst4 = mp.inf
    for trial in range(10):
        U = orthonormal_rows(s)
        W = orthonormal_rows(s, s)
        sig = [a + (b - a)*random.random() for _ in range(s)]
        Phi = [[sum(W[r][k]*sig[k]*U[k][j] for k in range(s)) for j in range(9)] for r in range(s)]
        G = [[sum(mp.conj(Phi[k][i])*Phi[k][j] for k in range(s)) for j in range(9)] for i in range(9)]
        r4 = S(G, 4)/S(G, 3)
        assert r4 >= mp.mpf(theta[s].numerator)/theta[s].denominator*a**8/b**6
        worst4 = min(worst4, r4/(a**8/b**6))
    print(f"   s={s}: (2) and (3) hold on 30 random frames; min S4/S3 = {float(worst):.4f} >= theta = {float(theta[s]):.4f};"
          f" (4) holds on 10 random Phi (min ratio/(a^8/b^6) = {float(worst4):.4f})")

print("3. rounding at Q = 40")
OMEGA = cmath.exp(2j*cmath.pi/3)
def eis_round(z):
    best = None
    a0 = round(z.real + z.imag/3**0.5)   # z = a + b*omega: b = 2 Im z/sqrt3, a = Re z + b/2
    b0 = round(2*z.imag/3**0.5)
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            a, b = a0 + da, b0 + db
            w = a + b*OMEGA
            d = abs(z - w)
            if best is None or d < best[0]:
                best = (d, a, b, w)
    return best

for s in (6, 7):
    Q = 40
    worst_gap, worst_sv, worst_box, worst_err = 0, 0, 0, 0
    for trial in range(40):
        r = 9 - s
        Vm = [[complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(9)] for _ in range(r)]
        # frame rows u with u H u^* = 0, H = V^* V
        rows = [list(v) for v in Vm]   # u H u^* = sum_k |<u, V_k>|^2, so the frame is orthogonal to the rows V_k
        basis = []
        for v in rows + [[complex(1 if i == j else 0) for i in range(9)] for j in range(9)]:
            v = list(v)
            for e in basis:
                c = sum(v[i]*e[i].conjugate() for i in range(9))
                v = [v[i] - c*e[i] for i in range(9)]
            n = sum(abs(x)**2 for x in v)**0.5
            if n > 1e-9:
                basis.append([x/n for x in v])
        U = basis[r:r + s]
        H = [[sum(Vm[k][i].conjugate()*Vm[k][j] for k in range(r)) for j in range(9)] for i in range(9)]
        Phi, box, err = [], 0, 0
        for k in range(s):
            row = []
            for j in range(9):
                d, a, b, w = eis_round(Q*U[k][j])
                box = max(box, abs(a), abs(b)); err = max(err, d)
                row.append(w)
            Phi.append(row)
        trH = sum(H[i][i].real for i in range(9))
        val = sum((sum(Phi[k][i]*H[i][j]*Phi[k][j].conjugate() for i in range(9) for j in range(9))).real
                  for k in range(s))
        worst_gap = max(worst_gap, val/trH)
        sv = mp.svd_c(mp.matrix(Phi), compute_uv=False)
        worst_sv = max(worst_sv, max(abs(float(x) - Q) for x in sv))
        worst_box, worst_err = max(worst_box, box), max(worst_err, err)
    assert worst_gap <= 3*s and worst_sv <= (3*s)**0.5 and worst_box <= 46 and worst_err <= 3**-0.5 + 1e-12
    print(f"   s={s}: max tr(Phi H Phi*)/tr H = {worst_gap:.3f} <= 3s = {3*s}; max |sigma - 40| = {worst_sv:.3f} <= sqrt(3s) = {(3*s)**0.5:.3f};"
          f" max entry |a|,|b| = {worst_box} <= 46; max rounding error {worst_err:.4f} <= 1/sqrt3")
print("all section 2-3 checks passed")
