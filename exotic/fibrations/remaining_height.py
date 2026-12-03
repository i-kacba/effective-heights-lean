"""Sieve the physical t=1/3 line by the common denominator of its normalized roots."""
from functools import lru_cache
from math import gcd
from sys import argv
from residual_search import iroot

SHIFTS = (-999,46657,47385)
CRT_PRIMES = (523,331,271,379)
EXTRA_PRIMES = (631,613,967,661,907,811,367,349)


def allowed(p):
    cubes = {pow(n,3,p) for n in range(p)}
    return [n for n in range(p) if all((n**3-a)%p in cubes for a in SHIFTS)]


@lru_cache(maxsize=16)
def classes(primes):
    modulus,residues = 1,[0]
    for p in primes:
        inv = pow(modulus,-1,p)
        residues = [r+modulus*((v-r)*inv%p) for r in residues for v in allowed(p)]
        modulus *= p
    return modulus,residues


def run(height):
    assert not allowed(61) and not allowed(211)
    step = 61*211
    assert all(allowed(p) for p in CRT_PRIMES)
    masks = [(p,frozenset(allowed(p))) for p in EXTRA_PRIMES]
    hits = []
    tested = 0
    for d in range(step,height+1,step):
        m,rs = classes(tuple(p for p in CRT_PRIMES if d%p))
        tests = [(p,{(d*x)%p for x in mask}) for p,mask in masks if d%p]
        for r in rs:
            for n in range((r*d)%m,37*d,m):
                if not n or any(n%p not in mask for p,mask in tests) or gcd(n,d)!=1:
                    continue
                tested += 1
                vals = [n**3+999*d**3,47385*d**3-n**3,46657*d**3-n**3]
                if all(v>0 and iroot(v)**3==v for v in vals):
                    hits.append((n,d))
    print("denominator bound",height,"exact final checks",tested,"solutions",hits)


if __name__ == "__main__":
    run(int(argv[1]) if len(argv)>1 else 10**8)
