"""Independent recomputation of the numerical chain of classical/rank2-effective/PART2.md.

Run: nice -n 19 python3 -B part2_check.py

All quantities are upper bounds computed with exact integers; log10 values are printed for reading.
Each step is written from the inequality it rests on, not copied from part2_bounds.py.
"""
from math import comb, gcd, log, log10, ceil
from itertools import product

M = 3**9 - 1                 # Segre ambient dimension
LOG2 = 0.6931471806          # used only inside generous integer margins
C0 = 20000                   # Viada Thm 2.2 constant, < 13,643 for every use here (see arithmetic.py)


def lg(n):
    return log10(n) if n > 0 else float("-inf")


def chain(deg_bound, label):
    """Run the PART2 chain with a given curve-degree bound D (PART2 uses D = 10^11)."""
    D = deg_bound
    out = {}
    # (7): one packet hyperplane cuts A+zeta properly; Bezout with Zhang heights
    #   h2(H) <= 5M, h2(A+zeta) <= 3 * 9 * tors * deg A; tors = 6 (prior) or 10.6 (Viada Prop 2.1 + coordinate change)
    tors = 11
    deg_A = min(D, 648 * 4320**2)                     # Segre degree of the surface translate
    H = deg_A * (5 * M + 27 * tors + C0)
    out["h2(C) [H_*]"] = H
    # slices L1 = t L0, t < 10^34: h2(slice) <= M (log(t+1) + 5)
    t_max = 10**34
    h_slice = M * (ceil(log(t_max + 1)) + 5)
    S = D * h_slice + H + C0 * D
    out["sample point h2 [S_*]"] = S
    # number of t needed: D (L0 exceptions) + D^3 (conjugate avoidance) + 16 D^2 + 1 (samples) + 1
    assert D + D**3 + 16 * D**2 + 2 < t_max
    # field F_C = F_0(Q_0): degree <= 288 D^2
    m = 288 * D**2
    # primitive element: N_gen <= M + 75 generators of height <= S, coefficients <= (#embedding pairs) ~ m^2
    coef = m * m
    h_alpha = (M + 75) * (S + ceil(log(coef))) + ceil(log(M + 75))
    # log rd(F_C) <= (m-1) log 2 + 2 (m-1) h(a alpha), h(a alpha) <= (m+1) h(alpha)
    log_rd = m + 2 * (m - 1) * (m + 1) * h_alpha
    out["log rd(F_C)"] = log_rd
    # plane models: bidegrees m,mt <= D, n,nt <= 3D; sample coordinates: h(x) = 3 log t, h(y~) <= 6 S + small
    h_x = 3 * ceil(log(t_max))
    h_y = 6 * S + 200
    columns = (D + 1) * (3 * D + 1)
    row = D * h_x + 3 * D * h_y                       # m h(x) + n h(y): rows are monomials x^a y^b
    h_f = (columns - 1) * row + columns * ceil(log(columns))   # cofactors: sum of row heights + log((N-1)!)
    out["h_p(f) plane model"] = h_f
    # exceptional x: roots of f_n * Res_Y(f, f_Y); degree <= 2nm, height <= 2n (h_f + log terms)
    n = 3 * D
    h_exc_poly = 2 * n * (h_f + 3 * ceil(log(10 * D)))
    h_root = h_exc_poly + 1
    h2_exc = H + D * (M * (h_root // 3 + 6) + C0)
    out["exceptional point h2"] = h2_exc
    # Chevalley-Weil (Bilu-Strambi-Surroca Thm 1.3)
    mm, mt, nn, nt = D, D, 3 * D, 3 * D
    Om = mm * nn**2 * (h_f + 2 * mm + 2 * nn)
    Omt = mt * nt**2 * (h_f + 2 * mt + 2 * nt)
    Ups = 2 * nt * (mt * h_f + mm * h_f)
    W = 400 * (Om + Omt) + 2 * Ups + 6 * mm * nt**2
    out["W (BSS)"] = W
    log_d = 6 * (log_rd + W)                          # log|d| <= 6 log rd(Q(mu6, d^(1/6))) <= 6 (log rd(F_C) + W)
    out["log|d|"] = log_d
    out["log Z (<= 10 log|d|)"] = 10 * log_d
    out["log Z at exceptions"] = h2_exc // 2 + 7
    print(f"--- {label}: curve degree bound D = 10^{lg(D):.3f}")
    for k, v in out.items():
        print(f"  {k:28s} < 10^{lg(v):.2f}")
    share = 400 * (Om + Omt) / W
    print(f"  share of 400(Omega+Omega~) in W: {share:.6f};  log rd(F_C)/W = {log_rd / W:.1e}")
    return out


paper = chain(10**11, "PART2 constants")
assert paper["log|d|"] < 10**94 and paper["log Z (<= 10 log|d|)"] < 10**95
assert paper["log Z at exceptions"] < 10**86
tight = chain(648 * 4320**2, "actual surface-degree bound 648*4320^2")

# ---------------------------------------------------------------- direction and offset counts
def primitive_triples_mobius(N):
    sieve = [True] * (N + 1)
    primes = []
    for p in range(2, N + 1):
        if sieve[p]:
            primes.append(p)
            for k in range(p * p, N + 1, p):
                sieve[k] = False
    mu = [1] * (N + 1)
    for p in primes:
        for k in range(p, N + 1, p):
            mu[k] = -mu[k]
        for k in range(p * p, N + 1, p * p):
            mu[k] = 0
    total = sum(mu[k] * ((2 * (N // k) + 1) ** 3 - 1 - 6 * (N // k)) for k in range(1, N + 1))
    return total // 2

def primitive_triples_brute(N):
    c = 0
    for v in product(range(-N, N + 1), repeat=3):
        if sum(x != 0 for x in v) >= 2 and gcd(*v) == 1:
            c += 1
    return c // 2

for N in (1, 2, 3, 5, 8):
    assert primitive_triples_mobius(N) == primitive_triples_brute(N), N
support3 = comb(9, 2) + comb(9, 3) * primitive_triples_mobius(4320)
print("directions supported on <= 3 positions:", support3)
assert support3 == 22_541_291_853_564

menu_generic = 3**7 + 3 * (2**7 - 1)              # F^7 union three <T>^7, pairwise meeting in 0
menu_4 = 3 * 6**7 - 3 * 3**7 + 3**7               # three (F+<T>)^7, all pairwise and triple intersections F^7
menu_m27 = 3 * 3**7 - 3 + 1                        # three non-flex order-3 subgroups, pairwise meeting in 0
assert (menu_generic, menu_4, menu_m27, menu_4 + menu_m27 - 1) == (2568, 835434, 6559, 841992)
dirs = 36 * 4320 * 8641**14
entries = dirs * 841992 * 648 * 4320**2
print(f"indexed curve entries < 10^{lg(entries):.2f}")
assert entries < 10**77
print("all checks passed")
