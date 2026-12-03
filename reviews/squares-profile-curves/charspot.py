"""Referee's spot-check of one character quotient of the (0,5,1) root component.

For y^2 = C_0(d) = 2B(d^2)^2 - A(d^2)^2 (genus 11) at p = 3, count points over
F_{3^k}, k = 1..11, by brute force (python-flint finite fields), build the full
L-polynomial by Newton's identities and the functional equation, and compare
with PARI's hyperellcharpoly; then test for factors Z^2 - tZ + 3, |t| <= 3.

Usage: python3 -B charspot.py
"""

from itertools import product

from cypari2 import Pari
from flint import fq_default_ctx

P, G = 3, 11


def poly_coeffs():
    pari = Pari()
    t = pari("x")
    T = t**2
    A = (5*T**2 - 2*T + 1)*(T**4 - 12*T**3 - 26*T**2 + 52*T + 1)
    B = (T**2 - 2*T + 5)*(T**4 + 52*T**3 - 26*T**2 - 12*T + 1)
    h = 2*B**2 - A**2
    return pari, [int(c) for c in pari.Vec(h)]       # high to low


def count(coeffs, k):
    F = fq_default_ctx(P, k, "a")
    total = 0
    cs = [F(c % P) for c in coeffs]
    for digits in product(range(P), repeat=k):
        x = F(list(digits))
        y = F(0)
        for c in cs:
            y = y*x + c
        total += 1 if y == 0 else (2 if y.is_square() else 0)
    lead = F(coeffs[0] % P)
    total += 2 if lead.is_square() else 0             # even degree: two points at infinity if square
    return total


def main():
    pari, coeffs = poly_coeffs()
    assert len(coeffs) - 1 == 24
    counts = [count(coeffs, k) for k in range(1, G + 1)]
    a = [P**k + 1 - n for k, n in enumerate(counts, 1)]   # power sums of Frobenius roots
    c = [1]
    for k in range(1, G + 1):
        s = sum(c[k - i]*a[i - 1] for i in range(1, k + 1))
        assert s % k == 0
        c.append(-s//k)
    L = c + [P**j*c[G - j] for j in range(1, G + 1)]      # coefficients of det(1 - F u)
    charpoly = list(L)                                    # reversed: Z^22 + c1 Z^21 + ...
    mine = pari.Pol(charpoly)
    theirs = pari.hyperellcharpoly(pari.Pol(coeffs)*pari.Mod(1, P))
    print("brute-force L-polynomial equals PARI hyperellcharpoly:", mine == theirs)
    assert mine == theirs
    z = pari("x")
    bad = [t for t in range(-3, 4) if mine % (z**2 - t*z + P) == 0]
    print("factors Z^2 - tZ + 3 with |t|<=3:", bad)
    assert not bad


if __name__ == "__main__":
    main()
