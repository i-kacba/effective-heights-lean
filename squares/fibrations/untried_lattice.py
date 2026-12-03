#!/usr/bin/env python3
"""Check the minimal bases and an exact two-axis size model."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


word = (2,3,5)
u = (1,1,-1)
v = (-3,2,0)
w = (-2,3,-1)


def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))


def test_bases():
    fits = lambda r: sum(a*b for a,b in zip(r,word))==0
    for radius in (2,3):
        vec = [r for r in product(range(-radius,radius+1),repeat=3) if fits(r)]
        observed = {frozenset((a,b)) for a,b in combinations(vec,2)
                    if cross(a,b) in (word,tuple(-x for x in word))}
        expected = set() if radius==2 else {
            frozenset((tuple(s*x for x in a),tuple(t*x for x in b)))
            for a,b in combinations((u,v,w),2) for s,t in product((-1,1),repeat=2)
        }
        assert observed == expected


def psd_size_model():
    heights = (F(17,20), F(17,20), F(61,172))
    H = F(71,860)
    D = F(49,25)
    S = F(2)
    KD = D/2-sum(1-z for z in heights)
    def gram2(i,j,k):
        return (word[k]**2*heights[k]-word[i]**2*heights[i]-word[j]**2*heights[j])/(word[i]*word[j])
    r12,r13,r23=gram2(0,1,2),gram2(0,2,1),gram2(1,2,0)
    k10,k4,k6=-(r13+r23)/2,(r12-r13)/2,(r12-r23)/2
    KS = k10+k4+k6
    assert min(k10,k4,k6)>0 and KS==F(209,215)
    assert H==KD+S/2-KS+1-D/2
    assert 25*H==heights[0]+heights[1]-r12
    assert 9*H==heights[0]+heights[2]+r13
    assert 4*H==heights[1]+heights[2]+r23
    assert sum(heights)>=2+KD
    c = heights[2]-H/4
    # In the (G,H) basis Q(x,y)=c*x^2+H*(y+x/2)^2.
    # Check every relevant vector, with no truncation near the phase bounds.
    height_cap = KD+2*KS
    assert 3**2*c>height_cap and H*6**2>height_cap
    for x,t in product(range(-2,3),range(-12,13)):
        # t=2y+x. Beyond the loop, |y+x/2|>6.
        if (t-x)%2:
            continue
        y = (t-x)//2
        if not (x or y):
            continue
        h = c*x*x+H*F(t,2)**2
        lower = KD
        if not x%2:
            if (y+3*x//2)%5==0:
                lower += 2*k10
            if (y-x//2)%2==0:
                lower += 2*k4
            if (y+x//2)%3==0:
                lower += 2*k6
        assert h>=lower,(x,y,h,lower)
    # Opposite Gram for any real phase masses summing to KD and real
    # correction in 2G of magnitude at most 1-D/2.
    h_op = 1-(1-KS)/3
    r_op = KD+1-D/2
    assert 3*h_op==2+KS
    assert h_op-r_op>0
    assert h_op>=KS and 2*(h_op-r_op)>=KS+2*KD
    assert all(x+h_op>1 for x in heights)


def gaussian_scaffold():
    a,b,c,d=2,1,3,2
    def fourth_parts(a,b):
        return abs(a**4-6*a*a*b*b+b**4),abs(4*a*b*(a*a-b*b))
    A,B=fourth_parts(a,b)
    C,D=fourth_parts(c,d)
    e=(a*a+b*b)*(c*c+d*d)
    delta=A*D
    sigma=B*C
    assert (delta,sigma,e)==(840,2856,65)
    diagonals=(sigma+delta,sigma-delta)
    assert all(gcd(e*e,z)==1 for z in diagonals)
    assert {e*e+s*z for z in diagonals for s in (-1,1)}=={23**2,47**2,79**2,89**2}
    assert [z//(n*n) for z,n in zip((delta,sigma,*diagonals),(2,2,4,12))]==[210,714,231,14]


if __name__=="__main__":
    test_bases()
    psd_size_model()
    gaussian_scaffold()
    print("minimum matrices, coupled size model, and Gaussian scaffold checked")
