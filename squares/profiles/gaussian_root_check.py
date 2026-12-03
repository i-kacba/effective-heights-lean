#!/usr/bin/env python3
"""Independent exact check of the norm-5 root and its collision primes."""

import csv
from functools import cache
from pathlib import Path

from cypari2 import Pari

HERE = Path(__file__).resolve().parent


def homogeneous_psi(n,U,V):
    four_y_squared = 16*U*(U-V)**2

    @cache
    def w(k):
        if k <= 4:
            return (0,1,1,3*U*U-6*U*V-V*V,
                    2*(U**3-5*U*U*V-5*U*V*V+V**3))[k]
        m = k//2
        if k % 2:
            lhs = w(m+2)*w(m)**3
            rhs = w(m-1)*w(m+1)**3
            return lhs*four_y_squared-rhs if m % 2 == 0 else lhs-rhs*four_y_squared
        return w(m)*(w(m+2)*w(m-1)**2-w(m-2)*w(m+1)**2)

    return w(n)


def main():
    pari = Pari()
    x = pari("x")
    t = pari.Mod(x,x*x)
    pi = 1+2*pari("I")
    z = pi+t
    orders = 0
    with (HERE/"gaussian-second-500.csv").open(newline="",encoding="ascii") as file:
        rows = [r for r in csv.DictReader(file) if r["status"] == "excluded by norm-5 factor"]
    for row in rows:
        a,b = (int(row[k]) for k in ("a","b"))
        A = (-1)**((a-1)//2)*homogeneous_psi(a,z,1)
        C = (-1)**((b-1)//2)*homogeneous_psi(b,z,1)
        B = homogeneous_psi(a,1,z)
        D = homogeneous_psi(b,1,z)
        H = ((C*B)**2+(A*D)**2).lift()
        assert H.polcoef(0) == 0, (a,b)
        derivative = H.polcoef(1)
        number = int(derivative.real())**2+int(derivative.imag())**2
        assert number
        support = []
        for p in (int(s) for s in row["bad_rational_primes"].split()):
            if p == 2:
                e = (number & -number).bit_length()-1
                number >>= e
            else:
                e = 0
            while number % p == 0:
                e += 1
                number //= p
            if e:
                support.append((p,e))
        assert number == 1
        print(a,b,"support and valuations of norm of derivative:", support,flush=True)
        orders += 1
    assert orders == 21
    print("Independently checked linear roots and collision supports:", orders)


if __name__ == "__main__":
    main()

