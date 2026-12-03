#!/usr/bin/env python3
"""Gaussian factor degrees and second-descent certificates for endpoint pairs."""

from collections import Counter
import csv
from itertools import product
from math import isqrt, prod
from pathlib import Path
import sys

from adjacent_factor import pair, psi

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"sector23"))
from part3_discs import entries, residue_charts


def factor(n):
    answer = []
    p = 2
    while p*p <= n:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if k:
            answer.append((p,k))
        p += 1
    if n > 1:
        answer.append((n,1))
    return answer


def degrees(factors):
    out = []
    for exponents in product(*(range(2*e+1) for _,e in factors)):
        if any(exponents):
            phi = prod((p-1)*p**(k-1) for (p,e),k in zip(factors,exponents) if k)
            assert phi % 4 == 0
            out.extend((phi//4,phi//4))
    return sorted(out)


def exact_degrees(a,b):
    from cypari2 import Pari
    pari = Pari()
    x,y = pari("x"),pari("y")
    U,V = pair(a,b,0)
    u = pari.Polrev([int(c) for c in U.coeffs()],x)
    v = pari.Polrev([int(c) for c in V.coeffs()],x)
    return sorted(int(f.poldegree()) for f in pari.nffactor(y*y+1,u+pari.Mod(y,y*y+1)*v)[0])


def symbolic_entries(n,d,p):
    # Generate whole polynomials and then evaluate. The main sieve evaluates
    # a scalar recurrence directly at translated finite-field abscissae.
    w = psi(n,p)
    inverse = pow(d,-1,p)
    e = (n*n-1)//2
    denominator = pow(d,e,p)*int(w(inverse*inverse % p)) % p
    values = []
    for h in (-1,0,1):
        den = (1-h*d) % p
        assert den
        t = (h+(3*h*h-1)*d*pow(den,-1,p)) % p
        values.append(pow(den,e,p)*int(w(t*t % p))*pow(int(w(h*h)),-1,p) % p)
    return values,denominator


def candidate_pi_discs(a,b,p):
    sq = {j*j % p for j in range(p)}
    roots = [r for r in range(p) if (r*r+1) % p == 0]
    eps = int(a%8 != b%8)
    raw = set()
    allowed = set()
    for d in range(p):
        if ((d*d-1)**2+4) % p or (1+d) % p not in sq or (1-d) % p not in sq:
            continue
        na,da = symbolic_entries(a,d,p)
        nb,db = symbolic_entries(b,d,p)
        ratio = [(x*da % p,y*db % p) for x,y in zip(nb,na)]
        if any(2*(U*U+V*V) % p not in sq for U,V in ratio):
            continue
        raw.add(d)
        if all((U+r*V)*(1+r)*r**eps % p in sq for U,V in ratio for r in roots):
            allowed.add(d)
    return raw,allowed


def ep_rows():
    with (HERE/"two-support-500.csv").open(newline="",encoding="ascii") as file:
        return [r for r in csv.DictReader(file) if r["placement"] == "endpoints"
                and not r["extension_first_obstruction"]]


def main():
    out = csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(("a","b","c","factor_degrees","bad_rational_primes","pi_discs","status"))
    for row in ep_rows():
        a,b = (int(row[k]) for k in ("a","b"))
        c = isqrt(int(row["direct"]))
        assert a*a+b*b == 2*c*c
        facts = factor(c)
        ds = degrees(facts)
        assert sum(ds) == (a*a+b*b-2)//4
        if (a,b) in {(1,7),(7,17),(7,23)}:
            assert exact_degrees(a,b) == ds
            psi.cache_clear()
        scans = []
        if c % 5 == 0:
            for p,k in facts:
                if p == 5:
                    continue
                raw,allowed = residue_charts((a,0,b),p,entries)
                raw = {d for d in raw if d is not None and ((d*d-1)**2+4) % p == 0}
                allowed = {d for d in allowed if d is not None and ((d*d-1)**2+4) % p == 0}
                assert (raw,allowed) == candidate_pi_discs(a,b,p)
                scans.append((p,sorted(raw),sorted(allowed)))
                psi.cache_clear()
            status = "excluded by norm-5 factor" if all(not e[2] for e in scans) else "unresolved norm-5 twists"
        else:
            status = "unresolved genus-one factors over K" if min(ds) <= 4 else "factors of degree at least seven"
        out.writerow((a,b,c," ".join(f"{e}:{k}" for e,k in sorted(Counter(ds).items())),
                      " ".join(map(str,[2]+[p for p,k in facts])), str(scans),status))
        sys.stdout.flush()


if __name__ == "__main__":
    main()

