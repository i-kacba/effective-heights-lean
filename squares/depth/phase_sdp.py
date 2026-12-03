#!/usr/bin/env python3
"""Exact leading-order feasibility of the phase model with the full depth-lattice inequality.

Same model as phase_lp.py, without its two relaxations and with every lattice vector:

    G   3x3 positive semidefinite Gram matrix of the marks, G c = 0, divided by L = log e
    k   masses of the four phases (sum K_S), r real pair terms, K_D, sigma = log S / L

    2 G_ij = -sum_eps eps_i eps_j k_eps + s_ij r_ij,  0 <= r_ij <= (2 - sigma)/2
    K_D <= G_ii <= 1,  trace >= 2 + K_D,  G_ii >= (sigma - 2 K_S)/6,  0.23 <= K_S <= sigma/2
    k_eps = 0 if C_eps in {0, 2, -2}
    for EVERY a in Z^3 \\ Z c:   a^T G a >= K_D + 2 sum_{eps : C_eps | eps.a} k_eps        (depth lattice)

The last family contains the mark multiples a = C_eps e_i, the pair differences, and the minimum of
every phase sublattice (so the Hermite form is implied).  It is imposed by cutting planes: solve,
enumerate all short vectors of Z^3/Zc for the solution, add the violated ones, repeat.

The enumeration of short vectors is complete: the basis of Z^3/Zc is first Lagrange-reduced for the
solution's form, so that every vector with a^T G a <= K_D + 2 K_S (the largest possible right side)
has coordinates of absolute value at most R = floor(sqrt(4 bound / (3 lambda_1))) + 1 <= BOXCAP.
If R exceeds BOXCAP the box is truncated; this is counted and reported, and the verdict is then
"feasible-truncated" (all vectors inside the box satisfy the inequality, vectors outside are unchecked).

A profile is reported
    feasible            a solution satisfies ALL lattice vectors up to the numerical tolerance TOL;
    feasible-truncated  as above, but only inside the truncated box;
    infeasible          the conic solver certifies infeasibility for all four real sign patterns
                        (floating point: a numerical exclusion at leading order, not a proof);
    undecided           neither within the iteration cap.

Usage:  phase_sdp.py [--workers 4] [--limit N] [--only-small] [--out FILE]
"""
from argparse import ArgumentParser
import csv
import gzip
from itertools import product
from math import gcd, sqrt, ceil
from multiprocessing import Pool
from pathlib import Path
import sys
import warnings

import numpy as np
import cvxpy as cp

warnings.filterwarnings("ignore")
PH = [(1, 1, 1), (-1, 1, 1), (1, 1, -1), (-1, 1, -1)]
PAIRS = [(0, 1), (0, 2), (1, 2)]
SIGNS = [s for s in product((1, -1), repeat=3) if s[0] * s[1] * s[2] == -1]
TOL = 1e-6
BOXCAP = 400


def signed_sums(q):
    return [sum(e * x for e, x in zip(eps, q)) for eps in PH]


def egcd(a, b):
    if b == 0:
        return (abs(a), (1 if a >= 0 else -1), 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def complement(c):
    """Basis (u, v) of a complement of Z c in Z^3 (kernel of a form w with w.c = 1)."""
    g12, s, t = egcd(c[0], c[1])
    g, a, b = egcd(g12, c[2])
    w = (a * s, a * t, b)
    assert sum(x * y for x, y in zip(w, c)) == 1
    if w[0] == 0 and w[1] == 0:
        return np.array([1, 0, 0]), np.array([0, 1, 0])
    h, s2, t2 = egcd(w[0], w[1])
    u = np.array([w[1] // h, -w[0] // h, 0])
    v = np.array([-w[2] * s2, -w[2] * t2, h])
    assert int(np.dot(u, w)) == 0 and int(np.dot(v, w)) == 0
    return u, v


def members(a, Cs):
    """Indices of the phases whose sublattice contains a."""
    out = []
    for e, eps in enumerate(PH):
        d = int(eps[0] * a[0] + eps[1] * a[1] + eps[2] * a[2])
        if (d == 0) if Cs[e] == 0 else (d % Cs[e] == 0):
            out.append(e)
    return out


def solve(q, sign, work):
    Cs = signed_sums(q)
    c = np.array(q, dtype=float)
    G = cp.Variable((3, 3), PSD=True)
    k = cp.Variable(4, nonneg=True)
    r = cp.Variable(3, nonneg=True)
    KD = cp.Variable(nonneg=True)
    sg = cp.Variable()
    KS = cp.sum(k)
    cons = [G @ c == 0, sg >= 1.5, sg <= 2, KS <= sg / 2, KS >= 0.23, cp.trace(G) >= 2 + KD]
    for n, (i, j) in enumerate(PAIRS):
        cons.append(2 * G[i, j] == -sum(PH[e][i] * PH[e][j] * k[e] for e in range(4)) + sign[n] * r[n])
        cons.append(r[n] <= (2 - sg) / 2)
    for i in range(3):
        cons += [G[i, i] <= 1, G[i, i] >= KD, G[i, i] >= (sg - 2 * KS) / 6]
    for e in range(4):
        if abs(Cs[e]) <= 2:
            cons.append(k[e] == 0)
    for a in work:
        av = np.array(a, dtype=float)
        cons.append(av @ G @ av >= KD + 2 * sum(k[e] for e in members(a, Cs)))
    prob = cp.Problem(cp.Minimize(0), cons)
    try:
        prob.solve(solver=cp.CLARABEL)
    except Exception:
        return "error", None
    if prob.status in ("infeasible", "infeasible_inaccurate"):
        return "infeasible", None
    if prob.status not in ("optimal", "optimal_inaccurate"):
        return "error", None
    return "ok", (np.array(G.value), np.array(k.value), float(KD.value), np.array(r.value), float(sg.value))


def reduce_basis(B, u, v):
    """Lagrange reduction of the basis (u, v) for the positive definite binary form B."""
    u, v = u.copy(), v.copy()
    a, b, c = B[0, 0], B[0, 1], B[1, 1]
    for _ in range(200):
        if c < a:
            u, v, a, c = v, u, c, a
        k = int(round(b / a)) if a > 0 else 0
        if k == 0:
            break
        v = v - k * u
        c = c - 2 * k * b + k * k * a
        b = b - k * a
    return u, v, np.array([[a, b], [b, c]])


def violated(q, sol, u, v):
    """All classes a = x u + y v violating the depth-lattice inequality, most violated first.

    Returns (list, R, truncated).  With a reduced basis (|2b| <= a <= c) one has
    a x^2 + 2 b x y + c y^2 >= (3/4) a max(x, y)^2, so the box below is complete unless truncated.
    """
    Gm, k, KD = sol[0], sol[1], sol[2]
    Cs = signed_sums(q)
    B0 = np.array([[u @ Gm @ u, u @ Gm @ v], [u @ Gm @ v, v @ Gm @ v]])
    u, v, B = reduce_basis(B0, u, v)
    lam = max(B[0, 0], 1e-12)
    bound = KD + 2 * float(np.sum(k)) + 1e-9
    Rfull = int(sqrt(4 * bound / (3 * lam))) + 1
    R = min(BOXCAP, Rfull)
    bad = []
    for x in range(0, R + 1):
        for y in range(-R, R + 1):
            if x == 0 and y <= 0:
                continue
            val = B[0, 0] * x * x + 2 * B[0, 1] * x * y + B[1, 1] * y * y
            if val > bound:
                continue
            a = x * u + y * v
            need = KD + 2 * sum(k[e] for e in members(a, Cs))
            if val < need - TOL:
                bad.append((val - need, tuple(int(t) for t in a)))
    bad.sort()
    return [a for _, a in bad], Rfull, Rfull > BOXCAP


def decide(q):
    Cs = signed_sums(q)
    u, v = complement(q)
    start = []
    for e in range(4):
        if Cs[e]:
            for i in range(3):
                a = [0, 0, 0]; a[i] = Cs[e]; start.append(tuple(a))
    for (i, j) in PAIRS:
        for eta in (1, -1):
            a = [0, 0, 0]; a[i] = 1; a[j] = -eta; start.append(tuple(a))
    verdicts = []
    for sign in SIGNS:
        work = list(start)
        verdict = "undecided"
        for it in range(12):
            st, sol = solve(q, sign, work)
            if st == "infeasible":
                verdict = "infeasible"; break
            if st != "ok":
                verdict = "undecided"; break
            bad, R, truncated = violated(q, sol, u, v)
            if not bad:
                return q, ("feasible-truncated" if truncated else "feasible"), (sign, sol, len(work), R)
            work += [a for a in bad[:12] if a not in work]
        verdicts.append(verdict)
    if all(x == "infeasible" for x in verdicts):
        return q, "infeasible", None
    return q, "undecided", None


def main():
    ap = ArgumentParser()
    ap.add_argument("--table", type=Path, default=Path("squares/effective/single-axis-74.csv.gz"))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only-small", action="store_true", help="only profiles with a signed sum in {0, +-2}")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--show", type=int, nargs=3, action="append", help="print the solution for one profile")
    args = ap.parse_args()
    if args.show:
        np.set_printoptions(precision=4, suppress=True)
        for q in args.show:
            q = tuple(q)
            _, verdict, info = decide(q)
            print("profile", q, "signed sums", signed_sums(q), verdict)
            if info:
                sign, sol, nw, R = info
                Gm, k, KD, r, sg = sol
                print("  heights", np.diag(Gm), " K_D", round(KD, 4), " sigma", round(sg, 4), " K_S", round(float(np.sum(k)), 4))
                print("  phase masses (order ++, -+, +-, --):", k, " real terms", r, " real signs", sign)
                print("  off-diagonal G_-0, G_-+, G_0+:", Gm[0, 1], Gm[0, 2], Gm[1, 2], "  lattice vectors imposed:", nw,
                      " short-vector box:", R, "(cap", str(BOXCAP) + ")")
        return 0
    with gzip.open(args.table, "rt") as fh:
        surv = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh) if r["first_prime"] == ""]
    if args.only_small:
        surv = [q for q in surv if min(abs(c) for c in signed_sums(q)) <= 2]
    if args.limit:
        step = max(1, len(surv) // args.limit)
        surv = surv[::step]
    print(f"profiles tested: {len(surv)}", flush=True)
    tally = {"feasible": 0, "feasible-truncated": 0, "infeasible": 0, "undecided": 0}
    rows = []
    largest = 0
    with Pool(args.workers) as pool:
        for q, verdict, info in pool.imap(decide, surv, chunksize=16):
            tally[verdict] += 1
            rows.append((q, verdict))
            if info:
                largest = max(largest, info[3])
    print("exact leading-order model with all lattice vectors:", tally)
    print(f"short-vector box: cap {BOXCAP}; largest box needed {largest}; "
          f"profiles whose box was truncated: {tally['feasible-truncated']}")
    for name in ("feasible-truncated", "infeasible", "undecided"):
        lst = [q for q, vd in rows if vd == name]
        print(f"{name} ({len(lst)}):", lst[:40])
    if args.out:
        with gzip.open(args.out, "wt", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["left", "middle", "right", "verdict"])
            for q, vd in rows:
                w.writerow([*q, vd])
    return 0


if __name__ == "__main__":
    sys.exit(main())
