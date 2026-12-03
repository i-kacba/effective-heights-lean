#!/usr/bin/env python3
"""Project the board residue tests to one axis and record first exclusions."""

from argparse import ArgumentParser
import csv
from gzip import GzipFile
from io import TextIOWrapper
from pathlib import Path
from time import perf_counter

from check_certificate import condition, families, preliminary, prime, primitive_profiles


def projected_test(p, profiles, bound, engine):
    charts = families(p)
    if p >= 5 and (p % 4 == 1 or p % 8 == 7):
        # All profiles reaching this stage have even coefficient sum. At these
        # charts the three marks are one and the same point killed by two.
        witness = (0, 1, 0) if p % 4 == 1 else (1, 1, 0)
        assert witness in charts and all(sum(q) % 2 == 0 for q in profiles)
        return [], len(charts)

    if engine == "sieve":
        from sieve import allowed_additive, modular_profile_test

        def predicate(m, d, s):
            if p == 2:
                return lambda q: allowed_additive(q, d, s, 64, 128)
            if p == 3:
                return lambda q: allowed_additive(q, d, s, 9, 9)
            return modular_profile_test(p, d, s, 3 * bound, m)
    else:
        def predicate(m, d, s):
            return condition(p, m, d, s)

    # First try the inexpensive coincident-abscissa charts. Negating the
    # on-axis step d leaves the group model and the mark abscissae unchanged.
    charts_ordered = sorted(charts, key=lambda x: (x[2] != 0, x[1] != 0))
    rejected = profiles
    tested = set()
    modulus = {2: 128, 3: 9}.get(p, p)
    for m, d, s in charts_ordered:
        if not rejected:
            break
        key = (m, d * d % modulus, s)
        if key in tested:
            continue
        tested.add(key)
        allowed = predicate(m, d, s)
        rejected = [q for q in rejected if not allowed(q)]
    return rejected, len(charts)


def main():
    parser = ArgumentParser()
    parser.add_argument("--bound", type=int, default=74)
    parser.add_argument("--prime-max", type=int, default=947)
    parser.add_argument("--output", type=Path, help="write deterministic compressed CSV")
    parser.add_argument("--engine", choices=("checker", "sieve"), default="checker")
    args = parser.parse_args()
    t0 = perf_counter()
    all_profiles = list(primitive_profiles(args.bound))
    excludes = {}
    for q in all_profiles:
        reason = preliminary(q)
        if reason:
            excludes[q] = (*reason, 0)
    live = [q for q in all_profiles if q not in excludes]
    print(f"bound {args.bound}, all {len(all_profiles)}, preliminary survivors {len(live)}", flush=True)
    print("p families excluded survivors", flush=True)
    for p in (p for p in range(2, args.prime_max + 1) if prime(p)):
        if not live:
            break
        rejected, total = projected_test(p, live, args.bound, args.engine)
        if rejected:
            excludes.update((q, (p, "no compatible board residue", total)) for q in rejected)
            live = [q for q in live if q not in excludes]
        print(p, total, len(rejected), len(live), flush=True)

    out_bounds = sorted({8, 10, 12, 16, 23, 40, 56, args.bound} & set(range(1, args.bound + 1)))
    for b in out_bounds:
        print("through", b, "all", sum(max(q) <= b for q in all_profiles),
              "surviving", sum(max(q) <= b for q in live), flush=True)
    print("survivors by sup-norm", sorted({max(q) for q in live}), flush=True)
    print(f"elapsed {perf_counter() - t0:.3f}s", flush=True)
    if args.output:
        with args.output.open("wb") as raw, GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as zipped:
            with TextIOWrapper(zipped, encoding="ascii", newline="") as txt:
                writer = csv.writer(txt, lineterminator="\n")
                writer.writerow(("left", "middle", "right", "first_prime", "obstruction", "families"))
                for q in all_profiles:
                    writer.writerow((*q, *excludes.get(q, ("", "", ""))))


if __name__ == "__main__":
    main()
