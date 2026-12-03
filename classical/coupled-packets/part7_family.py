"""Verify an explicit unbounded family passing the named local predicates."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd

PACKETS = tuple(tuple(3*i+j for j in range(3)) for i in range(3))
PACKETS += tuple(zip(*PACKETS))
ACTIVE = (0, 1, 3, 4)
D = 6*113*19
R, S = 114*5**3, 114*401**3
BASE = (583, R-583, 222, S-583, 583-R-S, 246, 336, 132, 444)
SECOND = (1, -1, 5, -1, 1, -5, 401, -401, 0)
VARIABLE = (2, 5, 6, 7, 8)


def flex_family(N):
    log_numerators = ((30,31,32), (-16,-15,-14), (-4,-3,-2))
    second = ((0,1,4), (1,0,7), (4,7,0))
    diagonal = (4, 7, 28)
    power = 0
    labels = []
    for i, j in product(range(3), repeat=2):
        if i == j:
            labels.append((diagonal[i], 0))
            continue
        power += 1
        m = log_numerators[(i+j) % 3][(i-j) % 3]
        a = m*pow(64, -1, 113) % 113
        a += 113*(2*(2-a) % 3)
        labels.append((a+339*N**power, second[i][j]))
    return tuple(labels)


def signed_sum(terms):
    a = [0]*6
    b = 0
    for i, t in terms:
        a[0] += t*BASE[i]
        if i in VARIABLE:
            a[1+VARIABLE.index(i)] += t*D
        b += t*SECOND[i]
    return tuple(a), b


def determinant(u, v):
    return tuple(v[1]*a-u[1]*b for a, b in zip(u[0], v[0]))


def bound(poly):
    d = next(i for i in reversed(range(len(poly))) if poly[i])
    return 2+max((abs(x)//abs(poly[d]) for x in poly[:d]), default=0)


def certificate():
    cutoff = 1

    def avoid(poly):
        nonlocal cutoff
        cutoff = max(cutoff, bound(poly))

    for i, j in combinations(range(9), 2):
        avoid(determinant(signed_sum(((i, 1),)), signed_sum(((j, 1),))))

    add = {(i+j)%3: {} for i, j in product(range(3), repeat=2)}
    for i, j in product(range(3), repeat=2):
        add[(i+j)%3][(i-j)%3] = 3*i+j
    for (i, j), (k, l) in product(combinations(range(3), 2), repeat=2):
        a, b = signed_sum(((add[i][k], 1), (add[j][l], 1),
                           (add[i][l], -1), (add[j][k], -1)))
        if not b:
            avoid(a)

    signed_labels = list(product(range(9), (1, -1)))
    sums = {}
    for pair in combinations_with_replacement(signed_labels, 2):
        a, b = signed_sum(pair)
        if not (any(a) or b):
            continue
        for v in sums.setdefault(b, []):
            if a != v:
                avoid(tuple(x-y for x, y in zip(a, v)))
        sums[b].append(a)

    # The only nontrivial exact signed pair coincidences use the active cycle.
    hits = {}
    for pair in combinations_with_replacement(signed_labels, 2):
        w = signed_sum(pair)
        if any(w[0]) or w[1]:
            if w in hits:
                assert {i for i, _ in pair+hits[w]} == set(ACTIVE)
            hits[w] = pair

    assert gcd(R, S) == 114 and gcd(444, 19) == 1
    assert (BASE[0]*SECOND[2]-SECOND[0]*BASE[2]) % 6 == 5
    assert tuple(BASE[i] % 6 for i in range(9)) == (1,5,0,5,1,0,0,0,0)
    for line in PACKETS:
        f = [i for i in line if i in ACTIVE]
        if f:
            i, j = f
            k, = [k for k in line if k not in ACTIVE]
            assert SECOND[i]+SECOND[j] == 0
            assert BASE[i]+BASE[j] == 114*SECOND[k]**3
        else:
            assert sum(SECOND[i]**3 for i in line) == 0

    theta = tuple(x if x < 30 else x-113 for x in (a % 113 for a in BASE))
    for i, j in product(range(3), repeat=2):
        r, c = (i+j)%3, (i-j)%3
        assert theta[3*i+j] == (18+c if r==0 else -11+3*r+c)
    for line in PACKETS:
        t = [Fraction(theta[i], 113) for i in line]
        assert sum(x > 0 for x in t) == 1 and max(map(abs, t)) < Fraction(1, 3)
        assert min(t)+max(t) > 0
    return cutoff


if __name__ == "__main__":
    print("All symbolic checks hold for N >=", certificate())
    board = flex_family(32)
    assert gcd(*(determinant(((a,), b), ((c,), d))[0] for (a, b), (c, d)
                 in combinations(board, 2))) == 1
    for line in PACKETS:
        (a, _), ((b, c), (d, e)) = next(board[i] for i in line if i % 4 == 0), [
            board[i] for i in line if i % 4 != 0
        ]
        assert a == c*e and a % 3 == 1 and b % 3 == d % 3 == 2
        logs = [((64*board[i][0]+56) % 113)-56 for i in line]
        assert sum(t > 0 for t in logs) == 1 and max(logs)+min(logs) > 0
    print("Fully finite flex specialization and real log checks passed.")
