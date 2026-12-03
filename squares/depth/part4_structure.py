#!/usr/bin/env python3
"""Relation curves: irreducibility, norms, and the constants of the explicit size profile
(squares/depth/PART4.md, sections 1, 2 and 3).

Self-contained (cypari2 and python-flint only).  For a word c = (c_-, c_0, c_+) it rebuilds the Kummer
relation among the abscissae of [c_i]P_i on E_1 : y^2 = x^3 - x, with x(P_i) = (1 + i s)/d, d = D/m, s = S/m,
factors it over Q, and reports

  * the factors that are not sides (d, s, 1 +- s, 1 +- d), with degrees and multiplicities:
    Irr(c) holds when there is exactly one, and its degree is 2W - 2 - z (the degree PROVED for the reduced
    relation curve in PART4, Theorem 4.1); then that factor is F_c and Gamma_c is irreducible over Q;
  * log |F_c|_1, log |F_c|_oo, F_c(1,0,0), the partial degrees;
  * eta_c = 4 n log 2 + 2 log(n+1) + log |F_c|_1, the constant of the height comparison (Theorem 4.2),
    sigma_c = the least slack of the content rows of the size model at the profile, and
    L_0(c) = 5000 n eta_c / sigma_c^2;
  * the bound  log |F_c|_1 <= 2 n log 2 + log 28 + 2 W log 2 + 2 sum beta(c_i)  (Lemma 2.3), for comparison.

It also prints beta(n) = log max(|phi_n|_1, |psi_n^2|_1) for n <= --beta (x([n]P) = phi_n/psi_n^2), and the
discriminant of the quartic of the side D = 0 as a polynomial in the word.

    python3 -B squares/depth/part4_structure.py                    # the 16 words of Part 3 and (3,2,9): under a minute
    python3 -B squares/depth/part4_structure.py --words "6,1,7"    # one more word; these did not finish in 400 s
"""
from argparse import ArgumentParser
from math import log, sqrt
import resource
import sys
import time

from cypari2 import Pari
from flint import fmpz_mpoly_ctx

PARI = Pari()
PARI.default("nbthreads", 1)
PARI.allocatemem(64 * 10**6, 10**9, silent=True)
E = PARI.ellinit([-1, 0])
RING = fmpz_mpoly_ctx.get(("d", "s"))
D, S = RING.gens()
ONE = RING.constant(1)
ZERO = RING.constant(0)
SIDES = {"d": D, "s": S, "1+s": ONE + S, "1-s": ONE - S, "1+d": ONE + D, "1-d": ONE - D}
SQ3 = sqrt(3.0)


def xn(n):
    P, Q = E.ellxn(n)
    return [int(a) for a in P.Vec()], [int(a) for a in Q.Vec()]


def division_map(n, index):
    num, den = xn(n)
    degree = len(num) - 1
    x = ONE + index * S

    def homogenize(cs):
        return sum((c * x ** (len(cs) - 1 - j) * D ** (degree - (len(cs) - 1 - j)) for j, c in enumerate(cs) if c), ZERO)
    return homogenize(num), homogenize(den)


def kummer(c):
    (a, A), (b, B), (e, Ee) = (division_map(n, i) for i, n in zip((-1, 0, 1), c))
    total = a * B * Ee + A * b * Ee + A * B * e
    pairs = a * b * Ee + a * B * e + A * b * e + A * B * Ee
    return pairs ** 2 - 4 * total * a * b * e


def zeros(c):
    return sum(1 for em in (1, -1) for ep in (1, -1) if c[1] + em * c[0] + ep * c[2] == 0)


def side_name(f):
    for name, g in SIDES.items():
        if f == g or f == -g:
            return name
    return None


def beta(n):
    num, den = xn(n)
    return log(max(sum(abs(a) for a in num), sum(abs(a) for a in den)))


def sigma_content(c):
    """Least slack (units of L) of the rows of the size model that involve only contents, at the profile."""
    W, z = sum(x * x for x in c), zeros(c)
    n = 2 * W - 2 - z
    out = []
    for i in range(3):
        j, k = [t for t in range(3) if t != i]
        rest = c[j] ** 2 + c[k] ** 2
        out.append((2 * rest - 2) / n)                      # h_i >= (sigma - 2 K_S)/6
        if rest >= 3:
            out.append((2 * rest - 4) / n)                  # K_D <= h_i (an identity when rest = 2)
        ck = abs(c[i])                                      # K_D <= (h_j + h_k)/(sqrt3 |c_i|)
        out.append((2 * rest + 4 * ck * ck - 2 * z - (4 - z) * SQ3 * ck) / (SQ3 * ck * n))
    return min(out)


def report(c, t_start, budget):
    t0 = time.time()
    W, z = sum(x * x for x in c), zeros(c)
    n = 2 * W - 2 - z
    _, factors = kummer(c).factor()
    sides, others = {}, []
    for f, k in factors:
        name = side_name(f)
        if name:
            sides[name] = k
        else:
            others.append((f, k))
    irr = len(others) == 1 and others[0][0].total_degree() == n
    F = max((f for f, _ in others), key=lambda f: f.total_degree())
    coeffs = [abs(int(v)) for v in F.to_dict().values()]
    l1, loo = log(sum(coeffs)), log(max(coeffs))
    F00 = int(F.to_dict().get((0, 0), 0))
    degs = F.degrees()
    eta = 4 * n * log(2) + 2 * log(n + 1) + l1
    sig = sigma_content(c)
    L0 = 5000 * n * eta / sig ** 2
    bound = 2 * n * log(2) + log(28) + 2 * W * log(2) + 2 * sum(beta(abs(x)) for x in c)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    print(f"{c}: W = {W}, z = {z}, n = {n}; non-side factors (degree, multiplicity): "
          f"{[(f.total_degree(), k) for f, k in others]}; sides: {sides}; Irr: {irr}; "
          f"deg_d, deg_s = {degs[0]}, {degs[1]}; F(1,0,0) = {F00}; log|F|_1 = {l1:.2f}, log|F|_oo = {loo:.2f} "
          f"(Lemma 2.3 bound {bound:.1f}); eta = {eta:.1f}; sigma = {sig:.5f}; L_0 = {L0:.3e}; "
          f"{time.time() - t0:.1f} s, peak {rss:.0f} MB", flush=True)
    return irr and (time.time() - t_start < budget) and rss < 2000


def main():
    ap = ArgumentParser()
    ap.add_argument("--words", default="")
    ap.add_argument("--seconds", type=float, default=400.0)
    ap.add_argument("--beta", type=int, default=74)
    args = ap.parse_args()
    if args.words:
        words = [tuple(int(x) for x in w.split(",")) for w in args.words.split(";")]
    else:
        words = [(1, 1, 2), (1, 2, 3), (1, 3, 2), (2, 1, 3), (1, 1, 4), (1, 4, 1), (1, 3, 4), (1, 4, 3), (2, 3, 1),
                 (2, 3, 5), (2, 5, 3), (1, 6, 5), (3, 4, 7), (3, 7, 4), (2, 5, 7), (1, 7, 6),
                 (3, 2, 9)]
    t_start = time.time()
    bad = []
    for c in words:
        ok = report(c, t_start, args.seconds)
        if not ok:
            bad.append(c)
            if time.time() - t_start >= args.seconds:
                print("time budget reached; stopping")
                break
    print("words for which Irr fails or a limit was reached:", bad)

    if args.beta:
        worst = (0.0, 0)
        rows = []
        for m in range(1, args.beta + 1):
            b = beta(m)
            rows.append((m, b))
            if m >= 2 and b / m ** 2 > worst[0]:
                worst = (b / m ** 2, m)
        print("beta(n) for n = 1..10:", ", ".join(f"{b:.2f}" for _, b in rows[:10]))
        print(f"largest beta(n)/n^2 for 2 <= n <= {args.beta}: {worst[0]:.4f} at n = {worst[1]}; "
              f"beta({args.beta})/n^2 = {rows[-1][1] / args.beta ** 2:.4f}")

    q = PARI("(b^2*(1-s^2)-a^2*(1+s)-c^2*(1-s))^2-4*a^2*c^2*(1-s^2)")
    disc = PARI.poldisc(q, "s")
    print("discriminant in s of the quartic of the side D = 0 (a, b, c = c_-, c_0, c_+):")
    print("  ", PARI.factor(disc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
