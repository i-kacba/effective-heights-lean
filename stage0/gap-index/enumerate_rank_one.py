"""Exact bounded-height search for a board with four positive cyclic gap packets."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, lcm
from os import environ
from subprocess import run

from verify_rank_one import add, gap_coordinates


PRIMES = (1009, 2017, 4001, 10007, 20011, 40009)
STRIP_HEIGHT = {(1, 2, 3): (12, 522), (1, 2, 4): (16, 96843),
                (1, 3, 4): (24, 75059638), (2, 3, 4): (24, 115456965)}


def integer_root(value, degree):
    low = 0
    high = 1 << ((value.bit_length() + degree - 1) // degree)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**degree <= value:
            low = middle
        else:
            high = middle
    return low


def index_cap(height):
    n = 0
    while 4 ** ((n + 1)**2) <= 3 ** ((n + 1)**2 + 1) * height**3:
        n += 1
    return n


def cutoffs(height, cap, doubles, minimum):
    # q(G) >= 4^(-j) (log H([2^j]G) - log(6)/3).
    term = (3 * height**3) ** (4**doubles)
    return {n: integer_root(6 ** (n*n) * term, 3*n*n) for n in range(minimum, cap+1)}


def double_ratio(a, b):
    first = b * (b**3 - 2*a**3)
    second = a * (a**3 - 2*b**3)
    common = gcd(first, second)
    return first // common, second // common


def generator(a, b):
    s = a*a + a*b + b*b
    return Fraction(12*s), Fraction(36*s*(a+b))


def primitive_point(a, b, w):
    if w == 0:
        return None
    divisor = gcd(a, b, w)
    if w < 0:
        divisor = -divisor
    return a//divisor, b//divisor, w//divisor


def double_fermat(point):
    a, b, w = point
    x, y = a**3, b**3
    return primitive_point(b*(2*x-y), a*(2*y-x), w*(x+y))


def add_fermat(first, second):
    a, b, w = first
    c, d, z = second
    u, v = c*w-a*z, d*w-b*z
    leading = v**3-u**3
    third = -leading-3*z*(b*v*v-a*u*u)
    return primitive_point(-b*z*leading-v*third, -a*z*leading-u*third, w*z*leading)


def positive_reads(a, b, max_index, min_index):
    step = (a, b, 1)
    point = step
    double = double_fermat(step)
    result = []
    for n in range(1, max_index+1):
        if n == 2:
            point = double
        elif n == 4:
            point = double_fermat(double)
        elif n > 2:
            point = add_fermat(point, step)
        if point is None:
            return
        x, y, w = point
        if x*y <= 0:
            continue
        read = (x, y, w) if x > 0 else (-y, -x, w)
        if n >= min_index:
            for (i, earlier), (j, middle) in combinations(result, 2):
                if gcd(gcd(i, j), n) == 1:
                    yield (i, j, n), (earlier, middle, read)
        result.append((n, read))


def primitive_rows(reads, height):
    scale = lcm(*(w for _, _, w in reads))
    cells = sorted((a*(scale//w), b*(scale//w)) for a, b, w in reads)
    content = gcd(*(coordinate for pair in cells for coordinate in pair))
    if max(cells[-1]) > height*content:
        return None
    if len({x for pair in cells for x in pair}) != 6:
        return None
    return tuple(tuple(x//content for x in row) for row in zip(*cells))


def add_mod(left, right, prime):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u:
        if (y+v) % prime == 0:
            return None
        slope = (3*x*x) * pow(2*y, -1, prime) % prime
    else:
        slope = (v-y) * pow(u-x, -1, prime) % prime
    new_x = (slope*slope-x-u) % prime
    return new_x, (slope*(x-new_x)-y) % prime


def negate(point, prime=None):
    if point is None:
        return None
    x, y = point
    return (x, -y) if prime is None else (x, -y % prime)


def multiply(point, n, addition):
    if n < 0:
        return negate(multiply(point, -n, addition))
    result = None
    while n:
        if n & 1:
            result = addition(result, point)
        n //= 2
        if n:
            point = addition(point, point)
    return result


def modular_pairs(first, second, prime, cap):
    first_multiple = second_multiple = None
    first_coordinates = {}
    second_coordinates = [None]
    for n in range(1, cap+1):
        first_multiple = add_mod(first_multiple, first, prime)
        second_multiple = add_mod(second_multiple, second, prime)
        first_coordinates.setdefault(first_multiple, []).append(n)
        second_coordinates.append(second_multiple)
    for j in range(1, cap+1):
        point = second_coordinates[j]
        for sign, target in ((1, point), (-1, negate(point, prime))):
            for i in first_coordinates.get(target, ()):
                if i != j and gcd(i, j) == 1:
                    yield i, sign*j


def height_pairs(ratios, cap):
    intervals = []
    for a, b in ratios:
        divisor = gcd(a, b)
        a, b = double_ratio(a//divisor, b//divisor)
        a, b = double_ratio(a, b)
        bits = max(abs(a), abs(b)).bit_length()
        # Scale both q heights by 3*4^2/log(2), then use log_2(6)<3, log_2(3)<2.
        intervals.append((max(0, 3*bits-6), 3*bits+2))
    (lower, upper), (other_lower, other_upper) = intervals
    for i in range(1, cap+1):
        first = isqrt((i*i*lower-1)//other_upper)+1 if lower else 1
        last = min(cap, isqrt(i*i*upper//other_lower)) if other_lower else cap
        for j in range(first, last+1):
            if i != j and gcd(i, j) == 1:
                yield i, j
                yield i, -j


def relation(first, second, gap, cap, ratios=None):
    # Enumerate primitive equations [i]first=[j]second at the first good prime.
    assert all(c.denominator == 1 for c in (*first, *second))
    options = list(height_pairs(ratios, cap)) if ratios is not None else None
    if options == []:
        return None
    for prime in PRIMES:
        if gap % prime == 0:
            continue
        u = tuple(int(c) % prime for c in first)
        v = tuple(int(c) % prime for c in second)
        if options is None:
            options = list(modular_pairs(u, v, prime, cap))
        else:
            addition = lambda P, Q: add_mod(P, Q, prime)
            options = [(i, j) for i, j in options
                       if multiply(u, i, addition) ==
                       (multiply(v, j, addition) if j > 0 else
                        negate(multiply(v, -j, addition), prime))]
        if not options:
            return None
    if options is None:
        options = [(i, s*j) for i in range(1, cap+1) for j in range(1, cap+1)
                   for s in (-1, 1) if i != j and gcd(i, j) == 1]
    for i, j in options:
        if multiply(first, i, add) == multiply(second, j, add):
            return i, j
    return None


def row_pairs(rows):
    for j, k in combinations(range(3), 2):
        a, b = rows[0][j], rows[0][k]
        c, d = rows[1][j], rows[1][k]
        gap = b**3-a**3
        assert d**3-c**3 == gap
        yield j, k, gap, generator(a, b), generator(c, d), ((a, b), (c, d))


def rational_x_preimages(gap, point, n):
    # Only reached after proving an exact perpendicular dependence.
    if n == 1:
        return [point[0]]
    constant = -432*gap*gap
    x = point[0]
    query = '\n'.join((
        f'e=ellinit([0,{constant}]); [A,B]=ellxn(e,{n});',
        f'for(i=1,#(r=nfroots(,({x.denominator})*A-({x.numerator})*B)),print(r[i]));',
        'quit()',
    ))
    proc = run([environ.get('GP', 'gp'), '-fq', '-s', '128M'], input=query, text=True,
               capture_output=True, check=True)
    if proc.stderr.strip():
        raise RuntimeError(proc.stderr)
    return [Fraction(line.strip()) for line in proc.stdout.splitlines() if line.strip()]


def rational_square(value):
    if value < 0:
        return None
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator*numerator == value.numerator and denominator*denominator == value.denominator:
        return Fraction(numerator, denominator)
    return None


def rational_cube(value):
    if value <= 0:
        return None
    numerator = integer_root(value.numerator, 3)
    denominator = integer_root(value.denominator, 3)
    if numerator**3 == value.numerator and denominator**3 == value.denominator:
        return Fraction(numerator, denominator)
    return None


def complete(rows, j, k, gap, first, coefficients, cap, height):
    i, other = coefficients
    # first=[other]S, second=[i]S for S generating their subgroup.
    # The missing point = [v]T and first = [u]T, with |u|,|v|<=cap and u>0 by sign.
    for divisor in range(1, cap//max(i, abs(other))+1):
        u = abs(other)*divisor
        for v in range(-cap, cap+1):
            if v == 0 or gcd(gcd(i*divisor, u), v) != 1:
                continue
            target = multiply(first, v, add)
            if target is None:
                continue
            for x in rational_x_preimages(gap, target, u):
                y = rational_square(x**3-432*gap*gap)
                if not y or y <= 36*gap:
                    continue
                point = (x, y)
                if multiply(point, u, add) != target:
                    continue
                a, b = gap_coordinates(point, gap)
                p = 3-j-k
                c = rational_cube(a**3 + rows[0][p]**3-rows[0][j]**3)
                if c is None:
                    continue
                last = [None]*3
                last[j], last[k], last[p] = a, b, c
                all_rows = (*rows, tuple(last))
                common = lcm(*(Fraction(t).denominator for row in all_rows for t in row))
                grid = tuple(tuple(int(t*common) for t in row) for row in all_rows)
                content = gcd(*(t for row in grid for t in row))
                grid = tuple(sorted(tuple(t//content for t in row) for row in grid))
                values = {t for row in grid for t in row}
                if len(values) != 9 or max(values) > height:
                    continue
                assert all(grid[r][s]**3 == grid[0][s]**3+grid[r][0]**3-grid[0][0]**3
                           for r in range(3) for s in range(3))
                yield grid


def check_board(grid, cap):
    rank_one = 0
    for board in (grid, tuple(zip(*grid))):
        for row_a, row_b in combinations(board, 2):
            d = row_b[0]**3-row_a[0]**3
            points = [generator(a, b) for a, b in zip(row_a, row_b)]
            if all(relation(points[0], P, d, cap) is not None for P in points[1:]):
                rank_one += 1
    return rank_one


def self_test():
    for b in range(2, 14):
        for a in range(1-b, b):
            if a == 0 or gcd(a, b) != 1:
                continue
            d, initial = b**3-a**3, (a, b, 1)
            projective = initial
            point = generator(a, b)
            for n in range(1, 9):
                assert (Fraction(projective[0], projective[2]), Fraction(projective[1], projective[2])) == (
                    gap_coordinates(point, d))
                projective = double_fermat(initial) if n == 1 else add_fermat(projective, initial)
                point = add(point, generator(a, b))
    # A true dependence survives the modular filters with discriminant scaling.
    first, second = generator(38, 76), generator(17, 73)
    assert relation(first, second, 7*38**3, 5) == (3, -1)
    assert relation(first, second, 7*38**3, 5, ((38, 76), (17, 73))) == (3, -1)
    print('independent Weierstrass addition and exact relation controls passed')


def search(height, part, parts, minimum, emit_strips, degree_sieve):
    assert all(p > 3 and all(p%d != 0 for d in range(2, isqrt(p)+1)) for p in PRIMES)
    cap = index_cap(height)
    if cap < minimum:
        print('index cap', cap, 'below requested minimum', minimum)
        return
    bounds = [cutoffs(height, cap, j, minimum) for j in range(3)]
    strip_bounds = {}
    ratio_bound = bounds[0][minimum]
    if degree_sieve:
        # With four cyclic packets there is one other than the two words
        # whose largest and second-largest reads are G and [2]G.
        allowed = [(1, 3, 4), (2, 3, 4)] if minimum == 4 else STRIP_HEIGHT
        strip_bounds = {word: integer_root(height*STRIP_HEIGHT[word][1], STRIP_HEIGHT[word][0])
                        for word in allowed}
        ratio_bound = min(ratio_bound, max(bounds[0].get(5, 0), *strip_bounds.values()))
    stats = Counter()
    digest = sha256()
    boards = set()
    for b in range(part+1, ratio_bound+1, parts):
        for a in range(1-b, b):
            if a == 0 or gcd(a, b) != 1:
                continue
            stats['generator ratios'] += 1
            h0 = b
            a1, b1 = double_ratio(a, b)
            h1 = max(abs(a1), abs(b1))
            if h1 > bounds[1][minimum]:
                continue
            a2, b2 = double_ratio(a1, b1)
            h2 = max(abs(a2), abs(b2))
            if h2 > bounds[2][minimum]:
                continue
            max_index = minimum
            while max_index < cap and all(h <= box[max_index+1]
                                          for h, box in zip((h0, h1, h2), bounds)):
                max_index += 1
            stats['generator ratios passing height'] += 1
            for word, reads in positive_reads(a, b, max_index, minimum):
                if degree_sieve and word[-1] < 5 and b > strip_bounds.get(word, 0):
                    continue
                stats['cyclic triples'] += 1
                rows = primitive_rows(reads, height)
                if rows is None:
                    continue
                stats['two-row candidates'] += 1
                digest.update((repr(rows)+'\n').encode('ascii'))
                if emit_strips:
                    print(rows)
                for j, k, gap, u, v, ratios in row_pairs(rows):
                    stats['perpendicular pair tests'] += 1
                    coefficients = relation(u, v, gap, cap, ratios)
                    if coefficients is None:
                        continue
                    stats['exact perpendicular relations'] += 1
                    print('perpendicular relation:', rows, (j, k), coefficients, flush=True)
                    for board in complete(rows, j, k, gap, u, coefficients, cap, height):
                        n = check_board(board, cap)
                        print('completed:', n, board, flush=True)
                        if n >= 4:
                            boards.add(board)
    print('height', height, 'shard', part, '/', parts, 'indices', minimum, 'to', cap,
          'ratio bound', ratio_bound, 'degree sieve', degree_sieve, flush=True)
    print(dict(stats), 'boards:', len(boards), flush=True)
    print('ordered candidate sha256', digest.hexdigest(), flush=True)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('height', nargs='?', type=int)
    parser.add_argument('--part', type=int, default=0)
    parser.add_argument('--parts', type=int, default=1)
    parser.add_argument('--minimum', type=int, choices=(3, 4), default=4)
    parser.add_argument('--emit-strips', action='store_true')
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--degree-sieve', action='store_true')
    options = parser.parse_args()
    if options.self_test:
        self_test()
    if options.height is None:
        if not options.self_test:
            parser.error('specify height or --self-test')
    elif options.height < 2 or not 0 <= options.part < options.parts:
        parser.error('require height >= 2 and 0 <= part < parts')
    else:
        search(options.height, options.part, options.parts, options.minimum, options.emit_strips,
               options.degree_sieve)
