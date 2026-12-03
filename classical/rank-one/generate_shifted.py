"""Build the exact modular sieve tables for the shifted rank-one words."""

from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import sys

from generate_words import words_for


PRIMES = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67)
MAX_INDEX = 34


def add(p, left, right):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u:
        if (y + v) % p == 0:
            return None
        numerator, denominator = 3 * x * x, 2 * y
    else:
        numerator, denominator = v - y, u - x
    slope = (numerator * pow(denominator, -1, p)) % p
    x_sum = (slope * slope - x - u) % p
    return x_sum, (slope * (x - x_sum) - y) % p


def ordinate_table(order, p, q):
    t = (q**3 if order == 2 else q * q - 1) % p
    k = (t * t * (t + 1)**3) % p
    if k == 0:
        return None
    generator = t * (t + 1) % p, t * (t + 1)**2 % p
    torsion = (-(q * q) * (t + 1) % p, 0) if order == 2 else (0, t * q**3 % p)
    offsets = [None]
    for _ in range(1, order):
        offsets.append(add(p, offsets[-1], torsion))
    values = []
    multiple = None
    for _ in range(1, MAX_INDEX + 1):
        multiple = add(p, multiple, generator)
        for offset in offsets:
            point = add(p, multiple, offset)
            values.append(-1 if point is None else point[1])
    return k, values


def allowed_mask(order, p, table, cases):
    if table is None:
        return 2**len(cases) - 1
    k, values = table

    def ordinate(n, offset):
        if n > 0:
            return values[(n - 1) * order + offset]
        y = values[(-n - 1) * order + (-offset) % order]
        return -1 if y == -1 else (-y) % p

    mask = 0
    for i, marks in enumerate(cases):
        a, b, c = (ordinate(n, j) for n, j in marks)
        if -1 in (a, b, c) or (a * b + a * c + b * c + k) % p == 0:
            mask |= 1 << i
    return mask


def stages(order, height):
    words = [w for a in range(1, 26) for w in words_for(a) if max(map(abs, w)) >= 7]
    cases = [list(zip(w, offsets)) for w in words for offsets in product(range(order), repeat=3)
             if any(offsets)]
    excluded = {-1, 0, 2} if order == 2 else {-3, -1, 0, 1, 3}
    active = {Fraction(u, v): 2**len(cases) - 1
              for u in range(-height, height + 1) for v in range(1, height + 1)
              if gcd(u, v) == 1 and Fraction(u, v) not in excluded}
    for p in PRIMES:
        rows = {}
        for q, bits in list(active.items()):
            if q.denominator % p == 0:
                continue
            r = q.numerator * pow(q.denominator, -1, p) % p
            if r not in rows:
                table = ordinate_table(order, p, r)
                rows[r] = table, allowed_mask(order, p, table, cases)
            bits &= rows[r][1]
            if bits:
                active[q] = bits
            else:
                del active[q]
        yield p, rows
        if not active:
            break
    assert not active


def encode_row(r, table, mask):
    if table is None:
        return f"({r}, none, {mask})"
    k, values = table
    ys = "#[" + ", ".join(map(str, values)) + "]"
    return f"({r}, some ({k}, {ys}), {mask})"


def main():
    directory = Path(__file__).parent
    verify = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not verify:
        raise SystemExit("usage: generate_shifted.py [--check]")

    def output(name, rows):
        path = directory / name
        contents = "[\n" + ",\n".join(rows) + "\n]\n"
        if verify:
            assert path.read_text() == contents, name
        else:
            path.write_text(contents)

    audit = []
    for order, height in ((2, 8), (3, 38)):
        text = []
        prof = dict(stages(order, height))
        for p, rows in prof.items():
            data = ",\n      ".join(encode_row(r, *row) for r, row in sorted(rows.items()))
            text.append(f"  ({p}, [\n      {data}\n  ])")
            r, (table, mask) = max(
                ((r, row) for r, row in rows.items() if row[0] is not None),
                key=lambda item: (item[1][1] % 2**64).bit_count(),
            )
            row = encode_row(r, table, mask % 2**64)
            audit.append(f"  ({order}, {p}, " + row[1:])
        output(f"shifted-{order}.data", text)
        masks = []
        for p, rows in prof.items():
            masks.append(" ".join([str(p), *(str(rows[r][1]) if r in rows else "-" for r in range(p))]))
        payload = "\n".join(masks) + "\n"
        path = directory / f"masks-{order}.txt"
        if verify:
            assert path.read_text() == payload, path.name
        else:
            path.write_text(payload)
        coords = []
        for p, rows in prof.items():
            encoded = [str(p)]
            for r in range(p):
                if r not in rows:
                    encoded.append("-")
                else:
                    table = rows[r][0]
                    if table is None:
                        encoded.append("0")
                    else:
                        k, ys = table
                        encoded.append(str(k + 1 + sum((y + 1) << (7 * (i + 1)) for i, y in enumerate(ys))))
            coords.append(" ".join(encoded))
        path = directory / f"coords-{order}.txt"
        payload = "\n".join(coords) + "\n"
        if verify:
            assert path.read_text() == payload, path.name
        else:
            path.write_text(payload)
        print(f"Order {order}: exact sieve has zero survivors at {p}.")
    assert len(audit) == 21
    output("shifted-audit.data", audit)


if __name__ == "__main__":
    main()
