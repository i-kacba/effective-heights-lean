"""Exact Stage I witnesses. Run with Python 3 and the repository referee's word list."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import runpy

definitions = runpy.run_path(str(Path(__file__).resolve().parents[2] / "reviews" /
                                 "gramrank2" / "check_model.py"))
words = definitions["test_vectors"]
depth_twice = definitions["depth_twice"]
through = definitions["THROUGH"]
height = definitions["height"]
never_zero = definitions["never_zero"]
dot = definitions["dot"]


def verify(rows, active):
    # Integer masses in units of 1/3, with opposite nonreal phase choices averaged.
    vectors = [rows[c // 3] for c in range(9)]
    for c, weights in enumerate(active):
        assert sum(weights.values()) == 3 * dot(vectors[c], vectors[c])
        for k, (a, b) in enumerate(through[c]):
            rhs = sum(m * (2 if z[k] == 0 else -1) for z, m in weights.items())
            assert rhs == 6 * dot(vectors[a], vectors[b])
    cases = Counter()
    for word in words():
        q = height(word, vectors)
        coeff = dict(word)
        full = [coeff.get(i, (0, 0)) for i in range(9)]
        D = hard = 0
        for c, weights in enumerate(active):
            for (s, t), mass in weights.items():
                contribution = mass * depth_twice(full, c, s, t)
                D += contribution
                if c in coeff:
                    hard += contribution
        if 6 * q < D:
            assert q == 0 and not hard and not never_zero(word), (word, q, D, hard)
            cases["individual identity escape"] += 1
        else:
            cases["ordinary floor"] += 1
    assert sum(cases.values()) == 10035
    print(rows, dict(cases))


def pattern_counts():
    lines = [frozenset(3 * i + p[i] for i in range(3)) for p in permutations(range(3))]
    classes = Counter()
    generators = Counter()
    for mask in range(512):
        S = {c for c in range(9) if mask & (1 << c)}
        if any(len(S & T) == 2 for T in lines):
            continue
        classes[len(S)] += 1
        if not S or len(S) == 9 or len(S) in (2, 3) and S not in lines:
            continue
        edges = [sorted(T - S) for T in lines if len(S & T) == 1]
        vertices = sorted(set().union(*edges))
        decisions = set()
        for phases in product(range(3), repeat=len(vertices)):
            lab = dict(zip(vertices, phases))
            decisions.add(tuple(lab[a] == lab[b] for a, b in edges))
        generators[len(S)] += len(decisions)
    assert classes == {0: 1, 1: 9, 2: 18, 3: 12, 5: 9, 9: 1}
    assert generators == {1: 36, 3: 48, 5: 108}
    print("Depth layers", dict(sorted(classes.items())), "Gram generators", 1+sum(generators.values())+36)


def local_seeds():
    p = 31
    q = p**3
    def valuation(n):
        assert n
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        return k, n % p
    def pair(x):
        return sum(a * b for a, b in combinations(x, 2))
    def volume(x):
        return x[0] * x[1] * x[2]
    all_cells = set(range(9))
    examples = [
        ([1+q, q, q*(1+p)], [1, 0, 2*p*q], {0}),
        ([q, 1+q, 2+q], [0, -1, -2], {0, 4, 8}),
        ([q, 1+q, 1+p+q], [0, 1, 1+p], {0, 4, 5, 7, 8}),
        ([1, 1+p*p, 8], [0, p*p, 3*p*p], all_cells),
    ]
    residues = {i**3 % p for i in range(1, p)}
    for rows, cols, support in examples:
        D = (pair(rows)-pair(cols))**2 - 4*(sum(rows)+sum(cols))*(volume(rows)+volume(cols))
        V = valuation(D)[0]
        s = []
        for a in rows:
            for b in cols:
                v, u = valuation(a+b)
                assert v % 3 == 0 and u in residues
                s.append(v//3)
        h6 = [max(0, V - 3*sum(s[k] for k in range(9) if k != c and
                                    (k//3 == c//3 or k%3 == c%3))) for c in range(9)]
        assert {c for c, h in enumerate(h6) if h} == support
        assert len({h6[c] for c in support}) == 1
        print("31-adic depths times six", h6)


if __name__ == "__main__":
    verify([(1, 0), (1, 0), (1, 1)],
           [{(0, 0): 3} for _ in range(6)] +
           [{(0, 0): 2, (0, 1): 2, (1, 0): 2} for _ in range(3)])
    verify([(1, 0, 0), (0, 1, 0), (0, 0, 1)],
           [{(0, 1): 1, (1, 0): 1, (1, 2): 1} for _ in range(9)])
    verify([(0, 0), (1, 0), (0, 1)],
           [{} for _ in range(3)] + [{(0, 0): 1, (1, 2): 2} for _ in range(6)])
    pattern_counts()
    local_seeds()

