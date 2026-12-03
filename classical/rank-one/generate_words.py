"""Generate the row-wise index word certificate with exact integer arithmetic."""

from pathlib import Path


def fits(a, b, c):
    for x, y, z in ((a, b, c), (b, a, c), (c, a, b)):
        if y * z - x**2 > 25 or -2 * y * z - x**2 > 67:
            return False
    return True


def words_for(a):
    for b in range(a, 27):
        for c in range(b, 27):
            if a != c and fits(a, b, c):
                yield a, b, c
    if a <= 9:
        for b in range(a, 75):
            for c in range(-34, 0):
                if fits(a, b, c):
                    yield a, b, c


def main():
    rows = [list(words_for(a)) for a in range(1, 26)]
    words = [word for row in rows for word in row]
    assert len(words) == 457
    path = Path(__file__).with_name("words.data")
    path.write_text("[\n" + ",\n".join(
        "  [" + ", ".join(f"({a}, {b}, {c})" for a, b, c in row) + "]"
        for row in rows
    ) + "\n]\n")



if __name__ == "__main__":
    main()

