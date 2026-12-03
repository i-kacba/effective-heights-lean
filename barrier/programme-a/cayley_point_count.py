"""Count smooth points on non-diagonal value sections over small prime fields."""

import argparse
from itertools import combinations, product
from math import isqrt
from time import monotonic


LINEAR = [
    [(int((r+c) % 3 == 1), int((r+c) % 3 == 2),
      int((r-c) % 3 == 1), int((r-c) % 3 == 2)) for c in range(3)]
    for r in range(3)
]


def derivative(values, rows, prime):
    gradient = []
    for i, (a, b, c) in enumerate(rows):
        j, k = (i+1) % 3, (i+2) % 3
        h = (a+b)*c - (a-b)**2
        weights = (
            3*h*h*(c-2*(a-b)) - 54*a*b*b*c*c,
            3*h*h*(c+2*(a-b)) - 54*a*a*b*c*c,
            3*h*h*(a+b) - 54*a*a*b*b*c,
        )
        gradient.append([
            sum(weight * (values[j][column]*LINEAR[k][column][u]
                          + values[k][column]*LINEAR[j][column][u])
                for column, weight in zip((j, k, i), weights)) % prime
            for u in range(4)
        ])
    for columns in combinations(range(4), 3):
        a, b, c = ([row[k] for k in columns] for row in gradient)
        det = a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
        if det % prime:
            return True
    return False


def count(prime):
    start = monotonic()
    valid = [[((a+b-(a-b)**2)**3-27*a*a*b*b) % prime == 0
              for b in range(prime)] for a in range(prime)]
    inv = [None] + [pow(x, -1, prime) for x in range(1, prime)]
    xs = [(0,x,y) for x, y in product(range(prime), repeat=2)]
    smooth, singular = 0, 0
    for x in xs[1:]:
        for y in xs:
            values = (
                (1, (1+x[1]+y[2]) % prime, (1+x[2]+y[1]) % prime),
                ((1+x[1]+y[1]) % prime, (1+x[2]) % prime, (1+y[2]) % prime),
                ((1+x[2]+y[2]) % prime, (1+y[1]) % prime, (1+x[1]) % prime),
            )
            if not all(all(row) for row in values):
                continue
            rows = []
            for i in range(3):
                j, k = (i+1) % 3, (i+2) % 3
                a, b, c = (values[j][l]*values[k][l] % prime for l in (j,k,i))
                if not valid[a*inv[c] % prime][b*inv[c] % prime]:
                    break
                rows.append((a,b,c))
            if len(rows) != 3:
                continue
            a,b,c = rows[0]
            if ((a-b-c)**2-4*b*c) % prime == 0:
                continue
            if derivative(values, rows, prime):
                smooth += 1
            else:
                singular += 1
    print(f"prime {prime}: smooth {smooth}, singular {singular}, "
          f"elliptic upper {prime+1+isqrt(4*prime)}, elapsed {monotonic()-start:.3f}s",
          flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", nargs="+", type=int)
    args = parser.parse_args()
    for p in args.primes:
        count(p)
