#!/usr/bin/env python3
"""Theorem A word by word: exact phase data for the residual words of small norm.

For a magnitude word q = (a, b, c) (left, middle, right) the four phases eps = (eps_-, eps_+) have
    C = b + eps_- a + eps_+ c,   Delta = eps_+ c - eps_- a,   Sigma = eps_+ c + eps_- a.
The script lists, for each word, what Theorem A (squares/depth/REPORT.md) and the cusp logarithm
(squares/profiles/REPORT.md, section 2) allow.  At p = 2 and p = 3 the relation reads
    C L(m) + Delta O + Sigma V = 0,   L(m) a unit,   v_2(O) = s-1, v_2(V) = 2s-3;   v_3(O) = s, v_3(V) = 2s+1,
so among the three valuations
    2-adic   v_2(C),  s-1+v_2(Delta),  2s-3+v_2(Sigma)      the minimum occurs exactly twice   (s = v_2(S) >= 3)
    3-adic   v_3(C),  s+v_3(Delta),    2s+1+v_3(Sigma)      the minimum occurs at least twice  (s = v_3(S) >= 1)
(three 2-adic units cannot cancel).  For C = 0 this gives s = v_2(Delta)+1 with middle = 2 mod 4, and
v_3(Delta) = s+1.  The first version of this script used only the congruence modulo p^(2s), which is weaker
when v_p(Delta) is large; the referee's remark on (3,8,5) is the difference.
  rigidity the chi_12 argument of THEOREM.md section 3: a mark of coefficient magnitude 1 or 3 has
           chi_12(ordinate) = 1, so with rho_i = eps_i(2) eps_i(3):
             middle rigid:      rho_i = 1 for every rigid endpoint;
             middle not rigid:  rho_- = rho_+ if both endpoints are rigid
  zero     a phase with C = 0 has phase factor dividing 4 Delta (Delta alone outside the phase of 2)
  two      a phase with |C| = 2 is empty: no unit prime (central order >= 3), no odd bounded prime
           (it would divide C), and not the prime 2 (it needs v_2(C) >= 2)
  orders   for the other phases, the possible orders of the central mark modulo a unit prime:
           the divisors n >= 3 of C

Options: --norm N (default 10) the list of residual words read from squares/profiles/residual-74.csv.gz;
         --all   apply the 2-adic, 3-adic and rigidity tests to all 20,349 single-axis survivors and count.
"""
from argparse import ArgumentParser
import csv
import gzip
from itertools import product
from math import inf
from pathlib import Path
import sys

PH = [(1, 1), (-1, 1), (1, -1), (-1, -1)]


def val(n, p):
    if n == 0:
        return inf
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def phases(q):
    a, b, c = q
    out = []
    for em, ep in PH:
        out.append({"eps": (em, ep), "C": b + em * a + ep * c, "D": ep * c - em * a, "S": ep * c + em * a})
    return out


def two_adic(q, ph, smax=12):
    """Admissible s = v_2(S) >= 3 for the prime 2 in this phase."""
    out = []
    for s in range(3, smax + 1):
        terms = [val(ph["C"], 2), val(ph["D"], 2) + s - 1, val(ph["S"], 2) + 2 * s - 3]
        if terms.count(min(terms)) == 2:
            out.append(s)
    return out


def three_adic(q, ph, smax=8):
    out = []
    for s in range(1, smax + 1):
        terms = [val(ph["C"], 3), val(ph["D"], 3) + s, val(ph["S"], 3) + 2 * s + 1]
        if terms.count(min(terms)) >= 2:
            out.append(s)
    return out


def rigid_ok(q, e2, e3):
    """chi_12 rigidity between the phase of 2 and the phase of 3 (magnitudes 1 and 3 only)."""
    a, b, c = q
    rig = [x in (1, 3) for x in (a, b, c)]
    rho = (e2[0] * e3[0], e2[1] * e3[1])
    if rig[1]:
        return (not rig[0] or rho[0] == 1) and (not rig[2] or rho[1] == 1)
    if rig[0] and rig[2]:
        return rho[0] == rho[1]
    return True


def joint(q):
    """All consistent (phase of 2, s_2, phase of 3, s_3)."""
    P = phases(q)
    out = []
    for p2 in P:
        s2 = two_adic(q, p2)
        if not s2:
            continue
        for p3 in P:
            s3 = three_adic(q, p3)
            if not s3:
                continue
            if rigid_ok(q, p2["eps"], p3["eps"]):
                out.append((p2, s2, p3, s3))
    return out


def divisors(n):
    n = abs(n)
    return [d for d in range(3, n + 1) if n % d == 0]


def odd_part(n):
    n = abs(n)
    while n and n % 2 == 0:
        n //= 2
    return n


def card(q):
    P = phases(q)
    J = joint(q)
    s2 = sorted({s for _, ss, _, _ in J for s in ss})
    s3 = sorted({s for _, _, _, ss in J for s in ss})
    c2 = sorted({p2["C"] for p2, _, _, _ in J}, key=abs)
    c3 = sorted({p3["C"] for _, _, p3, _ in J}, key=abs)
    zero = [ph for ph in P if ph["C"] == 0]
    two = [ph for ph in P if abs(ph["C"]) == 2]
    unit = sorted({abs(ph["C"]) for ph in P if abs(ph["C"]) >= 4})
    return {
        "sums": [ph["C"] for ph in P],
        "s2": s2, "s3": s3, "c2": c2, "c3": c3,
        "zero": [odd_part(ph["D"]) for ph in zero],
        "two": len(two),
        "unit": unit,
        "orders": {C: divisors(C) for C in unit},
        "sumsq": sum(ph["C"] ** 2 for ph in P if abs(ph["C"]) >= 4),
        "n_joint": len(J),
    }


def fmt(xs):
    return ",".join(str(x) for x in xs) if xs else "-"


def main():
    ap = ArgumentParser()
    ap.add_argument("--norm", type=int, default=10)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--residual", type=Path, default=Path("squares/profiles/residual-74.csv.gz"))
    ap.add_argument("--table", type=Path, default=Path("squares/effective/single-axis-74.csv.gz"))
    args = ap.parse_args()

    with gzip.open(args.residual, "rt") as fh:
        rows = list(csv.DictReader(fh))
    words = [r for r in rows if int(r["norm"]) <= args.norm]
    print(f"residual words of norm at most {args.norm}: {len(words)}")
    print("| word | signed sums | phase of 2: C, v_2(S) | phase of 3: C, v_3(S) | zero phase: odd part of Delta | "
          "empty phases | unit phases: C and central orders | sum of C^2 over unit phases |")
    print("|---|---|---|---|---|---:|---|---:|")
    mismatch = 0
    sharper = set()
    excluded = []
    for r in words:
        q = (int(r["left"]), int(r["middle"]), int(r["right"]))
        c = card(q)
        if not c["n_joint"]:
            excluded.append(q)
        orders = "; ".join(f"{C}: {{{fmt(ds)}}}" for C, ds in c["orders"].items())
        print(f"| ({q[0]},{q[1]},{q[2]}) | {fmt(c['sums'])} | C = {fmt(c['c2'])}; s = {fmt(c['s2'])} | "
              f"C = {fmt(c['c3'])}; s = {fmt(c['s3'])} | {fmt(c['zero'])} | {c['two']} | {orders} | {c['sumsq']} |")
        # cross-check with the caps recorded by the profile report
        if c["s2"] and max(c["s2"]) != int(r["depth_2_cap"]):
            mismatch += 1
            sharper.add(q)
            print(f"   note: largest v_2(S) here {max(c['s2'])}, profile report cap {r['depth_2_cap']}")
        if c["s3"] and max(c["s3"]) != int(r["depth_3_cap"]):
            mismatch += 1
            sharper.add(q)
            print(f"   note: largest v_3(S) here {max(c['s3'])}, profile report cap {r['depth_3_cap']}")
    print(f"words with no consistent phases of 2 and 3 (excluded at every height by these digits): {excluded}")
    print(f"largest admissible valuation below depth_2_cap / depth_3_cap of the profile report: "
          f"{mismatch} fields on {len(sharper)} words: {sorted(sharper, key=lambda t: (max(t), t))}")

    # whole residual list: same comparison
    mm = 0
    none = 0
    above = 0
    for r in rows:
        q = (int(r["left"]), int(r["middle"]), int(r["right"]))
        c = card(q)
        if not c["n_joint"]:
            none += 1
            continue
        if max(c["s2"]) > int(r["depth_2_cap"]) or max(c["s3"]) > int(r["depth_3_cap"]):
            above += 1
        if max(c["s2"]) != int(r["depth_2_cap"]) or max(c["s3"]) != int(r["depth_3_cap"]):
            mm += 1
    print(f"all {len(rows)} residual words: excluded by these digits {none}; "
          f"words with a largest valuation below the cap {mm}, above the cap {above}")

    if args.all:
        with gzip.open(args.table, "rt") as fh:
            surv = [(int(r["left"]), int(r["middle"]), int(r["right"])) for r in csv.DictReader(fh)
                    if r["first_prime"] == ""]
        resid = {(int(r["left"]), int(r["middle"]), int(r["right"])) for r in rows}
        kept = [q for q in surv if joint(q)]
        only2 = [q for q in surv if any(two_adic(q, ph) for ph in phases(q))]
        only3 = [q for q in surv if any(three_adic(q, ph) for ph in phases(q))]
        both = [q for q in surv if any(two_adic(q, ph) for ph in phases(q)) and any(three_adic(q, ph) for ph in phases(q))]
        print(f"single-axis survivors: {len(surv)}")
        print(f"  pass the 2-adic digits: {len(only2)};  pass the 3-adic digits: {len(only3)};  pass both: {len(both)}")
        print(f"  pass both and the chi_12 rigidity (magnitudes 1, 3): {len(kept)}")
        print(f"  of the {len(resid)} residual words of the profile report, kept here: {sum(1 for q in resid if q in set(kept))}")
        dropped = [q for q in surv if q not in set(kept)]
        print(f"  removed here: {len(dropped)}; smallest: {sorted(dropped, key=lambda t: (max(t), t))[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
