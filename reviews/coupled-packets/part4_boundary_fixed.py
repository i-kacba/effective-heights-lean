"""REFEREE COPY of classical/coupled-packets/part4_boundary.py (commit cd927c5).
Only change: under the single-chord twist B = -3r^2 the small order-two mode is no
longer rejected (PART4 section 1 itself keeps the nonsquare good model, whose
order-two images form this mode). Run with PYTHONPATH set to the report folder.
"""
"""Determinant-free transverse, second-residue, and torsion-lift certificates."""
from ast import literal_eval
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd
import sys

from real_log_screen import get_basis
from torsion_residues import E1_TORSION, PACKETS, group, packet_derivative


def dot(u, v):
    return u[0]*v[0]+u[1]*v[1]


def wedge(u, v):
    return u[0]*v[1]-u[1]*v[0]


def slopes(p):
    return [(1, 0), *((a, 1) for a in range(p))]


def transverse_packets(board, p=None):
    """For each qualifying packet, return the formal direction W and a mark P."""
    tests = []
    for line in PACKETS:
        for i in line:
            j, k = (n for n in line if n != i)
            r = board[i]
            d = gcd(*r)
            w = (r[0]//d, r[1]//d)
            s = (board[j][0]+board[k][0], board[j][1]+board[k][1])
            c = w[0] != 0
            b = s[0 if c else 1]//w[0 if c else 1]
            if not wedge(w, s) and b and (p is None or b % p) and wedge(w, board[j]):
                tests.append((w, j))
    return tests


def chord_twist(board):
    """Whether the incidence characters force a distinct chord at a repeated mark."""
    for P in set(board):
        copies = [i for i, v in enumerate(board) if v == P]
        if len(copies) != 2:
            continue
        line = next((l for l in PACKETS if all(i in l for i in copies)), None)
        if line is None:
            continue
        i = next(i for i in line if i not in copies)
        cross = next(l for l in PACKETS if l != line and i in l)
        u, v = (board[j] for j in cross if j != i)
        return (u[0]+v[0]+P[0], u[1]+v[1]+P[1]) == (0, 0)
    return False


def trace(marks, b):
    (y, a), (z, c), (w, d) = marks
    return y*z*d+y*w*c+z*w*a+b*a*c*d


def ordinate(point):
    return (1, 0) if point is None else (point[1], 1)


def add_square(A, B, p):
    """Good integral group law modulo p². A one-tuple is the parameter at O."""
    m = p*p
    if len(A) == 1 and len(B) == 1:
        return ((A[0]+B[0]) % m,)
    if len(B) == 1:
        A, B = B, A
    if len(A) == 1:
        x, y = B
        t, = A
        return (x+2*y*t) % m, (y+3*x*x*t) % m
    x, y = A
    z, t = B
    if (z-x) % p:
        numerator, denominator = t-y, z-x
    elif (t+y) % p:
        numerator, denominator = x*x+x*z+z*z, t+y
    elif (t-y) % p:
        return (((z-x)*pow(t-y, -1, m)) % m,)
    else:
        return (((t+y)*pow(x*x+x*z+z*z, -1, m)) % m,)
    s = numerator*pow(denominator, -1, m) % m
    u = (s*s-x-z) % m
    return u, (s*(x-u)-y) % m


def multiple_square(n, point, p):
    out = (0,)
    while n:
        if n & 1:
            out = add_square(out, point, p)
        point = add_square(point, point, p)
        n //= 2
    return out


@lru_cache(maxsize=None)
def good_model(p, b):
    points, add, mul = group(p, b)
    order = len(points)
    generator = next(P for P in points if all(mul(j, P) is not None
                                             for j in range(1, order)))
    g = next((x, y) for x, y in product(range(generator[0], p*p, p),
                                       range(generator[1], p*p, p))
             if (y*y-x**3-b) % (p*p) == 0)
    # [-p]g has the original reduction and is killed by p+1 modulo p².
    g = multiple_square(p, g, p)
    g = (g[0], -g[1] % (p*p))
    lift = [multiple_square(i, g, p) for i in range(order)]
    reduced = [mul(i, generator) for i in range(order)]
    assert multiple_square(order, g, p) == (0,)
    assert [None if len(P) == 1 else tuple(t % p for t in P) for P in lift] == reduced
    ords = [(1, 0) if len(P) == 1 else (P[1], 1) for P in lift]
    torsion = {None: None}
    if b == 1:
        torsion.update({(x % p, y % p): (x, y) for x, y in E1_TORSION[1:]})

    @lru_cache(maxsize=None)
    def packet(i, j, k):
        ind = (i, j, k)
        coords = [ords[a] for a in ind]
        residual = trace(coords, b)
        if residual % p:
            return None
        derivative = []
        for slot, a in enumerate(ind):
            (y, z), (s, t) = [coords[h] for h in range(3) if h != slot]
            P = reduced[a]
            derivative.append(0 if P is None else 3*P[0]**2*(y*t+z*s) % p)
        return residual//p % p, derivative

    return reduced, torsion, packet


def affine_rank(equations, p):
    """Return rank, or None for inconsistency, over F_p."""
    pivots = {}
    for a, b, c in equations:
        row = [a % p, b % p, c % p]
        for j in range(2):
            if not row[j]:
                continue
            if j in pivots:
                row = [(u-row[j]*v) % p for u, v in zip(row, pivots[j])]
            else:
                pivots[j] = [v*pow(row[j], -1, p) % p for v in row]
                break
        else:
            if row[-1]:
                return None
    return len(pivots)


def cubic_trace(board, marks, line, slope):
    """Degree-three coefficient of the trace at an exact order-six footprint."""
    data = []
    zeros = []
    for i in line:
        P = marks[i]
        t = dot(board[i], slope)
        if P is None:
            zeros.append(t**3)
        else:
            x, y = P
            data.append((y, 3*x*x*t, 6*x*y*t*t, (4*y*y+6*x**3)*t**3))
    if not data:
        return -sum(zeros)
    if len(data) == 2:
        a, b = data
        return a[3] + b[3] - (1+a[0]*b[0])*zeros[0]
    assert len(data) == 3
    return sum(sum(x*y for x,y in zip(data[i], reversed(data[(i+1)%3])))
               for i in range(3))


def cubic_lift(board, marks, p):
    J = [packet_derivative(board, marks, l) for l in PACKETS]
    pivot = next((v for v in J if v[0] % p or v[1] % p), None)
    if pivot is None:
        if any(v != (0, 0) for v in J):
            return False
        return all(any(cubic_trace(board, marks, l, s) % p for l in PACKETS)
                   for s in slopes(p))
    if any(wedge(pivot, v) for v in J):
        return False
    i = J.index(pivot)
    k = 0 if pivot[0] % p else 1
    s = (-pivot[1] % p, pivot[0] % p)
    values = [cubic_trace(board, marks, l, s) for l in PACKETS]
    return any((value*pivot[k]-values[i]*v[k]) % p for value, v in zip(values, J))


def flex_depth_conflict(board, readings, p):
    """A minority flex cannot have the depth of a majority in the same packet."""
    for line in PACKETS:
        if any(not readings[i] for i in line):
            continue
        majority = [i for i in line if sum(readings[i] == readings[j] for j in line) == 2]
        if len(majority) != 2:
            continue
        lone = next(i for i in line if i not in majority)
        divisor = gcd(*board[lone])
        for i in majority:
            a, b = divisor, gcd(*board[i])
            while a % p == 0 and b % p == 0:
                a, b = a//p, b//p
            if a % p and b % p and not wedge(board[lone], board[i]):
                return line, lone, i
    return None


def inspect(board, p, refine=True, second=True, chord=True, cubic=True, flex=False):
    """Return counts of surviving footprints and discharged witnesses."""
    tests = transverse_packets(board, p) if refine else []
    special_twist = chord and chord_twist(board)
    leads = [(s, [dot(v, s) % p for v in board]) for s in slopes(p)]
    survivors, rejected = Counter(), Counter()
    for s, lead in leads:
        if all(sum(lead[i]**3 for i in line) % p == 0 for line in PACKETS):
            if any(dot(w, s) % p == 0 and lead[j] for w, j in tests):
                rejected["formal-transverse"] += 1
            else:
                survivors["formal"] += 1
    for m in (2, 3):
        for u in product(range(m), repeat=2):
            if u == (0, 0):
                continue
            readings = [dot(v, u) % m for v in board]
            nonzero = [[i for i in l if readings[i]] for l in PACKETS]
            if any(len(r) == 1 or sum({readings[i] for i in r}) !=
                   (0 if not r else (1 if m == 2 else 3)) or
                   (m == 2 and len(r) == 3) for r in nonzero):
                continue
            for s, lead in leads:
                ok = True
                for l, r in zip(PACKETS, nonzero):
                    if not r:
                        ok = sum(lead[i]**3 for i in l) % p == 0
                    elif len(r) == 2:
                        ok = (lead[r[0]]+lead[r[1]]) % p == 0
                    else:
                        lone = next(i for i in r if sum(readings[i] == readings[j]
                                                       for j in r) == 1)
                        ok = not lead[lone]
                    if not ok:
                        break
                if ok:
                    # REFEREE FIX: B = -3r^2 excludes the flex subgroup (square unit part
                    # needed) but not order-two images, which the nonsquare good model has.
                    if special_twist and m == 3:
                        rejected["chord-twist"] += 1
                    elif flex and m == 3 and flex_depth_conflict(board, readings, p):
                        rejected["flex-depth"] += 1
                    elif any(dot(w, u) % m == 0 and (readings[j] or
                           (dot(w, s) % p == 0 and lead[j])) for w, j in tests):
                        rejected[f"small-{m}-transverse"] += 1
                    else:
                        survivors[f"small-{m}"] += 1
    nonsquare = next(b for b in range(2, p) if pow(b, (p-1)//2, p) == p-1)
    n = p+1
    for b in (1, nonsquare):
        reduced, torsion, packet = good_model(p, b)
        for u in product(range(n), repeat=2):
            order = n//gcd(n, *u)
            if order <= 2 or (order == 3 and b == 1):
                continue
            indices = [dot(v, u) % n for v in board]
            instance = [packet(*(indices[i] for i in l)) for l in PACKETS]
            if any(t is None for t in instance):
                continue
            if special_twist and b == 1:
                rejected["chord-twist"] += 1
                continue
            if order == 3:
                jet = any(all((sum(lead[i] for i in l if indices[i])
                               if any(indices[i] for i in l)
                               else sum(lead[i]**3 for i in l)) % p == 0
                              for l in PACKETS) for _, lead in leads)
                if refine and not jet:
                    rejected["nonflex-three"] += 1
                    continue
            if any(dot(w, u) % n == 0 and indices[j] for w, j in tests):
                rejected["good-transverse"] += 1
                continue
            if second:
                equations = [(sum(t*board[i][0] for t, i in zip(derivative, l)),
                              sum(t*board[i][1] for t, i in zip(derivative, l)), r)
                             for l, (r, derivative) in zip(PACKETS, instance)]
                rank = affine_rank(equations, p)
                if rank is None:
                    rejected["second-residue"] += 1
                    continue
                if b == 1 and all(reduced[j] in torsion for j in u):
                    # The rational six-element subgroup reduces injectively.
                    marks = [torsion[reduced[j]] for j in indices]
                    if all(trace([ordinate(marks[i]) for i in l], 1) == 0 for l in PACKETS):
                        if rank == 2:
                            rejected["torsion-Hensel"] += 1
                            continue
                        if cubic and cubic_lift(board, marks, p):
                            rejected["cubic-torsion"] += 1
                            continue
            survivors[f"good-{b}"] += 1
    return survivors, rejected


def raw_rows(stream):
    for line in stream:
        if line.startswith("("):
            yield literal_eval(line.split(") ", 1)[0] + ")" if ") " in line else line)


if __name__ == "__main__":
    flex = "--flex" in sys.argv
    cubic = "--no-cubic" not in sys.argv
    primes = tuple(int(a) for a in sys.argv[1:] if not a.startswith("--"))
    for raw in raw_rows(sys.stdin):
        board = get_basis(raw)
        passed = True
        coverage = {}
        for p in primes:
            modes, killed = inspect(board, p, cubic=cubic, flex=flex)
            coverage[p] = (dict(modes), dict(killed))
            if not modes:
                passed = False
                break
        print(raw, "open" if passed else f"excluded:{p}", coverage)
