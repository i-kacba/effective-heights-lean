#!/usr/bin/env python3
"""Leading-order feasibility of the phase model with the depth inequality.

For a magnitude profile q = (a, b, c) of a primitive relation on the deficient axis, decide by linear
programming whether the NECESSARY conditions of squares/depth/REPORT.md, section 3, can hold as
log e -> infinity (all quantities divided by L = log e; bounded terms dropped).  Unknowns:

    h_i      canonical heights of the three marks                      (3)
    k_eps    masses of the four phases, sum = K_S                       (4)
    r_ij     archimedean pair terms, 0 <= r_ij <= (2 - sigma)/2         (3)
    K_D, sigma = log S / L

Constraints.  "old" = consequences of the refereed Gram estimates; "new" = this report.

    old   G c = 0 with 2 G_ij = -sum_eps eps_i eps_j k_eps + s_ij r_ij   (s = real sign pattern, 4 cases)
    old   K_D <= h_i <= 1,  sum h_i >= 2 + K_D,  h_i >= (sigma - 2 K_S)/6
    old   0.23 <= K_S <= sigma/2,  3/2 <= sigma <= 2,  |G_ij| <= (h_i + h_j)/2,
          K_D <= (h_i + h_j)/(sqrt3 |c_k|)
    new0  k_eps = 0 for every phase with signed sum C_eps in {0, 2, -2}
    new1  2 k_eps + K_D <= C_eps^2 h_i                         (i = -, 0, +)
    new2  2 k_eps + K_D <= |C_eps| (h_i + h_j)/(sqrt3 |c_k|)   (Hermite on the sublattice of index |C_eps|)

The LP is a relaxation (the semidefinite and area conditions are replaced by linear consequences), so
"infeasible" is a valid asymptotic exclusion and "feasible" proves nothing about boards.

Usage:  phase_lp.py [--table squares/effective/single-axis-74.csv.gz] [--residual FILE] [--out FILE]
"""
from argparse import ArgumentParser
import csv
import gzip
from itertools import product
from math import sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

PH = [(1, 1, 1), (-1, 1, 1), (1, 1, -1), (-1, 1, -1)]
PAIRS = [(0, 1), (0, 2), (1, 2)]
# variable layout
H, K, R, KD, SG = 0, 3, 7, 10, 11
NV = 12
SQ3 = sqrt(3.0)


def signed_sums(q):
    return [sum(e * x for e, x in zip(eps, q)) for eps in PH]


def gram_rows(sign):
    """2 G_ij as a linear form in the variables, for a real sign pattern."""
    rows = {}
    for n, (i, j) in enumerate(PAIRS):
        row = np.zeros(NV)
        for e, eps in enumerate(PH):
            row[K + e] = -eps[i] * eps[j]
        row[R + n] = sign[n]
        rows[(i, j)] = rows[(j, i)] = row
    return rows


def build(q, sign, level):
    """level 0: old constraints only; 1: + new0; 2: + new1; 3: + new2."""
    A_eq, b_eq, A_ub, b_ub = [], [], [], []
    G2 = gram_rows(sign)
    Cs = signed_sums(q)
    # kernel: 2 h_i c_i + sum_{j != i} 2 G_ij c_j = 0
    for i in range(3):
        row = np.zeros(NV)
        row[H + i] = 2 * q[i]
        for j in range(3):
            if j != i:
                row += q[j] * G2[(i, j)]
        A_eq.append(row); b_eq.append(0.0)

    def le(row, rhs):
        A_ub.append(row); b_ub.append(rhs)

    ksum = np.zeros(NV); ksum[K:K + 4] = 1
    sig = np.zeros(NV); sig[SG] = 1
    kd = np.zeros(NV); kd[KD] = 1
    le(ksum - 0.5 * sig, 0.0)               # K_S <= sigma/2
    le(-ksum, -0.23)                        # K_S >= 0.23
    for n in range(3):                      # r_ij <= (2 - sigma)/2
        row = np.zeros(NV); row[R + n] = 1; row[SG] = 0.5
        le(row, 1.0)
    for i in range(3):
        hi = np.zeros(NV); hi[H + i] = 1
        le(kd - hi, 0.0)                    # K_D <= h_i
        le(sig / 6 - ksum / 3 - hi, 0.0)    # h_i >= (sigma - 2 K_S)/6
    hs = np.zeros(NV); hs[H:H + 3] = 1
    le(kd - hs, -2.0)                       # sum h_i >= 2 + K_D
    for (i, j) in PAIRS:
        k = 3 - i - j
        hij = np.zeros(NV); hij[H + i] = 1; hij[H + j] = 1
        le(G2[(i, j)] - hij, 0.0)           # |2 G_ij| <= h_i + h_j
        le(-G2[(i, j)] - hij, 0.0)
        if q[k]:
            le(kd - hij / (SQ3 * q[k]), 0.0)
    for e in range(4):
        ke = np.zeros(NV); ke[K + e] = 1
        C = abs(Cs[e])
        if level >= 1 and C <= 2:
            le(ke, 0.0)
            continue
        if level >= 2 and C:
            for i in range(3):
                hi = np.zeros(NV); hi[H + i] = 1
                le(2 * ke + kd - C * C * hi, 0.0)
        if level >= 3 and C:
            for (i, j) in PAIRS:
                k = 3 - i - j
                if q[k]:
                    hij = np.zeros(NV); hij[H + i] = 1; hij[H + j] = 1
                    le(2 * ke + kd - C * hij / (SQ3 * q[k]), 0.0)
    bounds = [(0, 1)] * 3 + [(0, None)] * 4 + [(0, None)] * 3 + [(0, None)] + [(1.5, 2.0)]
    return np.array(A_eq), np.array(b_eq), np.array(A_ub), np.array(b_ub), bounds


SIGNS = [s for s in product((1, -1), repeat=3) if s[0] * s[1] * s[2] == -1]


def feasible(q, level):
    """Returns the largest slack t >= 0 achievable (max of a uniform margin), or None if infeasible."""
    for sign in SIGNS:
        A_eq, b_eq, A_ub, b_ub, bounds = build(q, sign, level)
        res = linprog(np.zeros(NV), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
        if res.status == 0:
            return res.x
    return None


def main():
    ap = ArgumentParser()
    ap.add_argument("--table", type=Path, default=Path("squares/effective/single-axis-74.csv.gz"))
    ap.add_argument("--residual", type=Path, help="optional second list (csv.gz with left,middle,right columns)")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    with gzip.open(args.table, "rt") as fh:
        rows = [r for r in csv.DictReader(fh)]
    surv = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in rows if r["first_prime"] == ""]
    print(f"profiles in the table: {len(rows)}; single-axis survivors: {len(surv)}")
    resid = None
    if args.residual:
        with gzip.open(args.residual, "rt") as fh:
            rr = list(csv.reader(fh))
        head = rr[0]
        resid = {tuple(int(x) for x in r[:3]) for r in rr[1:]}
        print(f"second list {args.residual.name}: {len(resid)} profiles (columns {head[:3]})")
    if args.limit:
        surv = surv[:args.limit]
    counts = {lv: 0 for lv in range(4)}
    small = {0: 0, 2: 0, "any": 0}
    out = []
    for q in surv:
        Cs = sorted(abs(c) for c in signed_sums(q))
        has0, has2 = 0 in Cs, 2 in Cs
        small[0] += has0; small[2] += has2; small["any"] += (has0 or has2)
        status = []
        for lv in range(4):
            ok = feasible(q, lv) is not None
            status.append(ok)
            counts[lv] += ok
            if not ok:
                status += [False] * (3 - lv)
                break
        out.append((q, Cs, status))
    n = len(surv)
    print(f"survivors with a zero signed sum: {small[0]};  with a signed sum +-2: {small[2]};  either: {small['any']}")
    names = ["old constraints only", "+ empty phases C in {0, +-2}", "+ 2k + K_D <= C^2 h_i", "+ Hermite on index |C|"]
    for lv in range(4):
        print(f"LP-feasible at leading order, {names[lv]}: {counts[lv]} of {n}")
    if resid is not None:
        both = [o for o in out if o[0] in resid]
        print(f"restricted to the second list: {len(both)} profiles; feasible at the four levels: "
              + ", ".join(str(sum(1 for o in both if len(o[2]) > lv and o[2][lv])) for lv in range(4)))
    killed = [o for o in out if not (len(o[2]) == 4 and o[2][3])]
    print("first profiles excluded at leading order (profile, sorted |C|, feasibility by level):")
    for q, Cs, st in killed[:25]:
        print("  ", q, Cs, st)
    if args.out:
        with gzip.open(args.out, "wt", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["left", "middle", "right", "C1", "C2", "C3", "C4", "old", "empty_phases", "height", "hermite"])
            for q, Cs, st in out:
                st = list(st) + [False] * (4 - len(st))
                w.writerow([*q, *Cs, *[int(x) for x in st]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
