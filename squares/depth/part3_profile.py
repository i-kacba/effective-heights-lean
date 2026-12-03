#!/usr/bin/env python3
"""The leading-order profile of a word, and the size model evaluated at it (squares/depth/PART3.md, sections 1.4, 3).

For a full-support word c = (c_-, c_0, c_+) (magnitudes; the marks are signed so that the relation has
positive coefficients), W = sum c_i^2, signed sums C_eps = c_0 + eps_- c_- + eps_+ c_+, z = number of
zero sums, n = 2W - 2 - z (the degree of the relation curve), the profile in units of L = log e is

    log g_i  = 4 (c_i^2 - 1)/n        row contents                h_i = 1 - 2 (c_i^2 - 1)/n
    log D_K  = 2 (4 - z)/n            D / (g_- g_0 g_+)           K_D = (4 - z)/n
    log N_eps = (C_eps^2 - 4)/n       phase factors, 0 if C_eps = 0
    log g'_j = 2 (2 - z)/n            column contents             K_S = 1 - 3 (2 - z)/n
    log S = log D = 2                 (no archimedean deficit)

The script
  1. checks with exact fractions that the profile satisfies the Gram relation of the size model,
         2 h_i c_i + sum_{j != i} 2 G_ij c_j = 0,     2 G_ij = - sum_eps eps_i eps_j k_eps,   k_eps = log N_eps / 2,
     and the identity  sum_eps C_eps^2 k_eps = W K_S + 2 sum_i c_i^2 h_i;
  2. evaluates every inequality of the size model of squares/depth/phase_lp.py (level 3: all refereed
     inequalities and Theorems A, B of the first report) at the profile, and reports the smallest slack.
     Some rows are equalities at the profile by construction and are left out of the reported slack:
     r_ij <= (2 - sigma)/2 (three rows, 0 <= 0), sum h_i >= 2 + K_D (an identity when log D = 2L), and
     k_eps <= 0 for the phases with |C_eps| <= 2 (the profile has k_eps = 0 there).
     The floor  least height >= K_D,  that is  n Q_min >= 4 - z,  holds for every full-support word:
     n Q(v) >= (2W - 3) |c x v|^2 / W >= 4 - 6/W, and for z = 0, n Q(v) = 2 |c x v|^2 >= 4, with equality
     exactly when two magnitudes are equal; the script counts those words and checks the floor by
     enumeration on the words of the table;
  3. computes the minimum of the limiting height form on the marked lattice,
         n Q(v) = 2 (W |v|^2 - (c.v)^2) - sum over zero phases (sigma.v)^2,     v in Z^3 / Z c,
     by complete enumeration of a box that provably contains a minimal vector;
  4. prints the table of PART3.md, section 3, for the full-support residual words of norm at most --norm;
  5. checks the 43-adic statement for (2,3,5): the root of k(s) = 81 s^3 - 378 s^2 + 1201 s - 840 that is
     3 modulo 43 is 1078 modulo 43^2.

Run from the repository root (numpy and scipy are needed only through phase_lp):
    python3 -B squares/depth/part3_profile.py
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction as Fr
import gzip
from itertools import product
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import phase_lp  # noqa: E402

PH = phase_lp.PH            # (eps_-, 1, eps_+) in the order of the size model
PAIRS = phase_lp.PAIRS


def profile(c):
    W = sum(x * x for x in c)
    Cs = [sum(e * x for e, x in zip(eps, c)) for eps in PH]
    z = sum(1 for C in Cs if C == 0)
    n = 2 * W - 2 - z
    h = [1 - Fr(2 * (x * x - 1), n) for x in c]
    k = [Fr(C * C - 4, 2 * n) if C else Fr(0) for C in Cs]
    return {"W": W, "Cs": Cs, "z": z, "n": n, "h": h, "k": k, "KD": Fr(4 - z, n), "KS": 1 - Fr(3 * (2 - z), n)}


def gram_ok(c, p):
    """Exact check of the kernel equations and of the weighted identity."""
    G2 = {}
    for (i, j) in PAIRS:
        G2[(i, j)] = G2[(j, i)] = -sum(eps[i] * eps[j] * ke for eps, ke in zip(PH, p["k"]))
    for i in range(3):
        if 2 * p["h"][i] * c[i] + sum(G2[(i, j)] * c[j] for j in range(3) if j != i) != 0:
            return False
    if sum(p["k"]) != p["KS"]:
        return False
    lhs = sum(C * C * ke for C, ke in zip(p["Cs"], p["k"]))
    return lhs == p["W"] * p["KS"] + 2 * sum(x * x * hi for x, hi in zip(c, p["h"]))


def model_slack(c, p):
    """Smallest slack of the inequalities of the size model at the profile (negative = violated)."""
    import numpy as np
    x = np.zeros(phase_lp.NV)
    x[phase_lp.H:phase_lp.H + 3] = [float(v) for v in p["h"]]
    x[phase_lp.K:phase_lp.K + 4] = [float(v) for v in p["k"]]
    x[phase_lp.KD] = float(p["KD"])
    x[phase_lp.SG] = 2.0
    A_eq, b_eq, A_ub, b_ub, bounds = phase_lp.build(c, phase_lp.SIGNS[0], 3)
    eq = float(np.max(np.abs(A_eq @ x - b_eq)))
    sl = b_ub - A_ub @ x
    tight = [2, 3, 4, 11]                   # rows that are equalities at the profile by construction
    for r in range(len(b_ub)):              # k_eps <= 0 for |C_eps| <= 2
        nz = np.nonzero(A_ub[r])[0]
        if len(nz) == 1 and phase_lp.K <= nz[0] < phase_lp.K + 4 and A_ub[r][nz[0]] == 1 and b_ub[r] == 0:
            tight.append(r)
    assert all(abs(sl[t]) < 1e-9 for t in tight)
    slack = float(np.min(np.delete(sl, tight)))
    inb = all((lo is None or v >= lo - 1e-12) and (hi is None or v <= hi + 1e-12) for v, (lo, hi) in zip(x, bounds))
    return eq, slack, inb


def shortest(c, p):
    W, n = p["W"], p["n"]
    sig = [eps for eps, C in zip(PH, p["Cs"]) if C == 0]
    B = isqrt(2 + W // 4 + 1) + 1          # a minimal vector has a representative in this box (PART3, section 1.4)
    best, arg = None, None
    for v in product(range(-B, B + 1), repeat=3):
        dot = sum(a * b for a, b in zip(c, v))
        q = 2 * (W * sum(a * a for a in v) - dot * dot) - sum(sum(a * b for a, b in zip(s, v)) ** 2 for s in sig)
        if q > 0 and (best is None or q < best):
            best, arg = q, v
    return best, arg


def main():
    ap = ArgumentParser()
    ap.add_argument("--norm", type=int, default=10)
    ap.add_argument("--residual", type=Path, default=Path("squares/profiles/residual-74.csv.gz"))
    args = ap.parse_args()
    with gzip.open(args.residual, "rt") as fh:
        rows = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)]
    full = [c for c in rows if all(c)]
    print(f"residual words: {len(rows)}; full support: {len(full)}; two-support: {len(rows) - len(full)}")

    bad_gram, bad_eq, viol, worst, bad_floor, tight_floor = 0, 0, [], None, 0, 0
    for c in full:
        p = profile(c)
        if p["z"] == 0 and len(set(c)) < 3:
            tight_floor += 1
        if not gram_ok(c, p):
            bad_gram += 1
        eq, slack, inb = model_slack(c, p)
        if eq > 1e-9:
            bad_eq += 1
        if slack < -1e-9 or not inb:
            viol.append(c)
        if worst is None or slack < worst[0]:
            worst = (slack, c)
    print(f"Gram relation and weighted identity, exact: failures {bad_gram} of {len(full)}")
    print(f"size model at the profile: equalities violated {bad_eq}; words with a violated inequality {len(viol)}; "
          f"smallest slack outside the identity rows {worst[0]:.6f} at {worst[1]}")
    print(f"least height = K_D at the profile (z = 0 and two equal magnitudes): {tight_floor} words")

    small = [c for c in full if max(c) <= args.norm]
    two = [c for c in rows if not all(c) and max(c) <= args.norm]
    print(f"\nfull-support residual words of norm at most {args.norm}: {len(small)}; two-support: {two}")
    print("| word | n | z | row contents 4(c_i^2-1) | D_K | phase factors C: C^2-4 | column contents (each) | "
          "heights n h_i | least height n Q | vector | N(alpha) | smallest slack |")
    print("|---|---:|---:|---|---:|---|---:|---|---:|---|---:|---:|")
    for c in small:
        p = profile(c)
        n = p["n"]
        q, v = shortest(c, p)
        if q < 4 - p["z"]:
            bad_floor += 1
        _, slack, _ = model_slack(c, p)
        ph = "; ".join(f"{C}: {C * C - 4 if C else 0}" for C in sorted(set(abs(C) for C in p["Cs"]), reverse=True))
        print(f"| ({c[0]},{c[1]},{c[2]}) | {n} | {p['z']} | {', '.join(str(4 * (x * x - 1)) for x in c)} | {2 * (4 - p['z'])} | "
              f"{ph} | {2 * (2 - p['z'])} | {', '.join(str(hi * n) for hi in p['h'])} | {q} | {v} | "
              f"{c[0] ** 2 + c[2] ** 2} | {slack:.4f} |")

    # 43-adic root of k_235
    k = lambda s: 81 * s ** 3 - 378 * s ** 2 + 1201 * s - 840
    dk = lambda s: 243 * s ** 2 - 756 * s + 1201
    r = 3
    assert k(r) % 43 == 0 and dk(r) % 43 != 0
    r = (r - k(r) * pow(dk(r), -1, 43 ** 2)) % 43 ** 2
    print(f"\nk_235(3) = {k(3)} = 43 * {k(3) // 43};  root of k_235 modulo 43^2 above 3: {r};  k_235({r}) mod 43^2 = {k(r) % 43 ** 2}")
    ok = (r == 1078) and not bad_gram and not bad_eq and not viol and not bad_floor
    print("all checks passed" if ok else "CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
