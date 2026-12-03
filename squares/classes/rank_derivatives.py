"""Central derivatives for the unresolved interval and the rank-three threshold."""

import argparse
import json
from math import isqrt
import subprocess

from flint import arb, ctx


def direct_coefficients(n, conductor, limit):
    def prime_trace(p):
        if conductor % p == 0:
            return 0
        squares = {i*i % p for i in range(1, p)}
        residues = ((x*x*x - n*n*x) % p for x in range(p))
        return -sum(0 if y == 0 else 1 if y in squares else -1 for y in residues)

    values = [0, 1]
    for k in range(2, limit+1):
        p = next((p for p in range(2, isqrt(k)+1) if k % p == 0), k)
        u, exponent = k, 0
        while u % p == 0:
            u, exponent = u//p, exponent+1
        power = prime_trace(p)
        if conductor % p:
            previous = 1
            for _ in range(1, exponent):
                previous, power = power, prime_trace(p)*power-p*previous
        values.append(values[u]*power)
    return values[1:]


def derivative(gp, n):
    statements = f"""
default(nbthreads,1);
E=ellinit([0,0,0,-{n}^2,0]); N=ellglobalred(E)[1]; w=ellrootno(E);
M=2*(sqrtint(N)+1);
print([N,w,M,ellan(E,M)]);
quit
"""
    run = subprocess.run([gp, "-fq"], input=statements, capture_output=True,
                         check=True, text=True, timeout=90)
    assert not run.stderr, run.stderr
    N, sign, terms, coefficients = json.loads(run.stdout)
    assert N == (32 if n%2 else 16)*n*n and sign == -1 and len(coefficients) == terms
    check = 256
    assert coefficients[:check] == direct_coefficients(n, N, check)
    ctx.prec = 96
    alpha = 2*arb.pi()/arb(N).sqrt()
    partial = sum((a*(alpha*m).expint(1)/m for m, a in enumerate(coefficients, 1) if a), arb(0))
    tail = 4*(-(terms+1)*alpha).exp()/(alpha*(terms+1)*(1-(-alpha).exp()))
    value = 2*partial + arb(0, tail.upper())
    scale = 10**9
    lo = int((value*scale).lower().floor().unique_fmpz())
    hi = int((value*scale).upper().ceil().unique_fmpz())
    assert lo > 0
    return dict(n=n, conductor=N, root_number=sign, terms=terms,
                derivative_lower_times_1e9=lo, derivative_upper_times_1e9=hi,
                direct_coefficient_count=check)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--n", type=int, nargs="+",
                        default=(205,221,438,445,582,646,791,799,901,943,959,1158,1205,3805))
    args = parser.parse_args()
    for n in args.n:
        print(json.dumps(derivative(args.gp, n), separators=(",",":")))


if __name__ == "__main__":
    main()
