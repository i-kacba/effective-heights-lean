"""Regenerate the pure-word factor data using PARI/GP."""

import argparse
import ast
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    directory = Path(__file__).parent
    rows = ast.literal_eval((directory / "words.data").read_text())
    words = [list(word) for row in rows for word in row if len(set(map(abs, word))) == 3]
    assert len(words) == 184
    program = f"pureWordList={words};\n" + (directory / "pure_words.gp").read_text()
    result = subprocess.run(
        [args.gp, "-q", "-f"], input=program, text=True, capture_output=True, check=True
    )
    table, *reports = (ast.literal_eval(line) for line in result.stdout.splitlines())
    assert len(table) == 17
    assert [word for word, _, _, _ in reports] == words, result.stderr

    def field(coefficients):
        assert all(isinstance(c, int) for c in coefficients)
        return " ".join(map(str, coefficients))

    def emit(name, lines):
        data = "\n".join(lines) + "\n"
        target = directory / name
        if args.check:
            assert target.read_text() == data, name
        else:
            target.write_text(data)

    emit("pure-multiples.txt", ("|".join(map(field, entry)) for entry in table))
    lines = []
    identities = []
    for word, roots, factors, (scalar, denominator, cancellation) in reports:
        if word == [1, 2, 3]:
            assert set(roots) == {2}
        else:
            assert set(roots) <= {0, 8}
        fields = [field(word), field(roots)]
        fields.extend(field([p, *cs]) for p, cs in factors)
        lines.append("|".join(fields))
        identities.append("|".join(map(field, [[scalar], denominator, cancellation])))
    emit("pure-factors.txt", lines)
    emit("pure-identities.txt", identities)
    print(f"{len(reports)} words, {sum(len(f) for _, _, f, _ in reports)} modular factors")


if __name__ == "__main__":
    main()
