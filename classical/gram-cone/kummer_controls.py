"""Exact saturation at one large prime, including a repeated-value rational grid."""
from collections import Counter
from csv import reader
from itertools import count
from pathlib import Path
from common_kernel import PAIRS, elementary, prime, projected_row

ELL = 1000003


def admissible_primes():
    for k in count(6,6):
        p = k*ELL-1
        if k%ELL and prime(p):
            yield p


def small_good_prime(grid):
    values = [n**3 if n>0 else -n for n in grid]
    P = [values[3*i]-values[0] for i in range(3)]
    Q = [-values[j] for j in range(3)]
    s,t,u = [a-b for a,b in zip(elementary(P),elementary(Q))]
    D = t*t-4*s*u
    for p in (5,11,17,23,29,41,47,53,59,71,83,89,101):
        if D%p and all(v%p for v in values):
            assert p+1<ELL and prime(p) and p%3==2
            return p
    raise AssertionError("no small-prime torsion certificate")


def append_independent(basis,g):
    v = list(g)
    for i,b in sorted(basis.items()):
        factor = v[i]
        v = [(x-factor*y)%ELL for x,y in zip(v,b)]
    pivot = next((i for i,n in enumerate(v) if n),None)
    if pivot is None:
        return False
    inv = pow(v[pivot],-1,ELL)
    basis[pivot] = [n*inv%ELL for n in v]
    return True


def repeated_grid():
    grid = (14,14,14,7,7,7,6,6,6)
    ps = admissible_primes()
    a,b = [projected_row(grid,next(ps),ELL) for _ in range(2)]
    assert all(v[0]==v[1]==v[2] and v[3]==v[4]==v[5] and
               v[6]==v[7]==v[8] and (v[0]+v[3]-v[6])%ELL==0 for v in (a,b))
    assert any((a[i]*b[j]-a[j]*b[i])%ELL for i,j in PAIRS)
    # Check the exact group law P_a + P_b = P_c on the primitive packet,
    # including the sign of the sum's ordinate.
    from fractions import Fraction
    x = (4*6*7,4*3*7,4*3*6)
    y = tuple(4*(2*n**3-sum(k**3 for k in (3,6,7))) for n in (3,6,7))
    slope = Fraction(y[1]-y[0],x[1]-x[0])
    assert slope**2-x[0]-x[1]==x[2] and slope*(x[0]-x[2])-y[0]==y[2]
    D=(3**3-6**3-7**3)**2-4*(6*7)**3
    assert D == -13328 == -2**4 * 7**2 * 17
    print("rational repeated grid", "D",D,"rows",a,b)


def distinct_marking():
    from fractions import Fraction
    A=(Fraction(168),Fraction(-2128))
    B=(Fraction(84),Fraction(-616))
    constant=-213248
    def add(P,Q):
        x,y=P
        u,v=Q
        if x==u:
            assert y==v and y!=0
            slope=3*x*x/(2*y)
        else:
            slope=(v-y)/(u-x)
        z=slope*slope-x-u
        return z,slope*(x-z)-y
    S=add(A,B)
    doubleA,doubleB=add(A,A),add(B,B)
    marks=[A,B,S,add((A[0],-A[1]),B),add(doubleA,B),add(A,doubleB),doubleA,doubleB,add(S,S)]
    assert len({x for x,y in marks})==9
    bits=[]
    for x,y in marks:
        assert x>0 and y*y==x**3+constant
        t=x**3/constant
        bits.append(max(abs(t.numerator),t.denominator).bit_length())
    assert max(bits)==46
    print("nine distinct auxiliary points, t-heights in bits",bits)


def archive():
    path = Path(__file__).resolve().parents[2]/"barrier/programme-a/archive.csv"
    with path.open() as stream:
        boards = [tuple(map(int,row[1:])) for row in reader(stream)]
    assert len(boards)==227
    charts = Counter()
    torsion = Counter()
    for grid in boards:
        torsion[small_good_prime(grid)] += 1
        basis = {}
        used = []
        for p in admissible_primes():
            g = projected_row(grid,p,ELL)
            if g is not None and append_independent(basis,g):
                used.append(p)
            if len(used)==9:
                break
        assert set(basis)==set(range(9))
        charts[tuple(used)] += 1
    expected=(54000161,84000251,90000269,126000377,150000449,228000683,246000737,258000773,276000827)
    assert charts == {expected:227}
    print("degree-one good primes excluding torsion", sorted(torsion.items()))
    print("nine-row saturation certificates", sorted(charts.items()))


if __name__=="__main__":
    repeated_grid()
    distinct_marking()
    archive()

