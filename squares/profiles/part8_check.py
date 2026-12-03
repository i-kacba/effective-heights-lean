#!/usr/bin/env python3
"""Independent small-prime value search and direct group-law checks."""

from itertools import product
from pathlib import Path
import sys

from cypari2 import Pari

import part8_search as search

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "reviews" / "squares-profile-curves"))
from plane import multiples, plane

PARI = Pari()
PARI.default("nbthreads", 1)


def signed_words(word, xs, d, p):
    """Check all independent ordinate signs via PARI on the given twist."""
    E = PARI.ellinit([PARI.Mod(-d*d, p), PARI.Mod(0, p)])
    ordinates = []
    for x in xs:
        cells = [(x+j*d) % p for j in (-1, 0, 1)]
        assert all(search.square(k, p) for k in cells)
        y = int(PARI.sqrt(PARI.Mod(cells[0]*cells[1]*cells[2], p)).lift())
        ordinates.append(y)
    result = []
    for signs in product((1, -1), repeat=2):
        ys = (ordinates[0], signs[0]*ordinates[1], signs[1]*ordinates[2])
        points = [PARI([PARI.Mod(x, p), PARI.Mod(y, p)]) for x, y in zip(xs, ys)]
        multiples_ = [E.ellmul(P, n) for n, P in zip(word, points)]
        if len(E.elladd(E.elladd(*multiples_[:2]), multiples_[2])) == 1:
            result.append(ys)
    return result


def direct_plane(index, p, f):
    # Literal grid scan using the independently derived characteristic-zero equation.
    fd, fs = f.derivative(0), f.derivative(1)
    nonzero_squares = {x*x % p for x in range(1, p)}
    result = set()
    for d, s in product(range(p), repeat=2):
        if not all((1+i*s+j*d) % p in nonzero_squares
                   for i, j in product((-1, 0, 1), repeat=2)):
            continue
        if int(f(d, s)) % p == 0 and (int(fd(d, s)) % p or int(fs(d, s)) % p):
            if d and s:
                word = search.WORDS[index]
                assert signed_words(word, (1-s, 1, 1+s), d, p)
            result.add((d, s))
    return result


def verify_point(index, p, data):
    word = [c if c != 5 else -5 for c in search.WORDS[index]]
    E = PARI.ellinit([PARI.Mod(-1, p), PARI.Mod(0, p)])
    a, b, u, v = data
    Q = PARI([PARI.Mod(a, p), PARI.Mod(b, p)])
    R = PARI([PARI.Mod(u, p), PARI.Mod(v, p)])
    assert E.ellisoncurve(Q) and E.ellisoncurve(R)
    raw = E.elladd(R, E.ellmul(Q, 3)), R, E.elladd(R, E.ellmul(Q, -2))
    points = [raw[j] for j in search.POSITIONS[index]]
    xs = [int(P[0].lift()) for P in points]
    assert (xs[0]-2*xs[1]+xs[2]) % p == 0
    values = {(x+j) % p for x, j in product(xs, (-1, 0, 1))}
    assert len(values) == 9
    assert all(PARI.issquare(PARI.Mod(x,p)) and x for x in values)
    M = [E.ellmul(P, n) for P, n in zip(points, word)]
    assert len(E.elladd(E.elladd(M[0], M[1]), M[2])) == 1
    grad = [int(P[1].lift())*w for w, P in zip((1, -2, 1), points)]
    assert any((word[i]*grad[j]-word[j]*grad[i]) % p
               for i, j in ((0, 1), (0, 2), (1, 2)))
    print("PARI signed check", search.WORDS[index], p, data, flush=True)


def verify_signed_points(index):
    for p in (59, 67, 83, 107, 139, 211, 283, 1009, 1310999):
        if p % 8 in (3, 5):
            data = search.fast(index, p)
            if data is not None:
                verify_point(index, p, data)


def verify_exceptional_points():
    import re

    log = Path(__file__).with_name("part8-bad-witnesses.out").read_text()
    for c, p, coords in re.findall(
            r"exceptional prime \(2, ([35]), [35]\) (\d+) signed (.+)", log):
        verify_point(0 if c == "3" else 1, int(p), tuple(map(int, coords.split())))


def main():
    mult = multiples(5)
    for index, word in enumerate(search.WORDS):
        raw = plane(word, mult)
        f, = [g for g, _ in raw.factor()[1] if g.total_degree() > 1]
        assert f == search.plane(index) or f == -search.plane(index)
        for p in (7, 11, 13, 17, 19, 23, 31, 43, 59, 67, 101):
            direct = direct_plane(index, p, f)
            assert direct == search.affine_units(index, p, all_points=True)
            print("direct residue check", word, p, len(direct), flush=True)
        verify_signed_points(index)

    verify_exceptional_points()

    for word, p, u, v, d in (
        ((2, 3, 5), 122201, 23764, 63094, 3),
        ((2, 5, 3), 339841, 7777, 92000, 1),
    ):
        xs = [d*(2*u-v) % p, d*u % p, d*v % p]
        values = {(x+j*d) % p for x, j in product(xs, (-1, 0, 1))}
        assert len(values) == 9 and all(values)
        yes = signed_words(word, xs, d, p)
        assert len(yes) == 1
        print("independent test on referee's point", word, p, yes[0], flush=True)


if __name__ == "__main__":
    main()

