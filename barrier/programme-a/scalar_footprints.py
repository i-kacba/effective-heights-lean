"""Count possible fixed images of diagonal scalar actions in a homogeneous fibre."""

import argparse
import json
from itertools import combinations, permutations, product


def two_supports():
    yield ()
    for rows in combinations(range(3),2):
        for cols in combinations(range(3),2):
            yield tuple(3*r+c for r,c in product(rows,cols))
    for match in permutations(range(3)):
        yield tuple(3*r+c for r,c in product(range(3),repeat=2) if c!=match[r])


def two_footprints(matrix):
    for support in two_supports():
        for labels in product(range(1,4),repeat=len(support)):
            values = [0]*9
            for i,label in zip(support,labels):
                values[i] = label
            if all(not sum((coeff%2)*(value%2) for coeff,value in zip(row,values))%2
                   and not sum((coeff%2)*(value//2) for coeff,value in zip(row,values))%2
                   for row in matrix):
                yield values


def permits_circulation(values):
    arcs = []
    for i, value in enumerate(values):
        if value:
            pair = (i//3,i%3+3)
            arcs.append(pair if value==1 else pair[::-1])
    for i,j in arcs:
        reached = {j}
        for _ in range(5):
            for a,b in arcs:
                if a in reached:
                    reached.add(b)
        if i not in reached:
            return False
    return True


def three_footprints(matrix):
    for values in product((-1,0,1),repeat=9):
        if all(sum(coeff*value for coeff,value in zip(row,values))%3==0 for row in matrix):
            if permits_circulation(values):
                yield values


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("matrix", nargs="?", type=json.loads,
                        default=[[1,-1,-1,0,0,0,0,0,0], [0,0,0,-1,1,-1,0,0,0], [0,0,0,0,0,0,-1,-1,1]])
    args = parser.parse_args()
    assert all(len(row)==9 and all(isinstance(a,int) for a in row) for row in args.matrix)
    full_two = sum(1 for _ in two_footprints([]))
    full_three = sum(1 for _ in three_footprints([]))
    assert full_two == 5104
    print("full image", full_two, full_three, 1)
    print("homogeneous fibre", sum(1 for _ in two_footprints(args.matrix)),
          sum(1 for _ in three_footprints(args.matrix)), 1)
