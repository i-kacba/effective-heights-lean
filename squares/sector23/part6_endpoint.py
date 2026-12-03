"""Verify the CM valuation formula on actual multiples and homogeneous division forms."""
from math import gcd
from part4_extend import prime_list
from part6_local import forms


def vp(x,p):
    assert x
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k


def lift_root(x,p,k,f,derivative):
    for j in range(1,k):
        x=(x-f(x)*pow(derivative(x),-1,p**(j+1)))%p**(j+1)
    return x


def physical_x(n,d,m):
    P,Q=(1,0),(1,1)
    for digit in bin(n)[2:]:
        a,b=P
        c,e=Q
        mixed=((a*c+d*d*b*e)**2%m,(a*e-c*b)**2%m)
        u,v=P if digit=='0' else Q
        dbl=((u*u+d*d*v*v)**2%m,4*u*v*(u*u-d*d*v*v)%m)
        P,Q=(dbl,mixed) if digit=='0' else (mixed,dbl)
    return P[0]*pow(P[1],-1,m)%m


def verify():
    cases=0
    primes_seen=set()
    for p in prime_list(97):
        if p%4!=1 or p==5:
            continue
        m=p**6
        for r in range(p):
            if (r*r+1)%p:
                continue
            i=lift_root(r,p,6,lambda x:x*x+1,lambda x:2*x)
            for root in range(p):
                if (root*root-1-2*r)%p:
                    continue
                z=lift_root(root,p,6,lambda x:x*x-1-2*i,lambda x:2*x)
                for a in (1,3):
                    for sign in (-1,1):
                        for e in range(3):
                            # Fix the norm-five orientation and exact local CM depth.
                            v=(sign*i*a+p**e)%p**(e+1)
                            b=next(v+j*p**(e+1) for j in range(1,151)
                                   if (v+j*p**(e+1)-sign*2*a)%5==0
                                   and (v+j*p**(e+1))%2 and gcd(v+j*p**(e+1),a)==1)
                            if b%p==0:
                                continue
                            assert vp(b-sign*i*a,p)==e
                            for k in (1,2):
                                d=(z+p**k)%m
                                A,B=forms(a,d,1,m)
                                C,E=forms(b,d,1,m)
                                H=((C[1]*B)**2+(A[1]*E)**2)%m
                                xsum=(physical_x(a,d,m)+physical_x(b,d,m))%m
                                assert vp(d*d-1-2*i,p)==k
                                assert vp(H,p)==vp(xsum,p)==k+e
                                cases+=1
                                primes_seen.add(p)
    print('independent valuation comparisons',cases,'split primes',sorted(primes_seen))
    for p in (13,17,409):
        sq={t*t%p for t in range(p)}
        ds=[d for d in range(p) if ((d*d-1)**2+4)%p==0]
        assert not any(d in sq and (1+d)%p in sq and (1-d)%p in sq for d in ds)
        print('safe prime',p,'roots',ds)
    assert (143**2+1)//2==409*5**2 and (47**2+1)//2==5*13*17


if __name__=='__main__':
    verify()
