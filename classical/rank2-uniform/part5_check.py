#!/usr/bin/env python3
"""Replay the Q_5 certificates in Part V using cyclic residue tables."""

from ast import literal_eval
from itertools import combinations, product
from math import gcd
from pathlib import Path


P = 5
PACKETS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8))
SLOPES = ((1, 0), *((a, 1) for a in range(P)))
GOOD = {
    1: (None, (2, 2), (0, 4), (4, 0), (0, 1), (2, 3)),
    2: (None, (4, 1), (3, 3), (2, 0), (3, 2), (4, 4)),
}
EXACT_SIX = (None, (2, -3), (0, -1), (-1, 0), (0, 1), (2, 3))
INPUT = Path(__file__).with_name("part5_inputs.txt")
NEW_FLEX = (20, 21, 25, 31, 32, 173, 174, 242, 243, 244, 271, 274, 294, 336, 371)
OLD_TWO = (*range(385, 404), 442, 446)
IDS = (*NEW_FLEX, *OLD_TWO, 447)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def rows(path):
    lines = [line.split(maxsplit=1) for line in path.read_text().splitlines()]
    assert tuple(int(i) for i, _ in lines) == IDS
    for i, line in lines:
        board = literal_eval(line)
        minors = [abs(det(u, v)) for u, v in combinations(board, 2)]
        assert len(board) == 9 and all(any(v) for v in board)
        assert max(minors) == 7 and gcd(*minors) == 1
        yield int(i), board


def residues(board, b, indices):
    for image in product(indices, repeat=2):
        labels = tuple(dot(v, image) % 6 for v in board)
        for line in PACKETS:
            ys = [GOOD[b][labels[i]][1] for i in line if labels[i]]
            if len(ys) == 1:
                break
            if len(ys) == 2 and sum(ys) % P:
                break
            if len(ys) == 3 and (sum(y * z for y, z in combinations(ys, 2)) + b) % P:
                break
        else:
            yield image, labels


def formal(board):
    return tuple(
        next((j for j, line in enumerate(PACKETS, 1)
              if sum(dot(board[i], slope)**3 for i in line) % P), 0)
        for slope in SLOPES
    )


def flex(board, labels, ramified):
    signs = {0: 0, 2: -1, 4: 1}
    signs = [signs[i] for i in labels]
    tests = []
    for line in PACKETS:
        finite = [i for i in line if signs[i]]
        if len(finite) == 3:
            minority = next(i for i in finite if sum(signs[i] == signs[j] for j in finite) == 1)
            tests.append((minority, *(i for i in finite if i != minority)))
        else:
            tests.append(tuple(finite) if finite else tuple(line) + (-1,))
    if ramified:
        for j, line in enumerate(tests, 1):
            if len(line) == 3:
                return ("fractional", j)

    def fails(slope, test):
        if len(test) == 3:
            return dot(board[test[0]], slope) % P
        cells = test if len(test) == 2 else test[:-1]
        return sum(dot(board[i], slope)**3 for i in cells) % P

    allowed = [s for s in SLOPES if not any(fails(s, line) for line in tests)]
    if not allowed:
        return ("flex-slopes", tuple(next(j for j, line in enumerate(tests, 1)
                                          if fails(s, line)) for s in SLOPES))

    if not all(len(line) == 3 for line in tests):
        return None
    for axis in (0, 1):
        shallow = 1 - axis
        if any(board[m][shallow] or not (board[a][shallow] * board[b][shallow] % P)
               for m, a, b in tests):
            continue
        pairs = [(board[m][axis], signs[m] * board[a][shallow] * board[b][shallow])
                 for m, a, b in tests]
        for (i, u), (j, v) in combinations(enumerate(pairs, 1), 2):
            if det(u, v) % P:
                return ("flex-minor", i, j, u, v)
    return None


def two(board, labels):
    assert set(labels) <= {0, 3}
    forms, cubics = [], []
    for line in PACKETS:
        finite = tuple(i for i in line if labels[i])
        poles = tuple(i for i in line if not labels[i])
        assert len(finite) in (0, 2)
        forms.append(tuple(sum(board[i][j] for i in finite) for j in range(2)))
        cubics.append((finite, poles))
    for (i, u), (j, v) in combinations(enumerate(forms, 1), 2):
        if det(u, v) % P:
            return ("two-linear", i, j, det(u, v))

    slopes = [s for s in SLOPES if all(dot(form, s) % P == 0 for form in forms)]
    assert len(slopes) == 1
    s, = slopes
    values = [-6 * sum(dot(board[i], s)**3 for i in finite)
              - sum(dot(board[i], s)**3 for i in poles)
              for finite, poles in cubics]
    for i, u in enumerate(forms):
        for j, v in enumerate(forms):
            for axis, a in enumerate(u):
                b = v[axis]
                if a % P and not det(u, v) and (a * values[j] - b * values[i]) % P:
                    return ("two-cubic", i + 1, j + 1, s, a, b, (a * values[j] - b * values[i]) % P)
    return None


def six(board, labels):
    centres = [EXACT_SIX[i] for i in labels]
    for j, line in enumerate(PACKETS, 1):
        reading = [i for i in line if centres[i] is not None]
        if len(reading) != 2:
            continue
        a, b = reading
        x, y = centres[a]
        if not x or centres[b] != (x, -y):
            continue
        u = tuple(a + b for a, b in zip(board[a], board[b]))
        slopes = [s for s in SLOPES if dot(u, s) % P == 0]
        if len(slopes) != 1:
            continue
        s, = slopes
        for k, other in enumerate(PACKETS, 1):
            if any(centres[i] is None for i in other):
                continue
            flexes = [i for i in other if centres[i][0] == 0]
            if len(flexes) != 2:
                continue
            a, b = flexes
            e = centres[a][1]
            if centres[b][1] != -e:
                continue
            c, = set(other) - set(flexes)
            y = centres[c][1]
            value = 4 * ((y - e) * dot(board[a], s)**3 + (y + e) * dot(board[b], s)**3)
            if value % P:
                return ("six-cubic", j, k, s, value % P)
    return None


def transverse(board, b, image, labels):
    for j, line in enumerate(PACKETS, 1):
        for k in line:
            a, c = (i for i in line if i != k)
            if labels[k] or not all(labels[i] and GOOD[b][labels[i]][0] for i in (a, c)):
                continue
            r = gcd(*board[k])
            w = tuple(t // r for t in board[k])
            u = tuple(v + z for v, z in zip(board[a], board[c]))
            if det(u, w):
                continue
            axis = 0 if w[0] else 1
            t = u[axis] // w[axis]
            if not t:
                continue
            g = gcd(r, t)
            if (r // g) % P and (t // g) % P and g * dot(w, image) % 6 == 0:
                return ("translated-depth", j, k + 1, w, r, t, g)
    return None


def certificate(board):
    output = {"origin": formal(board)}
    assert all(output["origin"])
    for model, b, indices in (
        ("bad-two", 1, (0, 3)),
        ("bad-flex", 1, (0, 2, 4)),
        ("good-square", 1, range(6)),
        ("good-nonsquare", 2, range(6)),
    ):
        output[model] = []
        for image, labels in residues(board, b, indices):
            if not any(image):
                continue
            if set(labels) <= {0, 3}:
                witness = two(board, labels)
            elif b == 1 and set(labels) <= {0, 2, 4}:
                witness = flex(board, labels, model == "bad-flex")
            elif b == 1:
                witness = six(board, labels)
            else:
                witness = transverse(board, b, image, labels)
            assert witness is not None, (model, image, labels)
            output[model].append((image, witness))
    return output


if __name__ == "__main__":
    for index, labels in rows(INPUT):
        print(index, certificate(labels))
    print("Q_5 exclusions:", len(IDS), "survivors: 0")
