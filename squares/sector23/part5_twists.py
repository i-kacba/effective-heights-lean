"""Classify every bare conic in the eight-prime rational twist menus."""
from itertools import product
from math import prod
from part5_factors import pari

MENUS = {
    235: (13, 59, 349, 1021, 7321, 9349, 190979, 1310999),
    253: (37, 151, 479, 1021, 1789, 3433, 107339, 521041),
}


def verify():
    for triangle, primes in MENUS.items():
        for field in (2, -1):
            eligible = {p for p in primes if pow(field, (p-1)//2, p) == 1}
            totals = [0, 0]
            for selection in product((False, True), repeat=len(primes)):
                chosen = [p for p, use in zip(primes, selection) if use]
                for sign, dyadic in product((1, -1), (1, 2)):
                    t = sign * dyadic * prod(chosen)
                    # The real conic has norm -t, the Gaussian conic norm 2t.
                    norm = -t if field == 2 else 2*t
                    predicted = set(chosen) <= eligible and (field == 2 or t > 0)
                    local = all(pari.hilbert(norm, field, p) == 1
                                for p in (0, 2, *primes))
                    assert local == predicted, (triangle, field, t)
                    totals[int(local)] += 1
            print(triangle, field, sorted(eligible), 'empty / soluble', totals)
            assert sum(totals) == 1024


if __name__ == '__main__':
    verify()
