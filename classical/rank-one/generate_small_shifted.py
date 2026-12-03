"""Generate exact PARI/GP certificates for the small shifted words.

Output is a line-oriented JSON stream. The optional certificate stream starts
each family with the twelve nonzero signed-index rows of ordinate fractions,
in order -6,...,-1,1,...,6. Each case then gives its word, offsets, scalar,
reduced denominator, cancellation polynomial, and linear and modular factors.
Polynomials are coefficient lists in ascending order, with each coefficient
and the scalar encoded as a [numerator, denominator] pair.
"""

import argparse
import ast
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--certificates", action="store_true")
    args = parser.parse_args()
    directory = Path(__file__).parent
    rows = ast.literal_eval((directory / "words.data").read_text())
    words = [list(word) for row in rows for word in row if max(map(abs, word)) <= 6]
    assert len(words) == 164
    program = (
        f"smallWordList={words};\nemitCertificates={int(args.certificates)};\n"
        + (directory / "small_shifted.gp").read_text()
    )
    result = subprocess.run(
        [args.gp, "-q", "-f"], input=program, text=True, capture_output=True, check=True
    )
    records = [ast.literal_eval(line) for line in result.stdout.splitlines()]
    coverage = [record[1:4] for record in records if record[0] == "summary"]
    assert coverage == [[2, 1148, 248], [3, 4264, 3462]], result.stderr
    for record in records:
        print(json.dumps(record, separators=(",", ":")))


if __name__ == "__main__":
    main()
