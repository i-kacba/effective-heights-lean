"""Exact plane equations for split integer-slope fibres with flex offsets.

This describes the rank-two chart by its quotient under simultaneous cubic
rotation. Lift a quotient solution by x(U)^3 = y(U)^2 - 1 on y^2 = x^3+1.
"""

from ast import literal_eval
from collections import Counter
from functools import lru_cache, reduce
from itertools import combinations, product
from math import gcd
import argparse
import sys

from flint import fmpq_mpoly_ctx
from sympy import Poly, QQ, Symbol
from sympy.polys.rings import ring


R = fmpq_mpoly_ctx.get(("z", "t"))
z, t = R.gens()
PACKETS = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
           (0, 3, 6), (1, 4, 7), (2, 5, 8))
REAL_SURVIVOR = ((-4, -2), (-2, -3), (-2, 1), (0, -4), (-2, -3),
                 (2, 1), (4, 0), (-4, 2), (0, 4))
DISTINCT_LABEL_WITNESS = ((0, 1), (0, 2), (1, 0), (1, 3), (2, 2),
                          (1, 1), (2, 4), (2, 3), (1, 2))
PART3_WEIGHTS = ((2, -2), (2, -2), (2, 0), (1, -1), (0, -2),
                 (1, 0), (0, 2), (-2, 0), (0, 1))


class Rational:
    """A reduced quotient of bivariate FLINT polynomials."""

    def __init__(self, numerator, denominator=1):
        p, q = R.constant(numerator) if isinstance(numerator, int) else numerator, (
            R.constant(denominator) if isinstance(denominator, int) else denominator)
        if not q:
            raise ZeroDivisionError
        if not p:
            self.p, self.q = R.constant(0), R.constant(1)
            return
        common = p.gcd(q)
        self.p, self.q = p / common, q / common

    def __neg__(self):
        return Rational(-self.p, self.q)

    def __add__(self, other):
        if not isinstance(other, Rational):
            other = Rational(other)
        return Rational(self.p * other.q + other.p * self.q, self.q * other.q)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, Rational):
            return Rational(self.p * other.p, self.q * other.q)
        return Rational(self.p * other, self.q)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, Rational):
            return Rational(self.p * other.q, self.q * other.p)
        return Rational(self.p, self.q * other)

    def __rtruediv__(self, other):
        return Rational(other * self.q, self.p)

    def __pow__(self, k):
        return Rational(self.p**k, self.q**k)


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def egcd(a, b):
    if not b:
        return abs(a), (1 if a >= 0 else -1), 0
    d, s, t = egcd(b, a % b)
    return d, t, s - (a // b) * t


def basis_weights(board):
    d = gcd(*(det(a, b) for a, b in combinations(board, 2)))
    pivots = [(u, v) for u, v in combinations(board, 2) if abs(det(u, v)) == d]
    if pivots:
        u, v = min(pivots, key=lambda pair: sum(
            abs(det(a, pair[1])) + abs(det(pair[0], a)) for a in board))
        determinant = det(u, v)
        return tuple((det(a, v) // determinant, det(u, a) // determinant) for a in board)
    k, v = 0, 0
    for a, b in board:
        k, s, t = egcd(k, b)
        v = s*v + t*a
    return tuple(((a-v*(b//k))//(d//k), b//k) for a,b in board)


def ordinate_shift(y, k):
    if k % 3 == 0:
        return y
    if k % 3 == 1:
        return (y - 3) / (y + 1)
    return -(y + 3) / (y - 1)


def coordinates(board):
    """Return x_i/x(U), y_i, and the cubic x(U)^3."""
    d = t*t - z**3
    a = Rational(t*t-2*t+z**3, d)
    b = 1+t*(a-1)
    cube = a*a-1

    def add(P, Q):
        x1, y1 = P
        x2, y2 = Q
        m = (y2-y1)/(x2-x1)
        x3 = m*m/cube-x1-x2
        return x3, m*(x1-x3)-y1

    def twice(P):
        x, y = P
        m = 3*x*x*cube/(2*y)
        x2 = m*m/cube-2*x
        return x2, m*(x-x2)-y

    @lru_cache(maxsize=None)
    def mark(i, j):
        if i < 0 or i == 0 and j < 0:
            x, y = mark(-i, -j)
            return x, -y
        if (i, j) == (1, 0):
            return Rational(1), a
        if (i, j) == (0, 1):
            return Rational(z), b
        if i % 2 == 0 and j % 2 == 0:
            return twice(mark(i//2, j//2))
        if i and j:
            return add(mark(i, 0), mark(0, j))
        if i:
            return add(mark(1, 0), mark(i-1, 0))
        return add(mark(0, 1), mark(0, j-1))

    return [mark(i, j) for i, j in board], cube, [d, z, cube.p]


def plane(board, offsets=None):
    """Return exact packet equations and open factors for flex offsets."""
    marks, _, open_factors = coordinates(board)
    ys = [ordinate_shift(y, k) for (_, y), k in zip(marks, offsets or [0]*9)]
    for y in ys:
        open_factors.extend((y.q, y.p-y.q, y.p+y.q))
    equations = [(ys[i]*ys[j]+ys[i]*ys[k]+ys[j]*ys[k]+1).p for i,j,k in PACKETS]
    return equations, open_factors


@lru_cache(maxsize=None)
def two_torsion_base(board):
    marks, cube, open_factors = coordinates(board)
    for x, y in marks:
        open_factors.extend((x.q, y.q, y.p-y.q, y.p+y.q))
    return marks, cube, open_factors


@lru_cache(maxsize=None)
def two_torsion_packet(board, packet, offsets):
    """A necessary polynomial for one packet translated by 2-torsion."""
    marks, cube, open_factors = two_torsion_base(board)
    zero = R.constant(0)

    def multiply(left, right):
        coeffs = [zero for _ in range(len(left)+len(right)-1)]
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                coeffs[i+j] = coeffs[i+j] + a*b
        return coeffs

    nums, dens = [], []
    for i, shift in zip(packet, offsets):
        x, y = marks[i]
        if shift:
            nums.append((-3*y.p*x.q**2, zero, zero))
            dens.append(tuple(y.q*v for v in (x.q**2, 2*x.q*x.p, x.p**2)))
        else:
            nums.append((y.p, zero, zero))
            dens.append((y.q, zero, zero))

    def triple(a, b, c):
        return multiply(multiply(a, b), c)

    terms = (triple(nums[0], nums[1], dens[2]), triple(nums[0], dens[1], nums[2]),
             triple(dens[0], nums[1], nums[2]), triple(dens[0], dens[1], dens[2]))
    c = [sum(column) for column in zip(*terms)]
    # Reduce x^3 = cube.p/cube.q after clearing its denominator.
    a = c[0]*cube.q**2 + c[3]*cube.p*cube.q + c[6]*cube.p**2
    b = c[1]*cube.q + c[4]*cube.p
    d = c[2]*cube.q + c[5]*cube.p
    b *= cube.q
    d *= cube.q
    norm = cube.q**2*a**3 + cube.p*cube.q*b**3 + cube.p**2*d**3 - 3*cube.p*cube.q*a*b*d
    return remove_factors(norm, open_factors)


def two_torsion_equations(board, offsets):
    """Necessary equations for shifts in <(-1,0)> on y^2=x^3+1."""
    _, _, open_factors = two_torsion_base(board)
    return [two_torsion_packet(board, p, tuple(offsets[i] for i in p))
            for p in PACKETS], open_factors


def two_torsion_dimension(board, offsets):
    """Find a dimension certificate using only as many norms as necessary."""
    g = R.constant(0)
    for i in (5, 2, 0, 1, 3, 4):
        packet = PACKETS[i]
        f = two_torsion_packet(board, packet, tuple(offsets[j] for j in packet))
        if f.is_constant() and f:
            return "empty"
        g = g.gcd(f)
        if g.is_constant() and g:
            return "finite-or-empty"
    return "curve-possible" if g else "surface-possible"


def remove_factors(poly, factors):
    if not poly:
        return poly
    for f in factors:
        while not poly.is_constant():
            common = poly.gcd(f)
            if common.is_constant():
                break
            poly /= common
    return poly


def dimension(equations, factors):
    polynomials = [remove_factors(f, factors) for f in equations if f]
    if not polynomials:
        return "surface", None
    if any(f.is_constant() for f in polynomials):
        return "empty", None
    g = reduce(lambda a, b: a.gcd(b), polynomials)
    if g.is_constant():
        return "finite-or-empty", (polynomials, factors)
    return "curve", (g, polynomials, factors)


def coprime_pair(equations):
    ordered = sorted(equations, key=lambda p: p.total_degree())
    for a, b in combinations(ordered, 2):
        if a.gcd(b).is_constant():
            return a, b
    a, *others = ordered
    k = 1
    while True:
        b = sum((k**i * p for i, p in enumerate(others)), R.constant(0))
        if a.gcd(b).is_constant():
            return a, b
        k += 1


def univariate_over(poly, field, T, alpha):
    return sum((T**int(j) * (field.convert(QQ(c.numerator, c.denominator)) * alpha**int(i))
                for (i, j), c in poly.to_dict().items()), T.ring.zero)


def triangular_points(equations, open_factors):
    """List (polynomial of z, polynomial of t over that z-field) pairs."""
    if any(p.is_constant() for p in equations):
        return []
    a, b = coprime_pair(equations)
    resultant = a.resultant(b, 1)
    assert resultant
    resultant /= resultant.gcd(resultant.derivative(0))
    resultant = remove_factors(resultant, [p for p in open_factors if p.degrees()[1] == 0])
    for f, g in combinations(sorted(equations, key=lambda p: p.total_degree()), 2):
        if resultant.total_degree() <= 16:
            break
        if (f, g) == (a, b):
            continue
        test = f.resultant(g, 1)
        if test:
            resultant = resultant.gcd(test)
    points = []
    for f, _ in resultant.factor()[1]:
        minimal = Poly.from_dict({(int(i),): QQ(c.numerator, c.denominator)
                                  for (i, j), c in f.to_dict().items()}, Symbol("z"), domain=QQ)
        K = QQ.algebraic_field((minimal, Symbol("alpha")))
        S, T = ring("t", K)
        alpha = K.unit
        constraints = [univariate_over(p, K, T, alpha) for p in equations]
        g = reduce(lambda u, v: u.gcd(v), constraints)
        assert g
        for p in open_factors:
            bad = univariate_over(p, K, T, alpha)
            if not bad:
                g = S.one
                break
            while g.degree() > 0:
                common = g.gcd(bad)
                if common.degree() == 0:
                    break
                g = g.exquo(common)
        if g.degree() > 0:
            points.append((str(f), str(g.sqf_part().monic())))
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", action="store_true")
    parser.add_argument("--points", action="store_true")
    parser.add_argument("--swap-projection", action="store_true")
    parser.add_argument("--distinct-label-witness", action="store_true")
    parser.add_argument("--part3-two-torsion", action="store_true")
    parser.add_argument("--start", default=0, type=int)
    parser.add_argument("--stop", type=int)
    args = parser.parse_args()
    if args.part3_two_torsion:
        counts = Counter()
        for labels in product(range(2), repeat=7):
            offsets = (*labels[:5], 0, *labels[5:], 0)
            if args.points:
                status, details = dimension(*two_torsion_equations(PART3_WEIGHTS, offsets))
                if status == "finite-or-empty":
                    points = triangular_points(*details)
                    status = "finite-candidates" if points else "empty"
                    if points:
                        print(offsets, points, flush=True)
            else:
                status = two_torsion_dimension(PART3_WEIGHTS, offsets)
            if status in ("curve", "surface", "curve-possible", "surface-possible"):
                print(offsets, status, flush=True)
            counts[status] += 1
        print("Two-torsion offsets:", sorted(counts.items()))
        return
    default_board = DISTINCT_LABEL_WITNESS if args.distinct_label_witness else REAL_SURVIVOR
    boards = (literal_eval(line) for line in sys.stdin if line.startswith("(")) if args.batch else (default_board,)
    counts = Counter()
    for index, board in enumerate(boards):
        if index < args.start:
            continue
        if args.stop is not None and index >= args.stop:
            break
        weights = basis_weights(board)
        status, data = dimension(*plane(weights))
        if status == "curve":
            print(index, board, weights, status, data[0].factor(), flush=True)
        elif status == "finite-or-empty" and args.points:
            if args.swap_projection:
                data = tuple([p.compose(t, z) for p in polynomials] for polynomials in data)
            points = triangular_points(*data)
            status = "finite" if points else "empty"
            projection = "t,z" if args.swap_projection else "z,t"
            print(index, board, weights, projection, status, points, flush=True)
        else:
            print(index, board, status, flush=True)
        counts[status] += 1
    print(sorted(counts.items()))


if __name__ == "__main__":
    main()
