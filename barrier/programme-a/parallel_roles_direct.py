"""Enumerate labelled slot arrays, then compare full orbits with the Part 3 replay."""

from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path


def direct_orbits(letters, ordered):
    # A row code assigns its type to the diagonal, and explicit role names to
    # the off-diagonal cells. Equal off-role names mean interchangeable slots.
    choices = [(letter, j, k) for letter in letters
               for j, k in (("b", "c"), ("c", "b"))]
    choices = [(letter, j, k) for letter, j, k in choices if letter == ordered]
    choices += [(letter, "*", "*") for letter in letters if letter != ordered]

    def array(a, b, c):
        return (a[0], a[1], a[2], b[2], b[0], b[1], c[1], c[2], c[0])

    def relabel(board, labels):
        return tuple(board[3*i+j] for i in labels for j in labels)

    def decode(board):
        role = {"b": 1, "c": -1, "*": 0}
        return ((board[0], role[board[1]]), (board[4], role[board[5]]),
                (board[8], role[board[6]]))

    unvisited = {array(a, b, c) for a in choices for b in choices for c in choices
                 if len({a, b, c}) != 1}
    orbits = set()
    while unvisited:
        orbit = {unvisited.pop()}
        pending = list(orbit)
        while pending:
            board = pending.pop()
            for transposition in [(1, 0, 2), (0, 2, 1)]:
                other = relabel(board, transposition)
                if other not in orbit:
                    orbit.add(other)
                    pending.append(other)
        unvisited.difference_update(orbit)
        orbits.add(min(map(decode, orbit)))
    return orbits


def word(triple):
    return "".join(kind + {-1: "-", 0: "", 1: "+"}[role] for kind, role in triple)


if __name__ == "__main__":
    with redirect_stdout(StringIO()):
        previous = run_path(str(Path(__file__).with_name("part3_checks.py")))
    for name, letters, ordered in [("negative", "AB", "B"), ("positive", "CDEF", "E")]:
        result = direct_orbits(letters, ordered)
        assert result == previous[name], (result - previous[name], previous[name] - result)
        counts = Counter("".join(kind for kind, _ in triple) for triple in result)
        print(name, len(result), dict(sorted(counts.items())))
        print(" ".join(map(word, sorted(result))))
