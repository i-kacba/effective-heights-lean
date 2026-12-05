"""Direct rational chord arithmetic on integer square progressions and partial boards."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod

LIMIT = 65000


@cache
def factors(n):
    n = abs(n)
    out = {}
    p = 2
    while p*p <= n:
        if n%p == 0:
            e = 0
            while n%p == 0:
                n //= p
                e += 1
            out[p] = e
        p = 3 if p == 2 else p+2
    if n > 1:
        out[n] = 1
    return out


def vp(x,p):
    x = F(x)
    if not x:
        return float("inf")
    def power(t):
        k = 0
        while t%p == 0:
            t //= p
            k += 1
        return k
    return power(x.numerator)-power(x.denominator)


def add(d,P,Q):
    if P is None or Q is None:
        return P if Q is None else Q
    x,y = P
    u,v = Q
    if x == u:
        if y == -v:
            return None
        slope = F(3*x*x-d*d,2*y)
    else:
        slope = F(y-v,x-u)
    w = slope*slope-x-u
    result = (w,slope*(x-w)-y)
    assert result[1]**2 == w**3-d*d*w
    return result


def negate(P):
    return (P[0],-P[1]) if P else None


def multiple(d,k,P):
    R=None
    while k:
        if k%2:
            R=add(d,R,P)
        k//=2
        if k:
            P=add(d,P,P)
    return R


def half_and_mark(d,line):
    a,b,c = line
    assert b*b-a*a == c*c-b*b == d
    u = (a+b)*(b+c)
    P = (b*b, a*b*c)
    assert add(d,(u,u*(a+c)),(u,u*(a+c))) in (P,negate(P))
    return P


def height_window(d,P,steps=2):
    """Integer bounds for exp(2*4^steps*hhat(P)), from the monotone windows."""
    x = F(P[0],d)
    a, b = x.as_integer_ratio()
    assert a > b > 0 and a%2 and not b%2
    a0,b0 = a,b
    for _ in range(steps):
        A, B = (a*a+b*b)**2, 4*a*b*(a*a-b*b)
        assert a**4 < A < A+B < (a+b)**4 and gcd(A,B)==1
        a,b = A,B
        P = add(d,P,P)
        assert F(a,b) == F(P[0],d)
    assert a0**(4**steps) < a < a+b < (a0+b0)**(4**steps)
    n = prod(p for p,v in factors(d).items() if v%2)
    bn = 4*n*(6//gcd(6,n))**2
    assert a*a >= (bn**2+(bn+1)**2)**(4**steps)
    return a,a+b


def cusp(d,p,P,Q):
    def coords(T):
        if T is None:
            return 0,0
        return F(T[0],T[1]), F(1,T[1])
    t1,w1 = coords(P)
    t2,w2 = coords(Q)
    if min(vp(k,p) for k in (t1,w1,t2,w2)) < 0:
        return False
    R = add(d,P,Q)
    t,w = coords(R)
    assert vp(w,p) >= 0 and vp(t,p)>=0
    assert vp(t-t1-t2,p) >= 2*vp(d,p)+(p==2)
    if R and vp(t,p)>0:
        assert vp(R[0],p)==-2*vp(t,p)
    return True


def test_pair(d,line1,line2,counts,cases):
    P,Q = (half_and_mark(d,l) for l in (line1,line2))
    plus,minus = add(d,P,Q),add(d,P,negate(Q))
    xp,xm = F(plus[0],d),F(minus[0],d)
    u,w = F(P[0],d), F(Q[0],d)
    b = (u+w)*(u*w-1)
    c = F(2*P[1]*Q[1],d**3)
    assert b > c > 0 and b*b-c*c==(u-w)**2*(u*w+1)**2
    assert xp==(b-c)/(u-w)**2 and xm==(b+c)/(u-w)**2
    assert min(xp,xm)>1 and xm/xp < (2*(u+w)/abs(u-w))**2
    ph,qh,sh,dh=(height_window(d,R) for R in (P,Q,plus,minus))
    # Check compatibility of independently enclosed heights in the parallelogram.
    assert max(sh[0]*dh[0], (ph[0]*qh[0])**2) < min(sh[1]*dh[1], (ph[1]*qh[1])**2)
    for k,l in ((1,1),(2,1),(1,3),(3,2)):
        R=add(d,multiple(d,k,P),multiple(d,l,Q))
        residue=F(-2*R[0],R[1]) if R else F(0)
        assert vp(residue-2*(k+l),2)>=2
        counts["dyadic parity"]+=1
    for p in factors(d):
        for A,B in ((P,Q),(P,P),(None,Q),(P,negate(P)),(P,negate(Q))):
            if cusp(d,p,A,B):
                counts["cusp"] += 1
    gap = Q[0]-P[0]
    for p,s0 in factors(gap).items():
        if p>13 or P[1]%p==0 or (p==2 and s0<3):
            continue
        align_mod=4 if p==2 else p
        aligned=Q if (Q[1]-P[1])%align_mod==0 else negate(Q)
        T=add(d,aligned,negate(P))
        z=F(-T[0],T[1])
        depth=s0-(p==2)
        assert vp(z,p)==depth
        assert vp(z-F(gap,2*P[1]),p)>=2*s0-3*(p==2)
        for n in (p,2,3):
            V=multiple(d,n,T)
            zn=F(-V[0],V[1])
            assert vp(zn-n*z,p)>=3*depth and vp(zn,p)==depth+vp(n,p)
        counts["aligned secants and formal multiples"]+=1
    for i,j in ((0,1),(-1,0),(-1,1)):
        if gap%(j-i):
            continue
        s = gap//(j-i)
        m = P[0]-i*s
        if s%8 or m%2==0:
            continue
        contents = [gcd(m+k*d,s) for k in (-1,0,1)]
        assert all(gcd(a,b)==1 for a,b in combinations(contents,2))
        primes = factors(d).keys() | factors(s).keys() | {2}
        for X in (xp,xm):
            den = X.denominator
            for p in primes:
                while den%p==0:
                    den //= p
            assert den==1  # every possible non-zero local contribution was inspected
        for p in primes|{17,23}:
            a = max(-vp(xp,p),0)
            b = max(-vp(xm,p),0)
            v = vp(s,p)
            common = v-max(vp(g,p) for g in contents)
            target = common if p!=2 else v-2+vp(i-j,2)
            assert abs(a-b) == 2*target
            if p==2:
                label = "dyadic"
            elif d%p==0 and s%p==0:
                label = "a"
            elif d%p==0:
                v0=max(vp(P[0],p),vp(Q[0],p))
                label = "b1" if v0==0 else "b2" if v0<vp(d,p) else "b3"
            elif s%p==0:
                v0=max(vp(m+k*d,p) for k in (-1,0,1))
                label = "c1" if v0==0 else "c2" if v0<v else "c3"
            else:
                label = "d"
            cases[label]+=1
        if m > d+s:
            # 4*pairing = height(plus)-height(minus); test the intermediate cap
            # by positive rational powers, enclosing both heights by two duplications.
            a,A=sh
            b,B=dh
            ratio = max(F(A,b),F(B,a))
            assert ratio**3 < (2*F(2*m+s,prod(contents))**3)**32
            counts["real/finite pairing bound"]+=1
        counts["labelled"]+=1
    counts["pairs"]+=1


def main():
    lines=defaultdict(list)
    reps=Counter()
    for r in range(2,isqrt(LIMIT)+1):
        for s in range(1,r):
            if (r-s)%2==0 or gcd(r,s)>1:
                continue
            h=r*r+s*s
            x,y=sorted((r*r-s*s,2*r*s),reverse=True)
            for k in range(1,LIMIT//h+1):
                line=(k*(x-y),k*h,k*(x+y))
                d=2*k*k*x*y
                assert d*d >= 4*(k*h-1)**2*(2*k*h-1) > (k*h)**3
                reps[k*h]+=1
                lines[d].append(line)
                if gcd(line[0]*line[1]*line[2],6)==1:
                    chi = lambda z: 1 if z%12 in (1,11) else -1
                    assert chi(prod(line)) == chi(k)
    for h in range(1,LIMIT+1):
        expected=(prod(2*a+1 for p,a in factors(h).items() if p%4==1)-1)//2
        assert reps[h]==expected
    assert min(h for h in reps if reps[h]>=4)==65
    pairs=set()
    for d, group in lines.items():
        for l,r in combinations(sorted(group,key=lambda l:l[1]),2):
            if gcd(l[1],r[1])==1 and l[1]*r[1]%2:
                pairs.add((d,l,r))
    # Check the displayed layout, all eight sums, both exceptional nonsquares.
    m,s,d=425**2,-41496,138600
    layout=((m+s,m-s-d,m+d),(m-s+d,m,m+s-d),(m-d,m+s+d,m-s))
    assert layout==((373**2,289**2,565**2),(360721,425**2,23**2),(205**2,527**2,222121))
    assert all(sum(row)==3*m for row in (*layout,*zip(*layout),
               [layout[i][i] for i in range(3)],[layout[i][2-i] for i in range(3)]))
    assert sum(isqrt(x)**2==x for row in layout for x in row)==7
    assert (138600,(23,373,527),(205,425,565)) in pairs
    assert (840,(1,29,41),(23,37,47)) in pairs
    counts,cases=Counter(),Counter()
    for d,l,r in sorted(pairs):
        test_pair(d,l,r,counts,cases)
    print("centre roots checked",LIMIT,"progressions",sum(reps.values()))
    print("Bremner and the two Parker progressions included")
    print("checks",dict(sorted(counts.items())))
    print("prime incidences by case",dict(sorted(cases.items())))


if __name__=="__main__":
    main()
