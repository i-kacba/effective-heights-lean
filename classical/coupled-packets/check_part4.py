"""Independent finite checks for the Part IV character and residue certificates."""
from ast import literal_eval
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
import sys

from part4_boundary import PACKETS, E1_TORSION, good_model, inspect
from part4_rectangles import violation
from real_log_screen import get_basis


def check_characters():
    # Solve the six signed packet sum equations by hand, using (a,b,c).
    chars = ((1,0,0),(-2,0,0),(0,1,0),(0,0,1),(0,-1,-1),
             (-1,-1,0),(-1,0,-1),(2,1,1))
    signed = {e*i: tuple(e*x for x in v)
              for i,v in enumerate(chars,1) for e in (-1,1)}
    chords = [(i,j,k) for i,j in combinations_with_replacement(sorted(signed),2)
              for k in signed if (i,j) != (-k,-k)
              and all(a+b+2*c==0 for a,b,c in zip(signed[i],signed[j],signed[k]))]
    assert set(chords) == {(-8,-5,1),(5,8,-1)}
    dependent = []
    for i, j, k in combinations(range(8), 3):
        if {i, j} == {0, 1}:
            continue
        a, b, c = (chars[h] for h in (i, j, k))
        determinant = sum(a[t]*(b[(t+1)%3]*c[(t+2)%3]-b[(t+2)%3]*c[(t+1)%3])
                          for t in range(3))
        if not determinant:
            dependent.append((i+1, j+1, k+1))
    assert dependent == [(1,3,6),(1,4,7),(1,5,8),(2,3,6),
                         (2,4,7),(2,5,8),(3,4,5),(6,7,8)]
    print("All 2,176 signed pairs-and-sums checked. The only proper character is ±(-8,-5,1).")


# All points of the exact order-six subgroup modulo 25. For the second
# model, doubling (24,1) gives (23,13) and adding (24,1) to that gives (22,0).
# The latter is the order-two point, and negation gives the last two.
LIFTS = {
    1: (None, (2,22), (0,24), (24,0), (0,1), (2,3)),
    2: (None, (24,1), (23,13), (22,0), (23,12), (24,24)),
}


def check_lifts():
    for b, t in LIFTS.items():
        P,Q,R = t[1:4]
        assert all((y*y-x**3-b) % 25 == 0 for x,y in t[1:])
        assert R[1] == 0
        for A,B,C in ((P,P,Q),(P,Q,R)):
            x,y = A
            z,w = B
            if A==B:
                s = 3*x*x*pow(2*y,-1,25) % 25
            else:
                s = (w-y)*pow(z-x,-1,25) % 25
            u = (s*s-x-z) % 25
            assert C==(u,(s*(x-u)-y)%25)
        # All 30 integral points are these lifts plus their five translations.
        expected = {(x,y) for x,y in product(range(25),repeat=2)
                    if (y*y-x**3-b)%25==0}
        assert expected=={((x+10*y*s)%25,(y+15*x*x*s)%25)
                          for x,y in t[1:] for s in range(5)}
        red, _, rows = good_model(5,b)
        assert red == [None if P is None else tuple(x%5 for x in P) for P in t]
        for triple in product(range(6),repeat=3):
            pts = [t[j] for j in triple]
            finite = [j for j in range(3) if pts[j] is not None]
            for s in product(range(5),repeat=3):
                ordinates = [(pts[j][1]+15*pts[j][0]**2*s[j])%25 for j in finite]
                if len(finite)==3:
                    a,c,d = ordinates
                    zero = (a*c+c*d+d*a+b)%25==0
                elif len(finite)==2:
                    zero = sum(ordinates)%25==0
                else:
                    zero = len(finite)==0
                data = rows(*triple)
                expected = data is not None and (data[0]+sum(a*v for a,v in zip(data[1],s)))%5==0
                assert zero == expected, (b,triple,s)
    print("Both p=5 lift tables matched direct arithmetic on all 54,000 translated triples.")


def check_cubic_ordinate():
    # Insert x(t)=t^-2-t^4+O(t^10), y(t)=-t^-3+t^3+O(t^9) into the chord.
    for x, y in ((2,3),(2,-3),(-1,0),(0,1),(0,-1)):
        for t in (5,10,15,20):
            u, v = Fraction(1,t*t)-t**4, Fraction(-1,t**3)+t**3
            slope = (v-y)/(u-x)
            out = slope*(2*x+u-slope*slope)-y
            expected = y+3*x*x*t+6*x*y*t*t+(4*y*y+6*x**3)*t**3
            difference = out-expected
            assert difference.denominator%5 and difference.numerator%625==0
    print("The cubic ordinate coefficient matches direct chord evaluation modulo 625.")
    valid = []
    for triple in combinations_with_replacement(range(6), 3):
        finite = [E1_TORSION[i][1] for i in triple if i]
        if len(finite)==3:
            a, b, c = finite
            zero = a*b+a*c+b*c+1 == 0
        elif len(finite)==2:
            zero = sum(finite)==0
        else:
            zero = not finite
        if zero:
            valid.append(triple)
    assert valid == [(0,0,0),(0,1,5),(0,2,4),(0,3,3),(1,2,4),(2,2,4),
                     (2,3,4),(2,4,4),(2,4,5)]


def direct_first_five(board):
    """Test the Part II criterion from its definitions, with no C++ screen code."""
    p = 5
    lines = PACKETS
    leading = list(product(range(p),repeat=2))[1:]
    def valid_small(u,m,s):
        for line in lines:
            abc = [board[i][0]*u[0]+board[i][1]*u[1] for i in line]
            v = [board[i][0]*s[0]+board[i][1]*s[1] for i in line]
            support = [i for i in range(3) if abc[i]%m]
            if not support:
                if sum(t**3 for t in v)%p:
                    return False
            elif len(support)==2 and sum(abc[i] for i in support)%m==0:
                if sum(v[i] for i in support)%p:
                    return False
            elif m==3 and len(support)==3 and len({t%3 for t in abc})==2:
                lonely = next(i for i in support if sum((a-abc[i])%3==0 for a in abc)==1)
                if v[lonely]%p:
                    return False
            else:
                return False
        return True
    for m in (1,2,3):
        if any(valid_small(u,m,s) for u in product(range(m),repeat=2) for s in leading):
            return True

    for b,t in LIFTS.items():
        ys = [None if P is None else P[1]%5 for P in t]
        for a,c in product(range(6),repeat=2):
            order = 6//gcd(6,a,c)
            if order<=2 or (order==3 and b==1):
                continue
            marks = [ys[(x*a+y*c)%6] for x,y in board]
            for l in lines:
                finite = [marks[i] for i in l if marks[i] is not None]
                if len(finite)==3:
                    y,z,w = finite
                    if (y*z+y*w+z*w+b)%p:
                        break
                elif len(finite)==2:
                    if sum(finite)%p:
                        break
                elif finite:
                    break
            else:
                return True
    return False


def check_ledger(stream, rectangle_keys):
    checked = 0
    actual = set()
    for line in stream:
        if not line.startswith("("):
            continue
        raw, stage = line.rstrip().split("\t")
        signed = literal_eval(raw)
        board = get_basis(signed)
        expected = stage!="inert:5"
        assert expected == direct_first_five(board)
        assert expected == bool(inspect(board,5,refine=False,second=False,chord=False)[0])
        pos = {(a+b)%3 + 3*((a-b)%3): signed[3*a+b]
               for a,b in product(range(3),repeat=2)}
        found = any(pos[a+3*c][0]-pos[b+3*c][0] == pos[a+3*d][0]-pos[b+3*d][0]
                    and pos[a+3*c][1]-pos[b+3*c][1] == pos[a+3*d][1]-pos[b+3*d][1]
                    for (a,b),(c,d) in product(combinations(range(3),2),repeat=2))
        assert found == (violation(signed) is not None)
        if found:
            actual.add(signed)
        checked += 1
    assert checked == 1134
    assert len(actual) == 170 and actual == rectangle_keys
    print("Direct p=5 test, lift engine and C++ first-failure ledger agree on 1,134 independent keys.")


if __name__ == "__main__":
    check_characters()
    check_lifts()
    check_cubic_ordinate()
    keys = {literal_eval(row) for row in Path(sys.argv[1]).read_text().splitlines()
            if row.startswith("(")}
    check_ledger(sys.stdin, keys)
