"""Exact small-height certificate for the two rational cubic-twist models.

All comparisons after the pointwise correction bounds use integers or fractions.
"""
from fractions import Fraction as Q
from math import gcd, isqrt


def candidates(sign):
    for b in range(1,140):
        for a in range(-139,140):
            if gcd(a,b)!=1 or a in (0,-b,8*b,-4*b):
                continue
            sq = (a+b)*b if sign==1 else -3*(a+b)*b
            if sq>=0 and isqrt(sq)**2==sq:
                yield Q(a,b)


def dup(t):
    return t*(t-8)**3/(64*(t+1)**3)


def bounds(t):
    for _ in range(6):
        t = dup(t)
    bits = max(abs(t.numerator),t.denominator).bit_length()
    lower = ((bits-1)*Q(6931,10000)/6-Q(522,1000))/4096
    upper = (bits*Q(6932,10000)/6+Q(367,1000))/4096
    return bits,lower,upper


def main():
    # log 2 = 2 atanh(1/3). Bound the omitted tail by a geometric series.
    lo = 2*sum(Q(1,(2*k+1)*3**(2*k+1)) for k in range(5))
    hi = lo+2*Q(1,11*3**11)/(1-Q(1,9))
    assert Q(6931,10000)<lo<hi<Q(6932,10000)
    assert 7*lo+Q(22,267)>6*(Q(3,10)+Q(522,1000))  # log 139
    for sign,floor,below in [(1,Q(2965,10000),{Q(-16,25),Q(5,4),Q(80)}),
                             (-1,Q(1489,10000),{Q(-28)})]:
        cutoff = Q(3,10) if sign==1 else Q(3,20)
        vals = {t:bounds(t) for t in candidates(sign)}
        exceptional = {t for t,(_,lb,_) in vals.items() if lb<=cutoff}
        assert exceptional==below
        assert all(floor<vals[t][1]<vals[t][2]<cutoff for t in below)
        print("sign",sign,"candidates",len(vals),"minimum bits",min(v[0] for v in vals.values()),
              "other minimum bits",min(v[0] for t,v in vals.items() if t not in below),
              "surviving t",sorted(map(str,below)))


if __name__=="__main__":
    main()
