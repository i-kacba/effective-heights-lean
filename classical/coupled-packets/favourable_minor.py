"""Exact pair-determinant maximum for a generated planar lattice at h/mu < 97."""
from fractions import Fraction
from itertools import combinations, product


def interval(vector):
    a,b=vector
    c=97-a*a-b*b
    if not a*b:
        return (Fraction(-1,2),Fraction(1,2)) if c>0 else None
    endpoint=Fraction(c,2*a*b)
    if a*b>0:
        return Fraction(-1,2),min(Fraction(1,2),endpoint)
    return max(Fraction(-1,2),endpoint),Fraction(1,2)


if __name__=="__main__":
    # Gauss reduction gives s>=1, |t|<=1/2 for norm a^2+2tab+s b^2.
    # The smallest such expression for a fixed t uses s=1.
    points = [(a,b,ends) for a,b in product(range(-11,12),repeat=2) if a or b
              if (ends:=interval((a,b))) and ends[0]<ends[1]]
    best=max(abs(a*d-b*c) for (a,b,(l,r)),(c,d,(s,t)) in combinations(points,2)
             if max(l,s)<min(r,t))
    assert best==109
    assert 11*8+3*7==best
    metric=Fraction(-49,100)
    assert all(a*a+b*b+2*metric*a*b<97 for a,b in ((11,7),(-3,8)))
    print("Maximum pair determinant at h/mu < 97:",best)
