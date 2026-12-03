"""Finite layer counts and rational upper certificates for the rank-two cap."""
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def finite_layers():
    lines = [frozenset(3*i+p[i] for i in range(3)) for p in permutations(range(3))]
    sets = [frozenset(i for i in range(9) if (m>>i)&1) for m in range(1,511)]
    layers = [s for s in sets if all(len(s&t)!=2 for t in lines)]
    chain = {}
    pairs = set()
    for s in sorted(layers,key=len):
        chain[s] = 1+max((v for t,v in chain.items() if t<s),default=0)
        edges = sorted(tuple(sorted(t-s)) for t in lines if len(t&s)==1)
        pairs.update(combinations(edges,2))
    ans = len(layers),max(chain.values()),len(pairs)
    assert ans == (48,3,99)
    return ans


def exp_lower(q):
    return sum((q**i/Fraction(factorial(i)) for i in range(100)),Fraction(0))


def fixed_point():
    h=40000
    # Positive Taylor terms certify these upper bounds on natural logarithms.
    log_u=Fraction(737,50)
    log_real=Fraction(92,5)
    assert exp_lower(log_u) > 1+Fraction(125,2)*h
    assert exp_lower(log_real) > 12*(1+188*h)
    for p,l in [(2,1),(3,Fraction(11,10)),(5,Fraction(17,10)),(7,2)]:
        assert exp_lower(l) > p
    finite_small=6*(1+Fraction(11,20)+Fraction(17,40)+Fraction(1,3))
    cap=2673*log_u+6*Fraction(11,10)+finite_small+16*(log_real+2)+6
    assert cap < h and Fraction(2673+16,h)<1
    big = 9776779
    assert exp_lower(Fraction(203,10)) > 1+Fraction(125,2)*big
    assert exp_lower(Fraction(239,10)) > 12*(1+188*big)
    at_big = 2673*Fraction(203,10)+6*Fraction(11,10)+finite_small+16*(Fraction(239,10)+2)+6
    assert (big-at_big)/2 > 4861000
    return cap


if __name__=="__main__":
    print("nontrivial layers, longest chain, possible edge pairs",finite_layers())
    print("rational upper bound F(40000)",fixed_point())

