"""Test cubic residue classes of the two remaining root-lift radicands."""

import argparse
import re

from flint import nmod_mat, nmod_poly


def block(text, name):
    content = text.split(f"{name}_BEGIN\n", 1)[1].split(f"{name}_END\n", 1)[0].strip()
    return [list(map(int, line.split(","))) for line in content.splitlines()
            if re.fullmatch(r"-?\d+(,-?\d+)*", line)]


def main(path, prime):
    text = path.read()
    matrix, vectors = block(text, "MATRIX"), block(text, "ROW_PHASE_VECTORS")
    size = len(matrix)
    multiply = nmod_mat(matrix, prime)
    current = nmod_mat([[x] for x in vectors[0]], prime)
    powers = nmod_mat(size, size, prime)
    for j in range(size):
        for i in range(size):
            powers[i, j] = current[i, 0]
        current = multiply * current
    columns = nmod_mat([list(xs) for xs in zip(*vectors[1:])], prime)
    coeffs = powers.solve(columns)
    radicands = [nmod_poly([int(coeffs[i, j]) for i in range(size)], prime) for j in range(2)]
    factors = multiply.charpoly().factor()[1]
    assert all(exponent == 1 for _, exponent in factors)
    rows = []
    for factor, _ in factors:
        degree = factor.degree()
        if (prime**degree - 1) % 3:
            continue
        symbols = [(r % factor).pow_mod((prime**degree - 1)//3, factor) for r in radicands]
        assert all(symbol != 0 for symbol in symbols)
        generator = next((symbol for symbol in symbols if symbol != 1), None)
        row = tuple(0 if symbol == 1 else 1 if symbol == generator else 2 for symbol in symbols)
        rows.append(row)
        print(f"residue degree {degree}, cubic character row {row}")
    assert any((a+b) % 3 for a,b in rows)
    print("the product of the two row-phase radicands is not a cube")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=argparse.FileType("r"))
    parser.add_argument("prime", type=int)
    args = parser.parse_args()
    main(args.file, args.prime)
