#!/usr/bin/env python3
"""Referee probe: does more 2-adic / 3-adic precision remove residual profiles?

The report's cusp tests use the logarithm modulo 2^9 (charts modulo 2^10) and
3^5 (charts modulo 3^5). Every test is necessary at every precision. Here the
same tests (the referee's own implementation in direct_sieve.py) are rerun at
higher precision on the 14,663 residual profiles only. A residual profile with a
certified 'exact_cusp_pair' has exact local families at 2 and at 3 (REPORT §5),
so it must survive every precision; that is asserted.
"""

import argparse
import csv
import gzip
import sys
import time

from direct_sieve import cached_patterns, cusp_pass, rigid_ok, words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../..")
    ap.add_argument("--k2", type=int, default=11)
    ap.add_argument("--k3", type=int, default=6)
    ap.add_argument("--cache", default=None)
    args = ap.parse_args()
    t0 = time.time()
    with gzip.open(f"{args.repo}/squares/profiles/residual-74.csv.gz", "rt") as fh:
        rows = {(int(r["left"]), int(r["middle"]), int(r["right"])): r for r in csv.DictReader(fh)}
    print(f"residual profiles: {len(rows)}; with exact cusp pair: "
          f"{sum(bool(r['exact_cusp_pair']) for r in rows.values())}", flush=True)
    ok = {}
    for p, K, R in ((2, args.k2, 2 ** (args.k2 + 1)), (3, args.k3, 3 ** args.k3)):
        pats, nchart = cached_patterns(p, R, K, args.cache)
        print(f"p={p}: K={K}, {nchart} charts, {len(pats)} patterns ({time.time()-t0:.0f}s)", flush=True)
        ok[p] = cusp_pass(p, K, pats, "new")
    removed = []
    for q, r in sorted(rows.items(), key=lambda kv: (max(kv[0]), kv[0])):
        w2 = [u for u in words(q) if ok[2](u)]
        w3 = [u for u in words(q) if ok[3](u)]
        if not any(rigid_ok(q, u, v) for u in w2 for v in w3):
            removed.append(q)
            assert not r["exact_cusp_pair"], ("profile with exact local families removed", q)
    print(f"removed at higher precision: {len(removed)} ({time.time()-t0:.0f}s)")
    print("first fifty:", removed[:50])
    by_norm = {}
    for q in removed:
        by_norm[max(q)] = by_norm.get(max(q), 0) + 1
    print("removed by norm:", dict(sorted(by_norm.items())))


if __name__ == "__main__":
    main()
