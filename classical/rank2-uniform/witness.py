"""Construct a rational witness for the Gram and six-label metric constraints."""

import argparse
import json
from fractions import Fraction as F
from itertools import permutations


PARAMETERS = (
    (F(0), F(11, 20), F(7, 5)),
    (F(1, 21), F(4, 7), F(3, 2)),
    (F(1, 10), F(3, 5), F(8, 5)),
)


def build(n):
    points = []
    for i, row in enumerate(PARAMETERS):
        for j in range(3):
            u = F(1, 100*n) if i == j == 0 and n else row[(i+j) % 3]
            points.append(((1-u*u)/(1+u*u), 2*u/(1+u*u)))

    packets = [tuple(3*i+p[i] for i in range(3)) for p in permutations(range(3))]
    masses = []
    for c in range(9):
        through = [p for p in packets if c in p]
        probs = []
        for packet in through:
            a, b = [i for i in packet if i != c]
            g = sum(x*y for x, y in zip(points[a], points[b]))
            probs.append((1+2*g)/3)
        p, q = probs
        masses.append([p*q, p*(1-q), (1-p)*q, (1-p)*(1-q)])
    return {
        "points": [[str(v) for v in x] for x in points],
        "singleton_masses": [[str(m) for m in row] for row in masses],
        "balanced_cut_weight": "1/4",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", nargs="?", type=int, default=0)
    args = parser.parse_args()
    if args.n < 0:
        parser.error("n must be nonnegative")
    print(json.dumps(build(args.n), indent=2))
