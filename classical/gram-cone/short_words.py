"""Short simultaneous modular relations. Proposal by LLL, proof by integer checks."""
from csv import reader
from math import floor
from pathlib import Path
from common_kernel import GRID, PAIRS, centered, projected_row

ELL = 1000003
PRIMES = (54000161, 84000251)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def relation_basis(a,b):
    i,j = next((i,j) for i,j in PAIRS if (a[i]*b[j]-a[j]*b[i])%ELL)
    inv = pow(a[i]*b[j]-a[j]*b[i],-1,ELL)
    words = []
    for k in range(9):
        w = [0]*9
        if k in (i,j):
            w[k] = ELL
        else:
            w[k] = 1
            w[i] = centered((a[j]*b[k]-a[k]*b[j])*inv,ELL)
            w[j] = centered((a[k]*b[i]-a[i]*b[k])*inv,ELL)
        words.append(w)
    return words


def lll(words):
    # Floating Gram-Schmidt only suggests swaps and integer row additions.
    # The verifier below checks the final witnesses without floating arithmetic.
    n = len(words)
    coeff = [[0.0]*n for _ in words]
    ortho = []
    norm = []
    for i,w in enumerate(words):
        v = list(map(float,w))
        for j in range(i):
            t = dot(v,ortho[j])/norm[j]
            coeff[i][j] = t
            v = [x-t*y for x,y in zip(v,ortho[j])]
        ortho.append(v)
        norm.append(dot(v,v))
    k=1
    while k<n:
        for j in reversed(range(k)):
            q = floor(coeff[k][j]+0.5)
            if q:
                words[k] = [x-q*y for x,y in zip(words[k],words[j])]
                for i in range(j):
                    coeff[k][i] -= q*coeff[j][i]
                coeff[k][j] -= q
        u = coeff[k][k-1]
        if norm[k] >= (0.75-u*u)*norm[k-1]:
            k += 1
            continue
        words[k], words[k-1] = words[k-1], words[k]
        for j in range(k-1):
            coeff[k][j],coeff[k-1][j] = coeff[k-1][j],coeff[k][j]
        old = norm[k-1]
        new = norm[k]+u*u*old
        coeff[k][k-1] = u*old/new
        norm[k] *= old/new
        norm[k-1] = new
        for i in range(k+1,n):
            x = coeff[i][k]
            coeff[i][k] = coeff[i][k-1]-u*x
            coeff[i][k-1] = x+coeff[k][k-1]*coeff[i][k]
        k = max(1,k-1)
    return words


def length(w):
    return sum(map(abs,w))


def verify(rows, words):
    a,b = rows
    assert a and b and any((a[i]*b[j]-a[j]*b[i])%ELL for i,j in PAIRS)
    assert len(words) in (8,9) and all(len(w)==9 for w in words)
    pivots = {}
    for w in words:
        assert dot(a,w)%ELL==dot(b,w)%ELL==0
        mask = sum((x%2)<<i for i,x in enumerate(w))
        while mask and mask.bit_length() in pivots:
            mask ^= pivots[mask.bit_length()]
        assert mask, "words not certified independent modulo two"
        pivots[mask.bit_length()] = mask
    return max(map(length,words))


def certificate(grid):
    rows = [projected_row(grid,p,ELL) for p in PRIMES]
    words = sorted(lll(relation_basis(*rows)), key=length)
    verify(rows,words)
    bound = verify(rows,words[:8])
    return rows, words, bound


if __name__ == "__main__":
    import argparse
    import json
    import sys
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--emit", action="store_true", help="write one JSON word matrix per archive row")
    options.add_argument("--verify", action="store_true", help="verify the JSON matrices on stdin without LLL")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[2]/"barrier/programme-a/archive.csv"
    with path.open() as stream:
        boards = [tuple(map(int,row[1:])) for row in reader(stream)]
    assert len(boards)==227
    bounds = []
    ninth = 0
    for board in boards:
        if args.verify:
            rows = [projected_row(board,p,ELL) for p in PRIMES]
            words = json.loads(input())
            assert len(words)==9 and all(type(x) is int for w in words for x in w)
            verify(rows,words)
            bound = verify(rows,words[:8])
        else:
            rows,words,bound = certificate(board)
        bounds.append(bound)
        ninth = max(ninth,max(map(length,words)))
        if args.emit:
            print(json.dumps(words,separators=(",",":")))
    if args.verify:
        assert not sys.stdin.read().strip(), "unused certificates"
    assert max(bounds)<=87 and ninth<=121
    assert ELL**2 > 132118641*87**2 and ELL**4 > 2*121**6*5421**3
    if not args.emit:
        rows,words,n = certificate(GRID) if not args.verify else (None,None,None)
        if words is not None:
            print("sample rows",rows)
            print("sample nine words",words)
            print("sample maximum length of the first eight",n)
        print("maximum ninth word length",ninth)
        print("archive",len(bounds),"maximum word lengths",min(bounds),max(bounds))
