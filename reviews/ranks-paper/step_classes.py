"""Independently check the cutoff using the Monsky matrix and rational Mellin bounds.

All inequalities use integers or fractions. The repository table is read only after
the census and the derivative enclosures have been computed.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import isqrt
from pathlib import Path
import json

LIMIT = 1254
SCALE = 2**80


def prime_factors(n):
    factors = []
    p = 2
    while p*p <= n:
        while n%p == 0:
            factors.append(p)
            n //= p
        p = 3 if p==2 else p+2
    if n>1:
        factors.append(n)
    return factors


def binary_rank(rows):
    pivots = {}
    for value in rows:
        while value:
            column = value.bit_length()-1
            if column not in pivots:
                pivots[column] = value
                break
            value ^= pivots[column]
    return len(pivots)


def selmer(n,primes):
    # Rows are packed in binary. Form A with row sums zero; transpose the
    # already completed A (including its original diagonal) in the even case.
    p_list = [p for p in primes if p!=2]
    width = len(p_list)
    def symbol(a,p):
        assert a%p
        return int(pow(a,(p-1)//2,p)!=1)
    A = []
    for i,p in enumerate(p_list):
        off = sum(symbol(q,p)<<j for j,q in enumerate(p_list) if i!=j)
        A.append(off | ((off.bit_count()%2)<<i))
    rows = []
    for i,p in enumerate(p_list):
        two = symbol(2,p)<<i
        if n%2:
            left, right = A[i]^(symbol(-2,p)<<i), two
        else:
            trans = sum(((row>>i)&1)<<j for j,row in enumerate(A))
            left, right = trans^two, symbol(-1,p)<<i
        rows.extend((left|(right<<width), two|((A[i]^two)<<width)))
    return 2*width-binary_rank(rows)


def lower_rank(n,points):
    """Independence modulo 2 of displayed points together with full 2-torsion."""
    labels = [(-n*n,-n),(n,2*n*n)]  # (0,0) and (n,0), derivative in the zero slot
    for x,y in points:
        assert y*y==x*(x-n)*(x+n)
        labels.append((x,x-n))
    def sqclass(a):
        if a<0:
            yield -1
        counts = Counter(prime_factors(abs(a)))
        yield from (p for p,e in counts.items() if e%2)
    symbols = [set((slot,p) for slot,a in enumerate(pair) for p in sqclass(a)) for pair in labels]
    basis = sorted(set.union(*symbols))
    assert binary_rank([sum(1<<j for j,b in enumerate(basis) if b in s) for s in symbols])==len(points)+2


@cache
def base_trace(p):
    if p%4==3:
        return 0  # x and -x cancel in the character sum
    # Count F_p-points directly for the untwisted cubic, including zeros.
    roots = bytearray(p)
    for y in range(p):
        roots[y*y%p]+=1
    return p-sum(roots[(x*x*x-x)%p] for x in range(p))


def coefficients(n,M):
    factor = list(range(M+1))
    for p in range(2,isqrt(M)+1):
        if factor[p]==p:
            for k in range(p*p,M+1,p):
                if factor[k]==k:
                    factor[k]=p
    a = [0]*(M+1)
    a[1]=1
    for k in range(2,M+1):
        p=factor[k]
        if (2*n)%p==0:
            continue  # additive prime, Euler factor one
        ls = pow(n,(p-1)//2,p)
        trace = (1 if ls==1 else -1)*base_trace(p)
        other=k//p
        a[k]=trace*a[other]
        if other%p==0:
            a[k]-=p*a[other//p]
        assert abs(a[k])<=2*k
    return a


def ceil(q):
    return -(-q.numerator//q.denominator)


def upper_div(n,d):
    return -(-n//d)


def derivative(n):
    """Enclose 2 sum a_k/k * E1(alpha*k), alpha = 2*pi/sqrt(conductor).

    With h=16 and q=exp(-alpha/h), the integral for E1(alpha*k) is
    integral from h*k to infinity of q^t/t dt. Bound each width-one bin
    by its right and left endpoint. Integer powers are rounded outwards.
    """
    assert n%8 in (5,6,7)  # root number -1 for these congruent-number twists
    N=(32 if n%2 else 16)*n*n
    M=2*(isqrt(N)+1)
    a=coefficients(n,M)
    h=16
    den=isqrt(N*SCALE*SCALE)
    alpha_lo=2*F(314,100)*SCALE/(den+1)
    alpha_hi=2*F(22,7)*SCALE/den
    # 3.14 < pi < 22/7; for x >= 0, 1-x <= exp(-x) <= 1-x+x^2/2.
    xlo,xhi=alpha_lo/h,alpha_hi/h
    q_lo=int(SCALE*(1-xhi))
    q_hi=ceil(SCALE*(1-xlo+xlo**2/2))
    assert 0<q_lo<=q_hi<SCALE
    cut=h*(M+1)
    low=[SCALE]
    high=[SCALE]
    for j in range(cut):
        low.append(low[-1]*q_lo//SCALE)
        high.append(upper_div(high[-1]*q_hi,SCALE))
    # Integral tail after cut <= q^cut / [cut*(1-q)].
    int_lo=0
    int_hi=upper_div(high[cut]*SCALE,cut*(SCALE-q_hi))
    total_lo=total_hi=0
    for j in range(cut-1,h-1,-1):
        int_lo+=low[j+1]//(j+1)
        int_hi+=upper_div(high[j],j)
        if j%h==0:
            k=j//h
            left,right=sorted((2*a[k]*int_lo,2*a[k]*int_hi))
            total_lo+=left//k
            total_hi+=upper_div(right,k)
    # Hasse's bound on the local roots gives |a_k| <= tau(k)*sqrt(k) <= 2k.
    # E1(y) <= exp(-y)/y, so the remaining terms have a geometric majorant.
    tail=ceil(4*high[cut]/(alpha_lo*(M+1)*(1-F(high[h],SCALE))))
    return F(total_lo-tail,SCALE),F(total_hi+tail,SCALE)


def main():
    ranks={}
    for n in range(1,LIMIT+1):
        ps=prime_factors(n)
        if len(set(ps))==len(ps):
            ranks[n]=selmer(n,ps)
    exceptional=[n for n,nu in ranks.items() if n<LIMIT and nu>2]
    assert exceptional==[205,221,438,445,582,646,791,799,901,943,959,1158,1205]
    assert all(ranks[n]==3 for n in exceptional)
    print("squarefree n below 1254",len(ranks)-1,"Selmer upper bounds",dict(sorted(Counter(ranks[n] for n in ranks if n<LIMIT).items())))
    print("derivative intervals, rounded outwards to 1/100")
    bounds={}
    for n in exceptional:
        lo,hi=derivative(n)
        assert lo>0
        bounds[n]=(lo,hi)
        print(n, (lo*100).__floor__(), ceil(hi*100), "(units of 0.01)")
    assert [n for n in ranks if n<34 and ranks[n]>1]==[17]
    def ternary(a):
        return sum(x*x+2*y*y+a*z*z==17 for x in range(-4,5)
                   for y in range(-3,4) for z in range(-1,2))
    assert (ternary(8),ternary(32))==(16,4)  # Tunnell's necessary equality fails
    assert ranks[34]==2 and ranks[1254]==3
    lower_rank(34,[(-2,48),(-16,-120)])
    lower_rank(1254,[(-912,25992),(1650,43560),(-528,26136)])
    print("rank 2 at 34 and rank 3 at 1254; independent Kummer images modulo torsion")
    source=Path(__file__).resolve().parents[2]/"squares"/"classes"
    census={r["n"]:r for r in map(json.loads,(source/"ranks-5000.jsonl").read_text().splitlines()) if r["n"]<=LIMIT}
    assert set(ranks)==set(census) and all(census[n]["monsky"]==v for n,v in ranks.items())
    archived={r["n"]:r for r in map(json.loads,(source/"rank-one-derivatives.jsonl").read_text().splitlines())}
    for n,(lo,hi) in bounds.items():
        row=archived[n]
        assert lo<F(row["derivative_lower_times_1e9"],10**9)<=F(row["derivative_upper_times_1e9"],10**9)<hi
    print("all archived Selmer values through 1254 and all 13 derivative enclosures agree")


if __name__=="__main__":
    main()
