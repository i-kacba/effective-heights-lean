#!/usr/bin/env python3
"""Degree certificates for the shifted saturated descent factors."""

import argparse
import csv
from functools import lru_cache
from pathlib import Path
from resource import RLIMIT_AS, setrlimit
import sys

from flint import nmod_poly

from adjacent_factor import coordinates, psi
from gaussian_root_check import homogeneous_psi

HERE = Path(__file__).resolve().parent
SPLIT = (17,41,73,89,97,113,137,193,233,241,257,281,313,337,353,401,
         409,433,449,457,521,569,577,593,601)


@lru_cache(maxsize=32)
def shifted(n,p):
    d=nmod_poly([0,1],p)
    r=(n*n-1)//4
    A=homogeneous_psi(n,(1+d)**2,(1-d)**2)*pow(
        (-1)**((n-1)//2)*pow(2,r,p)%p,-1,p)
    _,b=coordinates(n,p)
    co=[0]*(2*r+1)
    co[::2]=[int(b[k]) for k in range(r+1)]
    return A,nmod_poly(co,p)


def middle(n,p):
    def square_parameter(f):
        co=[0]*(2*f.degree()+1)
        co[::2]=[int(c) for c in f.coeffs()]
        return nmod_poly(co,p)
    return tuple(square_parameter(f) for f in coordinates(n,p))


def pair(a,b,p,central=False):
    method=middle if central else shifted
    A,B=method(a,p)
    C,D=method(b,p)
    return C*B,A*D


def degree_screen(a,b,kind,central=False):
    d=(a*a+b*b-2)//2
    square=-1 if kind=="endpoints" else 2
    possible=(1<<(d+1))-1
    signatures=[]
    for p in SPLIT:
        U,V=pair(a,b,p,central)
        roots=[r for r in range(p) if (r*r-square)%p==0]
        assert len(roots)==2
        for r in roots:
            f=U+r*V
            if f.degree()!=d or f.gcd(f.derivative()).degree():
                continue
            ds=[factor.degree() for factor,e in f.factor()[1]]
            assert sum(ds)==d
            mask=1
            for n in ds:
                mask|=mask<<n
            next_mask=possible&mask
            if next_mask!=possible:
                signatures.append((p,r,ds))
                possible=next_mask
            if possible==(1<<d)+1:
                return [],signatures
        psi.cache_clear()
        shifted.cache_clear()
    return [k for k in range(1,d//2+1) if possible>>k&1],signatures


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--norm",type=int,default=74)
    parser.add_argument("--middle-adjacent",action="store_true")
    args=parser.parse_args()
    setrlimit(RLIMIT_AS,(1_500_000_000,1_500_000_000))
    with (HERE/"remaining-two-support-74.csv").open(newline="",encoding="utf-8") as file:
        rows=list(csv.DictReader(file))
    # Read the oriented coefficient convention from the previous ledger.
    with (HERE/"chabauty-survivors-500.csv").open(newline="",encoding="ascii") as file:
        old={r["profile"]:r for r in csv.DictReader(file)}
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(("profile","degree_in_d","possible_proper_factor_degrees_le_half",
                  "split_reduction_degree_certificates"))
    for row in rows:
        if int(row["norm"])>args.norm:
            continue
        if args.middle_adjacent and row["placement"]!="adjacent":
            continue
        r=old[row["profile"]]
        a,b=map(int,(r["a"],r["b"]))
        candidates,cert=degree_screen(a,b,row["placement"],args.middle_adjacent)
        out.writerow((row["profile"],(a*a+b*b-2)//2,str(candidates),str(cert)))
        sys.stdout.flush()


if __name__=="__main__":
    main()

