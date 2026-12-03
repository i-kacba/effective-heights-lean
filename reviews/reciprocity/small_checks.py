"""Small exhaustive checks (pure Python, repository root):
  nice -n 19 python3 -B reviews/reciprocity/small_checks.py
1. Chains in the partition lattice of six labels (cone counts of the K_6 fan).
2. The two-diagonal block rule of the tropical report, section 2, over F_p:
   with X, Y, Z, W nonzero, both diagonal packets pass the residue test for
   excess at H  <=>  the block A, B, C0, D0 vanishes; and on that support
   exactly one diagonal phase is nontrivial <=> both exterior phases are.
"""
from functools import lru_cache
from itertools import product


def set_partitions(items):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        for i in range(len(part)):
            yield tuple(sorted(part[:i] + (tuple(sorted((first,) + part[i])),) + part[i + 1:]))
        yield tuple(sorted(((first,),) + part))


def chains():
    parts = sorted(set(set_partitions(tuple(range(6)))))
    finer = lambda a, b: a != b and all(any(set(x) <= set(y) for y in b) for x in a)
    bottom, top = tuple((i,) for i in range(6)), (tuple(range(6)),)
    inner = [p for p in parts if p not in (bottom, top)]

    @lru_cache(maxsize=None)
    def count(p, k):  # chains p < x1 < ... < xk < top with k inner elements
        if k == 0:
            return 1
        return sum(count(q, k - 1) for q in inner if finer(p, q))

    return [count(bottom, k) for k in range(5)]


def block_rule(p):
    cubes = {}
    for r in range(1, p):
        cubes.setdefault(r ** 3 % p, []).append(r)
    cubes[0] = [0]
    mu3 = {r for r in range(1, p) if pow(r, 3, p) == 1}
    inv = lambda a: pow(a, p - 2, p)
    tested = support = 0
    for P1, P2, Q0, Q1, Q2 in product(range(p), repeat=5):
        P, Q = (0, P1, P2), (Q0, Q1, Q2)
        M = [[(P[i] - Q[j]) % p for j in range(3)] for i in range(3)]
        if any(M[i][j] not in cubes for i in range(3) for j in range(3)):
            continue
        if 0 in (M[0][2], M[1][2], M[2][0], M[2][1]):
            continue
        A, B, C0, D0 = (cubes[M[0][0]][0], cubes[M[0][1]][0],
                        cubes[M[1][0]][0], cubes[M[1][1]][0])
        Y, W = cubes[M[1][2]][0], cubes[M[2][1]][0]
        for X in cubes[M[0][2]]:
            for Z in cubes[M[2][0]]:
                r1 = X * Z * inv(Y * W) % p
                r2 = X * W * inv(Y * Z) % p
                act1 = B * C0 % p == 0 and r1 in mu3
                act2 = A * D0 % p == 0 and r2 in mu3
                block = (A, B, C0, D0) == (0, 0, 0, 0)
                assert (act1 and act2) == block, (p, P, Q)
                if block:
                    eta, theta = X * inv(Y) % p, Z * inv(W) % p
                    assert eta in mu3 and theta in mu3
                    assert ((r1 != 1) + (r2 != 1) == 1) == (eta != 1 and theta != 1)
                    support += 1
                tested += 1
    return tested, support


if __name__ == "__main__":
    print("chains of Pi_6 by number of inner flats:", chains())
    for p in (5, 7, 13, 19):
        print("block rule p=%d: grids tested %d, double-active supports %d" % ((p,) + block_rule(p)))
