"""Independent check of the published discriminant atlas on archived grids.

Reads exotic/reciprocity/fan-31.jsonl directly (fan.py is not imported).
For every archived eight-cube grid and every prime p >= 5 dividing D, a
potential difference, or in a small control set, it
  * locates the atlas record of the grid's valuation chain,
  * recomputes the minimum m of v(coefficient) + <alpha, w> over the
    discriminant quartic in the chain's gap coordinates (own expansion),
  * checks V = v_p(D) >= m, that V > m exactly when the initial form vanishes
    at the actual residues, and that the matching atlas region is flagged
    liftable whenever V > m.
Usage (repository root):
  nice -n 19 python3 -B reviews/reciprocity/atlas_check.py --gp PATH_TO_GP
"""

import argparse
import csv
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
PAIRS = list(combinations(range(6), 2))


def padd(a, b, s=1):
    r = dict(a)
    for e, c in b.items():
        r[e] = r.get(e, 0) + s * c
        if not r[e]:
            del r[e]
    return r


def pmul(a, b):
    r = {}
    for e, c in a.items():
        for f, d in b.items():
            g = tuple(x + y for x, y in zip(e, f))
            r[g] = r.get(g, 0) + c * d
    return {e: c for e, c in r.items() if c}


def quartic(leaves):
    """D = (e2(P)-e2(Q))^2 - 4(e1(P)-e1(Q))(e3(P)-e3(Q)) in gap variables."""
    one = {(0,) * 5: 1}
    pos = [{}]
    for k in range(5):
        pos.append(padd(pos[-1], {tuple(int(i == k) for i in range(5)): 1}))
    at = {leaf: pos[k] for k, leaf in enumerate(leaves)}
    P = [at[i] for i in range(3)]
    Q = [at[i] for i in range(3, 6)]
    e1 = lambda v: padd(padd(v[0], v[1]), v[2])
    e2 = lambda v: padd(padd(pmul(v[0], v[1]), pmul(v[0], v[2])), pmul(v[1], v[2]))
    e3 = lambda v: pmul(pmul(v[0], v[1]), v[2])
    s1, s2, s3 = padd(e1(P), e1(Q), -1), padd(e2(P), e2(Q), -1), padd(e3(P), e3(Q), -1)
    return padd(pmul(s2, s2), pmul({(0,) * 5: 4}, pmul(s1, s3)), -1)


def vp(n, p):
    if n == 0:
        return None
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def atlas_index():
    lines = (ROOT / "exotic/reciprocity/fan-31.jsonl").read_text().splitlines()[1:]
    index = {}
    for line in lines:
        rec = json.loads(line)
        L, g = rec["leaves"], rec["gap_levels"]
        posn = {leaf: k for k, leaf in enumerate(L)}
        key = []
        for a, b in PAIRS:
            i, j = sorted((posn[a], posn[b]))
            key.append(min(g[i:j]))
        assert tuple(key) not in index
        index[tuple(key)] = rec
    return index


def grids():
    for row in csv.reader(open(ROOT / "barrier/programme-a/archive.csv")):
        v = [int(x) for x in row[1:]]
        M = [[x ** 3 if x > 0 else -x for x in v[3 * i:3 * i + 3]] for i in range(3)]
        yield int(row[0]), M


def gp_primes(gp, numbers):
    cmd = "\n".join(f"print(if(abs({n})>1,Vec(factor(abs({n}))[,1]),[]));" for n in numbers)
    out = subprocess.run([gp, "-q", "-f"], input=cmd + "\n", text=True,
                         capture_output=True, check=True).stdout.split("\n")
    return [json.loads(line.replace("~", "")) for line in out if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gp", default="gp")
    args = ap.parse_args()
    index = atlas_index()
    stats = Counter()
    data = []
    for gid, M in grids():
        P = [M[i][0] for i in range(3)]
        Q = [M[0][0] - M[0][j] for j in range(3)]
        assert all(M[i][j] == P[i] - Q[j] for i in range(3) for j in range(3))
        pot = P + Q
        e1 = lambda v: sum(v)
        e2 = lambda v: v[0] * v[1] + v[0] * v[2] + v[1] * v[2]
        e3 = lambda v: v[0] * v[1] * v[2]
        D = (e2(P) - e2(Q)) ** 2 - 4 * (e1(P) - e1(Q)) * (e3(P) - e3(Q))
        diffs = [pot[a] - pot[b] for a, b in PAIRS]
        if 0 in diffs or D == 0:
            stats["skipped degenerate"] += 1
            continue
        data.append((gid, pot, D, diffs))
    nums = [D for _, _, D, _ in data]
    for _, _, _, diffs in data:
        nums.extend(diffs)
    facs = gp_primes(args.gp, nums)
    fD, fdiff = facs[:len(data)], facs[len(data):]
    quartics = {}
    regions_seen = set()
    for k, (gid, pot, D, diffs) in enumerate(data):
        primes = set(fD[k]) | {5, 7, 13, 19, 31}
        for f in fdiff[15 * k:15 * k + 15]:
            primes |= set(f)
        for p in sorted(q for q in primes if q >= 5):
            w = [vp(d, p) for d in diffs]
            levels = sorted(set(w))
            key = tuple(levels.index(x) for x in w)
            rec = index[key]
            L, g = rec["leaves"], rec["gap_levels"]
            gaps = [pot[L[i + 1]] - pot[L[i]] for i in range(5)]
            wg = [vp(x, p) for x in gaps]
            assert [levels[i] for i in g] == wg
            qd = quartics.setdefault(tuple(L), quartic(tuple(L)))
            # sanity: the quartic evaluates to D at the actual gaps
            ev = sum(c * eval_mono(e, gaps) for e, c in qd.items())
            assert ev == D, (gid, p)
            vals = {e: vp(c, p) + sum(a * b for a, b in zip(e, wg)) for e, c in qd.items()}
            m = min(vals.values())
            S = [e for e in qd if vals[e] == m]
            V = vp(D, p)
            assert V >= m
            unit = [x // p ** wg[i] for i, x in enumerate(gaps)]
            F = sum((qd[e] // p ** vp(qd[e], p)) * eval_mono(e, unit) for e in S) % p
            assert (V > m) == (F == 0), (gid, p)
            maxl = max(g) if g else 0
            score = lambda e: (vp(qd[e], p),) + tuple(
                sum(a for a, lv in zip(e, g) if lv >= t) for t in range(1, maxl + 1))
            S_scores = sorted(set(score(e) for e in S))
            match = [r for r in rec["regions"] if sorted(tuple(s) for s in r[0]) == S_scores]
            assert len(match) == 1, (gid, p, S_scores, rec["regions"])
            flag = match[0][2]
            regions_seen.add((tuple(L), tuple(g), tuple(S_scores)))
            if V > m:
                assert flag, (gid, p)
                stats["V > m (region flagged liftable)"] += 1
            else:
                stats["V = m"] += 1
                if flag:
                    stats["V = m in a liftable region"] += 1
    print(dict(stats))
    print("distinct atlas regions met:", len(regions_seen))


def eval_mono(e, x):
    r = 1
    for a, b in zip(e, x):
        r *= b ** a
    return r


if __name__ == "__main__":
    main()
