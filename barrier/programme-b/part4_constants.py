"""Reproduce the boxes, absolute counting constants and secant identities in Part IV."""
from fractions import Fraction as Q
from math import ceil, gcd, isqrt

HERMITE = (1, Q(4,3), 2, 4, 8, Q(64,3), 64, 256)


def box(rank, cap):
    power = HERMITE[rank-1] if rank<=8 else rank**rank
    return isqrt(int(power*Q(cap)**rank))


def poly_log2(K, c, b):
    # Smallest h with (1+c sqrt(K/(2b)))^K <= 2^(hK).
    target = Q(c*c*K,2*b)
    h = max(0,(int(target).bit_length()-1)//2)
    while (2**h-1)**2<target:
        h += 1
    return h


def gap_constant(eta, alpha):
    # Binary ceilings avoid logarithms even for the secondary class up to Z^3.
    k = next(i for i in range(1,1000) if alpha*(2**i-1)**2>=64)
    J = ceil(2*(6*alpha*k+18)/(eta-alpha))
    K = 8+4*(1<<J)
    h = poly_log2(K,8,(eta-alpha)/2)
    return k,J,h,K


def cell_constant(eta, j):
    spare = eta-Q(129+12*j,1<<j)
    return 12+64*poly_log2(64,49,spare)


def exp_lower(x):
    terms = [Q(1)]
    for j in range(1,41):
        terms.append(terms[-1]*x/j)
    return sum(terms)


def table(name, c, g, eta, cell_exp, total_power):
    alpha = 1/g
    k,J,h,K = gap_constant(eta,alpha)
    assert h*K+8>=cell_exp
    print(name, "gap k,J,h", k,J,h, "total constant 2^(9+%d*(8+2^(%d+2)))"%(h,J),
          "times Z^",total_power)
    for label,cap,dim in (("cell",339*c,8),("gap",9*g,11),("mixed",56*g,20)):
        print(label,"q bound",cap,"boxes",*[box(r,cap) for r in range(1,dim+1)])


def secant_check():
    # Q, [2]Q and [-3]Q of F_7 after uniformly clearing the denominators.
    from itertools import combinations
    from math import lcm
    def add(p,q):
        x,y=p
        u,v=q
        slope=3*x*x/(2*y) if p==q else (v-y)/(u-x)
        w=slope*slope-x-u
        return w,slope*(x-w)-y
    p=Q(84),Q(756)
    q=add(p,p)
    x,y=add(p,q)
    pts=[((v-252)/(6*u),(v+252)/(6*u)) for u,v in (p,q,(x,-y))]
    n=lcm(*(c.denominator for pt in pts for c in pt))
    (x,y),(u,v),(w,t)=pts=[(int(a*n),int(b*n)) for a,b in pts]
    assert all(b**3-a**3==7*n**3 for a,b in pts)
    D=gcd(u-x,v-y)
    r,s=(u-x)//D,(v-y)//D
    k=(x+u+w)//s**2
    assert k*s*s==x+u+w and k*r*r==y+v+t
    taus=[]
    for a,b in pts:
        tau=(3*a-k*s*s)//r
        assert (r*tau,s*tau)==(3*a-k*s*s,3*b-k*r*r)
        taus.append(tau)
    assert sum(taus)==0
    assert all(a*a+a*b+b*b==3*r*s*k*k for a,b in combinations(taus,2))
    print("secant",pts,"direction",(r,s),"k",k,"centered parameters",taus)


def main():
    assert exp_lower(Q(249,100)) > 12  # log(12) < 2.49
    assert (2*9*(Q(2965,10000)+Q(496,1000))+Q(635,1000))/Q(2965,10000) < 51
    assert 2+(2*Q(354,1000)+Q(635,1000))/Q(1489,10000) < 12
    assert 36*9*2**6*4 == 82944
    assert 8**2 > 4*Q(6,5)*11 and 3*(2**3-1)**2>=64
    assert Q(1)+Q(249,100)+3*Q(4467,10000)<11*Q(4467,10000)
    assert (Q(249,100)+3*Q(4467,10000)+Q(136,1000))/Q(4467,10000)<9
    assert (2*(Q(249,100)+9*Q(1489,10000))+Q(635,1000))/Q(1489,10000)<56
    assert 16**4*9*720 < 2**29 and 6*268 < 2**11
    for eta,j in [(Q(1,10),12),(Q(1,100),16)]:
        e=cell_constant(eta,j)
        print("cell exception exponent of 2",e)
        table("target",Q(2**j),2/eta,eta,e,eta)
    # Literal single cutoff. A missed cell word forces a second, smaller cutoff.
    for delta,log_bound,integer_bound,power in [
            (Q(1,10),Q(483,100),124,Q(45,100)),
            (Q(1,100),Q(597,100),390,Q(55,1000))]:
        a=Q(43,200)*delta
        assert Q(72,339)+Q(961,100)/4000<Q(43,200)
        assert Q(36*635,339000)+Q(954,100)<Q(961,100)
        assert a*(integer_bound-1)**2>=18**2 and exp_lower(log_bound)>integer_bound
        assert Q(101,109)+Q(4*100,256*69)<1
        K=4*(2**258+400)
        b=power-a*(1+4*log_bound)
        hc=poly_log2(K,49,b)
        e=max(ceil(54000/delta),12+hc*K)+1
        print("literal cell cutoff and h_c",a,hc)
        table("literal",1/delta,1/delta,2*delta,e,power)
    secant_check()


if __name__=="__main__":
    main()
