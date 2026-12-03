#!/usr/bin/env python3
"""Verify nonzero Hensel witnesses for the three reversed-only profiles."""

import csv
from math import isqrt
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"sector23"))
from part3_discs import entries


def main():
    cases={(17,7),(41,49),(65,23)}
    primes={p for p in range(3,5001,8) if all(p%d for d in range(2,isqrt(p)+1))}
    seen=set()
    with (HERE/"reversed-witness-5000.csv").open(newline="",encoding="ascii") as file:
        for r in csv.DictReader(file):
            a,b,p,d=(int(r[k]) for k in ("outer_coefficient","centre_coefficient","p","d"))
            assert (a,b) in cases and p in primes and 0<=d<p
            assert (a,b,p) not in seen
            seen.add((a,b,p))
            assert p%8==3
            for value in (1+d,1-d):
                assert pow(value%p,(p-1)//2,p)==1
            aa,da=entries(a,d,p)
            ab,db=entries(b,d,p)
            for x,y in zip(ab,aa):
                A,B=x*da%p,y*db%p
                assert pow((2*B*B-A*A)%p,(p-1)//2,p)==1
    assert seen=={(a,b,p) for a,b in cases for p in primes}
    print(len(primes),"primes p=3 mod 8 through 5000 for each reversed-only profile,",
          len(seen),"nonzero Hensel witnesses verified.")


if __name__=="__main__":
    main()
