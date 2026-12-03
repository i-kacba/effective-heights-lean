"""Light checks of the q=29 branch field's signature and rational two-torsion."""
from itertools import combinations
from pathlib import Path
import sys

from cypari2 import Pari
from flint import fmpz_poly, nmod_poly

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sector23"))
from part4_pell import columns


def reverse(poly):
    return fmpz_poly(list(reversed(poly.coeffs())))


def count_open_unit_interval(poly):
    # g(z) = (z+1)^deg(f) f(1/(z+1)) maps (0,infinity) onto (0,1).
    x = fmpz_poly([0, 1])
    signs = [coefficient > 0 for coefficient in reverse(poly)(x+1) if coefficient]
    variations = sum(a != b for a, b in zip(signs, signs[1:]))
    if variations <= 1:
        return variations
    degree = poly.degree()
    left = fmpz_poly([int(c) << (degree-i) for i, c in enumerate(poly)])
    assert left(1) != 0
    return count_open_unit_interval(left) + count_open_unit_interval(left(x+1))


def main():
    (a, b), _ = columns()
    f = 2*b**2 - a**2
    assert (a.degree(), b.degree(), f.degree(), f(0)) == (210, 210, 420, 41**2)
    assert f(-1) and f(1)
    x = fmpz_poly([0, 1])
    intervals = [count_open_unit_interval(h) for h in (reverse(f(-x)), f(-x), f, reverse(f))]
    assert intervals == [13, 14, 28, 15]
    pari = Pari()
    pari.default("nbthreads", 1)
    pari.allocatemem(48 << 20, silent=True)
    assert pari.polsturm(pari.Polrev([int(c) for c in f])) == sum(intervals)
    print("Real roots across -1, 0, 1:", intervals, "signature:", (70, 175))
    for p in (3, 17):
        fp = nmod_poly([int(c) % p for c in f], p)
        assert fp.degree() == 420 and fp.gcd(fp.derivative()).degree() == 0
    cycles = sorted(h.degree() for h, e in fp.factor()[1])
    assert cycles == [1, 7, 12, 22, 75, 100, 203]
    halves = [s for i in range(len(cycles)+1) for s in combinations(cycles, i) if sum(s) == 210]
    assert set(halves) == {(7, 203), (1, 12, 22, 75, 100)}
    print("Frobenius at 17:", cycles, "unique complementary pair:", halves)


if __name__ == "__main__":
    main()

