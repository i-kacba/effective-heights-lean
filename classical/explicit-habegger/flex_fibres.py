"""Characteristic-zero chart certificates for the Part 3 lattice and flex offsets."""

from collections import Counter
from functools import lru_cache
from itertools import product

from flint import fmpq_poly, fmpz_poly
from sympy import QQ
from sympy.polys.fields import field


R, u = field("u", QQ)
PACKETS = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
           (0, 3, 6), (1, 4, 7), (2, 5, 8))
RELATION_SLOTS = (0, 1, 2, 3, 4, 6, 7)


class Element:
    """An element of Q[u]/f for an irreducible f."""

    def __init__(self, value, f):
        self.f = f
        self.value = fmpq_poly(value) % f

    def __add__(self, other):
        other = other.value if isinstance(other, Element) else other
        return Element(self.value + other, self.f)

    __radd__ = __add__

    def __neg__(self):
        return Element(-self.value, self.f)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other.value if isinstance(other, Element) else other
        return Element(self.value * other, self.f)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Element(1, self.f)
        for _ in range(n):
            out *= self
        return out

    def __truediv__(self, other):
        poly = other.value if isinstance(other, Element) else fmpq_poly(other)
        if not poly:
            raise ZeroDivisionError
        common, inv, _ = poly.xgcd(self.f)
        assert common == 1
        return self * inv

    def __rtruediv__(self, other):
        return Element(other, self.f) / self


def shift(w, k):
    """Cayley of a point translated by [k](0,4)."""
    if k % 3 == 0:
        return w
    if k % 3 == 1:
        return 1 / (1 - w)
    return 1 - 1 / w


def double(w):
    return (2 * w - 1)**3 / (w * (2 - w)**3)


@lru_cache(maxsize=None)
def last_row_factors(k2, k6, k7):
    du = double(u)
    v = 1 / (u * shift(du, k2))
    constraint = (v * shift(double(v), k6) * shift(1 / du, k7) - 1).numer
    assert constraint
    _, polynomial = constraint.clear_denoms()
    coefficients = [int(polynomial.get((i,), 0)) for i in range(polynomial.degree() + 1)]
    return [fmpq_poly(p) for p, _ in fmpz_poly(coefficients).factor()[1]]


def ordinate(w):
    return (w + 1) / (w - 1)


def chord_necessary(u, v, c):
    """The norm of the line determinant for U, -V, -(U-V)."""
    yu, yv, yc = map(ordinate, (u, v, c))
    a = (yu**2 - 1) * (yv - yc)**3
    b = (yv**2 - 1) * (yu + yc)**3
    d = -(yc**2 - 1) * (yu + yv)**3
    return (a + b + d)**3 - 27 * a * b * d


def chart(f, offset):
    k0, k1, k2, k3, k4, k6, k7 = offset
    u0 = Element([0, 1], f)
    try:
        du = double(u0)
        v = 1 / (u0 * shift(du, k2))
        dv = double(v)
        c = shift(1 / (u0 * shift(1 / dv, k4)), -k3)
        dc = double(c)
        readings = (shift(dc, k0), shift(dc, k1), shift(du, k2), shift(c, k3),
                    shift(1 / dv, k4), u0, shift(dv, k6), shift(1 / du, k7), v)
    except ZeroDivisionError:
        # A pole of an intermediate Cayley value is also excluded.
        # With flex offsets, a boundary value stays in {0,1,infty}.
        return "boundary"
    if any(w.value in (0, 1) for w in readings):
        return "boundary"
    if any((readings[i] * readings[j] * readings[k]).value != 1
           for i, j, k in PACKETS):
        return "packets"
    if chord_necessary(u0, v, c).value:
        return "line"
    return "residual"


def main():
    counts = Counter()
    residual = 0
    for offset in product(range(3), repeat=len(RELATION_SLOTS)):
        _, _, k2, _, _, k6, k7 = offset
        kinds = Counter()
        for f in last_row_factors(k2, k6, k7):
            kind = chart(f, offset)
            kinds[kind] += 1
            if kind == "residual":
                print(offset, f, flush=True)
        counts.update(kinds)
        residual += bool(kinds["residual"])
    print("Cayley flex offsets:", sorted(counts.items()))
    print("Offsets with an unresolved residue factor:", residual)


if __name__ == "__main__":
    main()
