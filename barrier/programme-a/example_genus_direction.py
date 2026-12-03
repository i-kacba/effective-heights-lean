"""Find an integer direction whose homogeneous fibre has only the origin footprint."""

import argparse
from random import Random

from scalar_footprints import three_footprints, two_footprints


def accepts(matrix, words2, words3):
    masks = [sum((a%2)<<i for i,a in enumerate(row)) for row in matrix]
    if any(all(not ((lo&mask).bit_count()%2 or (hi&mask).bit_count()%2) for mask in masks)
           for lo,hi in words2):
        return False
    return not any(all(sum(a*b for a,b in zip(row,word))%3==0 for row in matrix) for word in words3)


def search():
    rng = Random(23)
    words2 = []
    for word in two_footprints([]):
        if any(word):
            words2.append((sum((a%2)<<i for i,a in enumerate(word)),
                           sum((a//2)<<i for i,a in enumerate(word))))
    words3 = [word for word in three_footprints([]) if any(word)]
    for _ in range(5000):
        A = [[rng.randrange(-3,3) for _ in range(4)] for _ in range(5)]
        R = [[int(i==j) for j in range(5)]+row for i,row in enumerate(A)]
        if accepts(R,words2,words3):
            assert sum(1 for _ in two_footprints(R))==1
            assert sum(1 for _ in three_footprints(R))==1
            return R
    raise SystemExit("No example in the given search")


def emit(R):
    variables = [f"t{i+1}" for i in range(4)]
    tangent = ["("+"+".join(f"({-a})*{v}" for a,v in zip(row[5:],variables) if a)+")" for row in R]
    tangent += variables
    equations = ["+".join(f"{tangent[3*r+c]}^3" for c in range(3)) for r in range(3)]
    equations += ["+".join(f"{tangent[3*r+c]}^3" for r in range(3)) for c in range(2)]
    print("// R =",R)
    for p in (101,107,109):
        print(f"ring R{p}={p},({','.join(variables)}),dp;")
        print(f"ideal I={','.join(equations)}; ideal J=std(I);")
        print(f'"origin cone modulo {p}, affine dimension",dim(J);')
    print("quit;")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular-input",action="store_true")
    args = parser.parse_args()
    R = search()
    if args.singular_input:
        emit(R)
    else:
        print("homogeneous relation basis",R)
        print("order 2, order 3 and order 6 footprints",1,1,1)
