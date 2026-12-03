#!/usr/bin/env python3
"""Publish the endpoint exclusions following the split-5 certificates."""

import csv
from collections import Counter
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXCLUSIONS = {
    (7,17):(13,()), (7,23):(17,()), (1,239):(13,()), (79,401):(17,()),
    (199,241):(13,(17,)), (31,311):(13,(17,)),
    (217,487):(13,(29,)), (193,497):(13,(29,)),
}


def main():
    with (HERE/"second-descent-500.csv").open(newline="",encoding="ascii") as file:
        rows = list(csv.DictReader(file))
    found = set()
    counts = Counter()
    fields = (*rows[0],"chabauty_status","factor_norm","extra_primes_checked")
    with (HERE/"chabauty-survivors-500.csv").open("w",newline="",encoding="ascii") as file:
        writer = csv.DictWriter(file,fieldnames=fields,lineterminator="\n")
        writer.writeheader()
        for row in rows:
            a,b,norm = (int(row[k]) for k in ("a","b","norm"))
            status = "remaining after these descents"
            number,primes = "",""
            if row["verdict"] == "excluded at every height":
                status = "excluded in Part 4"
            elif row["placement"] == "endpoints" and (a,b) in EXCLUSIONS:
                status = "excluded at every height in Part 5"
                q,extra = EXCLUSIONS[a,b]
                c = isqrt((a*a+b*b)//2)
                assert 2*c*c == a*a+b*b and c%q == 0
                while c%q == 0:
                    c//=q
                for p in extra:
                    assert c%p == 0
                    while c%p == 0:
                        c//=p
                assert c == 1
                number,primes = q," ".join(map(str,extra))
                found.add((a,b))
            counts[500,status]+=1
            if norm<=74:
                counts[74,status]+=1
            writer.writerow(dict(row,chabauty_status=status,factor_norm=number,
                                 extra_primes_checked=primes))
    assert found == set(EXCLUSIONS)
    assert counts[74,"remaining after these descents"] == 29
    assert counts[500,"remaining after these descents"] == 204
    for (bound,status),count in sorted(counts.items()):
        print(bound,count,status)


if __name__ == "__main__":
    main()
