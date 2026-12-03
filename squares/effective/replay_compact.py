#!/usr/bin/env python3
"""Replay a compact first-place certificate with the independent local tests."""

from argparse import ArgumentParser
import json
from math import gcd
from pathlib import Path
from time import perf_counter

from check_certificate import (condition, double_sizes, families, preliminary,
                               prime, profile_list, require, square_roots)


BYTE_INDICES = tuple(tuple(i for i in range(8) if b & (1 << i)) for b in range(256))


def indices(mask):
    if mask.bit_count() <= 64:
        while mask:
            low = mask & -mask
            yield low.bit_length() - 1
            mask -= low
        return
    for offset, byte in enumerate(mask.to_bytes((mask.bit_length() + 7) // 8, "little")):
        for i in BYTE_INDICES[byte]:
            yield 8 * offset + i


def header(cert):
    require(cert["format"] == "first-place-compact-1", "unknown certificate format")
    bound = cert["bound"]
    require(type(bound) is int and bound >= 1, "invalid bound")
    qs = profile_list(bound)
    require(len(qs) == cert["profiles"], "invalid profile count")
    places = [stage["p"] for stage in cert["stages"]]
    opening = [2, 3] if qs else [2]
    require(places[:len(opening)] == opening and places == sorted(set(places)),
            "invalid stage order")
    previous = len(qs) ** 2
    for stage in cert["stages"]:
        p, total, visited, remaining = (stage[k] for k in
                                       ("p", "configurations", "examined", "survivors"))
        require(type(p) is int and prime(p), "nonprime witness")
        require(type(total) is int and type(visited) is int and 0 <= visited <= total,
                f"invalid visit count at {p}")
        require(type(remaining) is int and 0 <= remaining <= previous,
                f"invalid survivor count at {p}")
        if remaining < previous:
            require(visited == total, f"incomplete witness enumeration at {p}")
        previous = remaining
    require(previous == 0, "certificate claims incomplete coverage")
    return qs


def masks(p, bound, relevant, n):
    cache = {}
    width = (n + 7) // 8

    def allowed(m, d, s):
        if p >= 5:
            d, s = min(d % p, -d % p), s % p
            key = (m, d, s)
        else:
            key = (d * d % (128 if p == 2 else 9), s)
        if key in cache:
            return cache[key]

        test = condition(p, m, d, s)
        order = 0
        if p >= 5 and d and (s or not m * (m * m - d * d) % p):
            order = double_sizes(p)[d not in square_roots(p)]
        packed = bytearray(width)
        if 0 < order < 2 * bound:
            # Only the plain group test factors through the order of 2E.
            reduced = [min(i % order, -i % order) for i in range(bound + 1)]
            values = {}
            for i, (a, b, c) in relevant:
                t = (reduced[a], reduced[b], reduced[c])
                if t not in values:
                    values[t] = test(t)
                if values[t]:
                    packed[i >> 3] |= 1 << (i & 7)
        else:
            for i, q in relevant:
                if test(q):
                    packed[i >> 3] |= 1 << (i & 7)
        result = int.from_bytes(packed, "little")
        cache[key] = result
        return result

    return allowed


def replay(cert, qs, start, stop):
    n = len(qs)
    live = [(1 << n) - 1] * (stop - start)
    shard = (1 << (stop - start)) - 1
    counts = []
    for stage in cert["stages"]:
        p = stage["p"]
        coords = families(p)
        require(len(coords) == stage["configurations"], f"wrong family count at {p}")
        active = 0
        for j, cols in enumerate(live):
            if cols:
                active |= (1 << (start + j)) | cols
        allowed = masks(p, cert["bound"], [(i, qs[i]) for i in indices(active)], n)
        # A pair survives this stage iff it belongs to at least one of the
        # compatibility rectangles. Record the union within the live pairs.
        compatible = [0] * len(live)
        needed = sum(1 << j for j, cols in enumerate(live) if cols)
        for m, d, s in coords:
            if not needed:
                break
            left = (allowed(m, d, s) >> start) & shard & needed
            if not left:
                continue
            right = allowed(m, s, d)
            if not right:
                continue
            memo = {}
            for j in indices(left):
                before, target = compatible[j], live[j]
                key = (id(before), id(target))
                if key not in memo:
                    # Preserve both objects while their identities are keys.
                    memo[key] = (before, target, before | (right & target))
                compatible[j] = memo[key][2]
                if compatible[j] == target:
                    needed ^= 1 << j
        live = compatible
        count = sum(cols.bit_count() for cols in live)
        counts.append(count)
        if start == 0 and stop == n:
            require(count == stage["survivors"], f"wrong survivor count at {p}")
        else:
            require(count <= stage["survivors"], f"shard exceeds full count at {p}")
        print(p, len(coords), count, flush=True)
    return counts


def locate(cert, signed):
    qs = []
    for row in signed:
        a, b, c = map(abs, map(int, row.split(",")))
        require(gcd(a, b, c) == 1 and max(a, b, c) <= cert["bound"], "out of scope")
        qs.append((min(a, c), b, max(a, c)))
    for q in qs:
        obstruction = preliminary(q)
        if obstruction:
            print(q, obstruction)
            return
    a, b = qs
    for stage in cert["stages"]:
        p = stage["p"]
        coords = families(p)
        require(len(coords) == stage["configurations"], f"wrong family count at {p}")
        if not any(condition(p, m, d, s)(a) and condition(p, m, s, d)(b)
                   for m, d, s in coords):
            print(qs, "verified place", p, "families examined", len(coords))
            return
    raise ValueError(f"uncovered pair {a}, {b}")


def main():
    parser = ArgumentParser()
    parser.add_argument("certificate", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pair", nargs=2, metavar=("ROW", "COLUMN"))
    mode.add_argument("--rows", metavar="START:STOP", help="zero-based half-open profile range")
    args = parser.parse_args()
    cert = json.loads(args.certificate.read_text())
    qs = header(cert)
    if args.pair:
        locate(cert, args.pair)
        return
    start, stop = map(int, args.rows.split(":")) if args.rows else (0, len(qs))
    require(0 <= start <= stop <= len(qs) and (start < stop or not qs), "invalid profile range")
    t0 = perf_counter()
    print(f"bound {cert['bound']} rows {start}:{stop} of {len(qs)}", flush=True)
    counts = replay(cert, qs, start, stop)
    require(counts[-1] == 0, "uncovered profile pairs")
    print(f"verified {(stop - start) * len(qs)} ordered pairs in {perf_counter() - t0:.3f}s")


if __name__ == "__main__":
    main()
