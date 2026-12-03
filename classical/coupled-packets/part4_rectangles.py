"""The additive-diagonal predicate of Programme B VI, equation (12a)."""
from ast import literal_eval
from itertools import combinations, product
import sys

from real_log_screen import ADD


AT = {x: i for i, x in enumerate(ADD)}
RECTANGLES = tuple((AT[i,j], AT[k,l], AT[i,l], AT[k,j])
                   for (i,k), (j,l) in product(combinations(range(3),2), repeat=2))


def violation(board, torsion=1):
    for i, j, k, l in RECTANGLES:
        if not any(board[i][a]+board[j][a]-board[k][a]-board[l][a] for a in range(2)):
            if torsion == 1 or (board[i][2]+board[j][2]-board[k][2]-board[l][2]) % torsion == 0:
                return i, j, k, l
    return None


if __name__ == "__main__":
    for line in sys.stdin:
        if not line.startswith("("):
            continue
        raw, suffix = line.split(") ", 1) if ") " in line else (line.rstrip()[:-1], "")
        key = raw+")"
        if suffix and not suffix.startswith("open "):
            print(line.rstrip())
            continue
        witness = violation(literal_eval(key))
        if witness is not None:
            print(key, "rectangle", witness)
        else:
            print(line.rstrip())
