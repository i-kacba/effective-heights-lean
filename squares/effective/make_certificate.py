#!/usr/bin/env python3
"""Materialize first-place witnesses from the original sieve.

The reviewer should use check_certificate.py, which does not import this file
or the original sieve.
"""

from argparse import ArgumentParser
from collections import defaultdict
from gzip import GzipFile
from itertools import product
from json import dumps
from time import perf_counter

from sieve import (CERTIFICATE_PRIMES, allowed_additive, modular_profile_test,
                  possible_good_double_orders, primes_through, profiles,
                  square_step_units, squares_to_roots)


BYTE_BITS = tuple(tuple(i for i in range(8) if b & (1<<i)) for b in range(256))


def bits(mask):
    length = mask.bit_length()
    if length > 512 and mask.bit_count() > 64:
        for offset,byte in enumerate(mask.to_bytes((length+7)//8,"little")):
            for i in BYTE_BITS[byte]:
                yield 8*offset+i
        return
    while mask:
        move = mask & -mask
        yield move.bit_length()-1
        mask ^= move


def first_place_certificate(bound, primes, *, summary=False):
    """Return records and any ordered pairs not covered by the chosen places."""
    qs = [q for q in profiles(bound) if sorted(q) not in ([0,1,1],[1,1,2])]
    mask_all = (1<<len(qs))-1
    live = [mask_all]*len(qs)
    tables = [
        (2, tuple((1,d,s) for d,s in product(range(0,128,8),repeat=2)), 64, 128),
        (3, tuple((1,d,s) for d,s in product(range(0,9,3),repeat=2)), 9, 9),
    ]
    tables += [(p,None,0,0) for p in primes]
    records = []
    for p,coords,mod,modroot in tables:
        if coords is None:
            coords = square_step_units(p)
        active = 0
        for i,row in enumerate(live):
            if row:
                active |= row | 1<<i
        eligible = [(i,qs[i]) for i in bits(active)]
        unseen = live.copy()
        remaining_rows = sum(1<<i for i,row in enumerate(unseen) if row)
        cache = {}

        def allowed(m,d,s):
            key = (d*d % modroot,s) if mod else (m,d,s)
            if key not in cache:
                predicate = (lambda q: allowed_additive(q,d,s,mod,modroot)) if mod else (
                    modular_profile_test(p,d,s,3*bound,m))
                # In the ordinary finite group branch, reduce coefficients by
                # #2E. Do not do so on the equal-abscissa first-digit branch.
                period = 0
                if not mod and d and (s or not m*(m*m-d*d)%p):
                    period = possible_good_double_orders(p)[d not in squares_to_roots(p)]
                if 0 < period < 2*bound:
                    raw = predicate
                    memo = {}
                    representatives = [min(x%period,-x%period) for x in range(bound+1)]
                    def predicate(q):
                        h = (representatives[q[0]],representatives[q[1]],representatives[q[2]])
                        if h not in memo:
                            memo[h] = raw(h)
                        return memo[h]
                packed = bytearray((len(qs)+7)//8)
                for i,q in eligible:
                    if predicate(q):
                        packed[i//8] |= 1 << (i%8)
                cache[key] = int.from_bytes(packed,"little")
            return cache[key]

        seen = 0
        for m,d,s in coords:
            seen += 1
            applicable = allowed(m,d,s) & remaining_rows
            if applicable:
                complement = ~allowed(m,s,d)
                updates = {}
                for i in bits(applicable):
                    old = unseen[i]
                    key = id(old)
                    if key not in updates:
                        # Keep a reference to old for this family so its id
                        # cannot be reused while the cached result is live.
                        updates[key] = (old,old & complement)
                    unseen[i] = updates[key][1]
                    if not unseen[i]:
                        remaining_rows ^= 1<<i
            if not remaining_rows:
                break  # every live pair already has a witness of local compatibility

        erasures = defaultdict(int)
        removed_any = False
        for i,removed in enumerate(unseen):
            if removed:
                removed_any = True
                if not summary:
                    erasures[removed] |= 1<<i
                live[i] ^= removed
        assert not removed_any or seen==len(coords)
        count = sum(x.bit_count() for x in live)
        print(f"{p:>4}  {len(coords):>6}  {seen:>6}  {count:>12}",flush=True)
        records.append({
            "p":p, "configurations":len(coords), "examined":seen, "survivors":count,
            "rectangles":[[format(rows,"x"),format(cols,"x")]
                          for cols,rows in erasures.items()],
        })
        if count == 0:
            break

    return {"version":1,"bound":bound,"character_exclusion":False,
            "profiles":qs,"stages":records}, live


def main():
    parser = ArgumentParser()
    parser.add_argument("bound",type=int)
    parser.add_argument("--prime-max",type=int,default=587)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--output")
    output.add_argument("--compact-output",
                        help="write a first-place certificate with implicit rectangles")
    parser.add_argument("--summary",action="store_true",
                        help="print exact stage counts without retaining the certificate rectangles")
    args = parser.parse_args()
    if args.summary and args.output:
        parser.error("--summary cannot write a full certificate")
    enough = set(primes_through(args.prime_max))
    chosen = tuple(p for p in CERTIFICATE_PRIMES if p in enough)
    chosen += tuple(p for p in sorted(enough) if p>CERTIFICATE_PRIMES[-1])
    print("   p families visited ordered-live",flush=True)
    t0 = perf_counter()
    cert, rows = first_place_certificate(args.bound,chosen,
                                         summary=args.summary or bool(args.compact_output))
    count = sum(x.bit_count() for x in rows)
    print(f"bound {args.bound}, profiles {len(rows)}, live {count}, {perf_counter()-t0:.3f}s",flush=True)
    if count <= 30:
        print("survivors",[(cert["profiles"][i],cert["profiles"][j])
                           for i,row in enumerate(rows) for j in bits(row)])
    if args.output:
        with open(args.output,"wb") as target, GzipFile(filename="", mode="wb", fileobj=target,
                                                        mtime=0,compresslevel=3) as out:
            out.write((dumps(cert,separators=(",",":"))+"\n").encode())
    if count:
        raise SystemExit(2)
    if args.compact_output:
        compact = {"format":"first-place-compact-1", "bound":args.bound,
                   "profiles":len(rows),
                   "stages":[{k:v for k,v in stage.items() if k != "rectangles"}
                             for stage in cert["stages"]]}
        with open(args.compact_output,"w") as target:
            target.write(dumps(compact,indent=2)+"\n")


if __name__ == "__main__":
    main()

