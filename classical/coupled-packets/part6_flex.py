"""Two flex-translation certificates at determinant five."""
from ast import literal_eval
import sys

from part5_cayley import three_map
from part5_cross import condition

RECORDS = (
    ((1,0,0),(0,5,0),(-1,3,1),(-1,-1,2),(-1,1,0),(1,-4,2),(-1,3,2),(0,-4,1),(0,-3,1)),
    ((1,0,0),(0,5,0),(-1,3,2),(-1,-1,1),(-1,-1,2),(1,-4,1),(-1,1,0),(0,-4,2),(0,-3,2)),
)


def certificate(board):
    t = RECORDS.index(board) + 1
    anchor = 4 if t == 1 else 6
    basis = (0, 1, 0)
    relation = tuple(board[3][i]-board[7][i]-board[2][i] for i in range(3))
    assert relation[:2] == (0, 0) and relation[2] % 3 == 0
    assert tuple(board[0][i]+board[anchor][i] for i in range(3)) == basis
    q, b, c = three_map(5, 0), three_map(-4, t), three_map(-3, t)
    if t == 1:
        # Z_2 = Z_6 - T. Recover their product-one rows and the first column.
        w2 = 1-b*c
        w0 = 1/(q*w2)
        w3 = q*w2*b*c
        adjacent = 1/(q*b)
    else:
        # Z_3 = Z_4 - T. Recover the first column and first row.
        w3 = 1-q*b
        w0 = b*c/w3
        w2 = w3/(q*b*c)
        adjacent = 1/(b*c)

    def numerator(*readings):
        return condition(*((z+1)/(z-1) for z in readings), 3).numer

    a = numerator(w3, 1/b, 1/w2)
    b = numerator(w0, adjacent, three_map(-1, 0))
    degrees = a.degree(), b.degree(), a.gcd(b).degree()
    assert degrees == ((285,266,0) if t == 1 else (261,219,0)), degrees
    return t, degrees


if __name__ == "__main__":
    if "--ledger" in sys.argv:
        for line in sys.stdin:
            if line.endswith(" SURVIVOR None\n"):
                board = literal_eval(line.removesuffix(" SURVIVOR None\n"))
                if board in RECORDS:
                    print(board, "flex-translation", certificate(board))
                    continue
            print(line, end="")
    else:
        for board in RECORDS:
            print(board, certificate(board))
