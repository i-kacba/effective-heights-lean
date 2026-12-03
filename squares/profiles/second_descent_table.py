#!/usr/bin/env python3
"""Join the two second-descent certificates with the initial survivor table."""

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE/name).open(newline="",encoding="ascii") as file:
        return list(csv.DictReader(file))


def main():
    endpoints = {(int(r["a"]),int(r["b"])):r for r in read("gaussian-second-500.csv")}
    adjacent = {}
    for line in (HERE/"adjacent-factor-500.out").read_text().splitlines():
        a,b,d,status = line.split(maxsplit=3)
        adjacent[int(a),int(b)] = (int(d),status)
    rows = [r for r in read("two-support-500.csv") if not r["extension_first_obstruction"]]
    fields = ("profile","placement","a","b","norm","factor_degrees","genus_T","genus_d",
              "bad_rational_primes","verdict","reason","independent_result")
    seen = set()
    counts = Counter()
    with (HERE/"second-descent-500.csv").open("w",newline="",encoding="ascii") as file:
        output = csv.writer(file,lineterminator="\n")
        output.writerow(fields)
        for row in rows:
            a,b,norm = (int(row[k]) for k in ("a","b","norm"))
            endpoint = row["placement"] == "endpoints"
            profile = (a,0,b) if endpoint else (0,b,a)
            seen.add(profile)
            bad = ""
            external = ""
            verdict = "retained by this descent"
            if endpoint:
                cert = endpoints[a,b]
                factors = cert["factor_degrees"]
                ds = [tuple(map(int,z.split(":"))) for z in factors.split()]
                genus_T = " ".join(f"{(d-1)//2}:{n}" for d,n in ds)
                genus_d = " ".join(f"{d-1}:{n}" for d,n in ds)
                bad = cert["bad_rational_primes"]
                reason = cert["status"]
                if reason.startswith("excluded"):
                    verdict = "excluded at every height"
                    reason += "; rational norm elliptic curve rank 0"
                elif reason.startswith("unresolved genus-one"):
                    prime13 = int(cert["c"]) % 13 == 0
                    prime17 = int(cert["c"]) % 17 == 0
                    ranks = []
                    if prime13:
                        ranks.append("norm 13 boundary twists ranks 1 and 1 to 2 over K")
                    if prime17:
                        ranks.append("norm 17 boundary twists ranks 1 and 2 over K")
                    reason = "; ".join(ranks)+"; rational-square parameters unresolved"
            else:
                d,status = adjacent[a,b]
                if status.startswith("irreducible"):
                    factors,genus_T,genus_d = f"{d}:1",str((d-1)//2),str(d-1)
                    reason = "irreducible middle factor over K"
                elif status.startswith("PARI factors"):
                    ds = list(map(int,status.split()[2:]))
                    factors = " ".join(f"{k}:{n}" for k,n in sorted(Counter(ds).items()))
                    genus_T = " ".join(str((k-1)//2) for k in ds)
                    genus_d = " ".join(str(k-1) for k in ds)
                    reason = "factorisation computed; arithmetic of the factors unresolved"
                else:
                    factors,genus_T,genus_d = "unresolved","unresolved","unresolved"
                    reason = status
                if (a,b) == (1,5):
                    external = "genus-five Chabauty exclusion in profile-curves/PART2.md; awaiting review"
            output.writerow((str(profile),row["placement"],a,b,norm,factors,genus_T,genus_d,bad,
                             verdict,reason,external))
            counts[500,verdict] += 1
            if norm <= 74:
                counts[74,verdict] += 1
    assert len(seen) == len(rows) == 233
    with (HERE/"two-support-74.csv").open(newline="",encoding="ascii") as file:
        records = list(csv.DictReader(file))
    old = set()
    for r in records[::2]:
        if not r["first_three_column_obstruction_prime"]:
            old.add(tuple(int(r[k]) for k in ("left","middle","right")))
    assert old == {q for q in seen if max(q) <= 74}
    assert [counts[b,"excluded at every height"] for b in (74,500)] == [2,21]
    for key,n in sorted(counts.items()):
        print(*key,n)


if __name__ == "__main__":
    main()

