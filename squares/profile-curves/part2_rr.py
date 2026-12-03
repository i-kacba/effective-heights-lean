"""Check the 3-adic logarithms by one Riemann-Roch interpolation per point.

The polynomial A+yQ has a zero of order 2n at P and vanishes on a degree-five
auxiliary divisor. No Jacobian arithmetic or branch-field chart is used.
"""
from flint import fq_default_ctx, nmod_poly, nmod_mat
from itertools import product
from math import comb

MOD = 27
def poly(cs=()):
    return nmod_poly(list(cs), MOD)

def reduce3(f):
    return nmod_poly([int(c) for c in f], 3)

def lift(f):
    return poly(int(c) for c in f)

X = poly([0,1])
A = (5*X**2-2*X+1)*(X**4-12*X**3-26*X**2+52*X+1)
B = (X**2-2*X+5)*(X**4+52*X**3-26*X**2-12*X+1)
F = 2*B**2-A**2

def inverse(f,u):
    g,h,_ = reduce3(f).xgcd(reduce3(u))
    assert g == 1
    v = lift(h)
    for _ in range(2):
        v = (v*(2-f*v))%u
    return v

def auxiliary(f):
    for cs in product(range(3),repeat=5):
        u=poly([*cs,1])
        q=reduce3(u)
        if q.factor()[1] != [(q,1)]:
            continue
        b=lift(reduce3(f).pow_mod(61,q))
        if not b or reduce3(b*b-f)%q:
            continue
        for _ in range(2):
            b=(b-(b*b-f)*inverse(2*b,u))%u
        assert (b*b-f)%u==0
        return u,b
    raise AssertionError("degree-five divisor")

def power_series(f,value,terms):
    y=poly([value])
    k=1
    while k<terms:
        k=min(2*k,terms)
        y=((y+f*y.inverse_series_trunc(k))*14).truncate(k)
    assert (y*y-f).truncate(terms)==0
    return y

def interpolate(series,u,b,n):
    # Unknown Q has n coefficients. A is fixed by the low Taylor coefficients.
    # All but five conditions form a Toeplitz system over the field of three elements.
    coeffs=list(map(int,series))
    coeffs += [0]*(2*n-len(coeffs))
    rev=[c%3 for c in reversed(coeffs)]
    rows=[rev[2*n-1-k:2*n-1-k+n] for k in range(n+6,2*n)]
    tail=[[] for _ in range(5)]
    # For successive columns Q=t^j, update (t^j*y mod t^(n+6)) mod u.
    low=series.truncate(n+6)%u
    high=X.pow_mod(n+6,u)
    bj=b
    for j in range(n):
        r=(bj-low)%u
        for k in range(5):
            tail[k].append(int(r[k])%3)
        low=(X*low-coeffs[n+5-j]*high)%u
        bj=X*bj%u
    rows.extend(tail)
    mat=nmod_mat(rows,3)
    ker,dim=mat.nullspace()
    assert dim==1
    q=poly(int(ker[i,0]) for i in range(n))
    ix=next(i for i in range(n) if q[i])
    rows.append([int(j==ix) for j in range(n)])
    system=nmod_mat(rows,3)
    del rows,mat,ker
    for modulus in (3,9):
        val=q*series
        a=-val.truncate(n+6)
        remainder=(a+b*q)%u
        residual=[int(val[j]) for j in range(n+6,2*n)]+[int(remainder[j]) for j in range(5)]
        assert all(e%modulus==0 for e in residual)
        rhs=nmod_mat(n,1,[(-e//modulus)%3 for e in residual]+[0],3)
        sol=system.solve(rhs)
        q+=modulus*poly(int(sol[j,0]) for j in range(n))
    a=-(series*q).truncate(n+6)
    assert (a+series*q).truncate(2*n)==0 and (a+b*q)%u==0
    return a,q

def trace(v,u):
    return sum(int((v*X**i%u)[i]) for i in range(5))%MOD

def direct(t0,y0,n=1564):
    f=F.compose(X+t0)
    assert int(f[0])==y0*y0%MOD
    series=power_series(f,y0,2*n)
    u,b=auxiliary(f)
    a,q=interpolate(series,u,b,n)
    rem,r=divmod(a*a-f*q*q,X**(2*n)*u)
    assert not r and rem.degree()==5
    rem=rem*pow(int(rem[5]),-1,MOD)
    assert reduce3(rem)==reduce3(u)
    t=X
    for _ in range(2):
        t=(t-rem.compose_mod(t,u)*inverse(rem.derivative().compose_mod(t,u),u))%u
    delta=t-X
    assert not reduce3(delta)
    # Integrate through degree three. delta^3/3 contributes modulo 27.
    d3=poly(int(c)//3 for c in delta)
    z=X+t0
    c0=inverse(b,u)
    f1=f.derivative()
    c1=-f1*c0**3*14%u
    f2=poly(comb(j,2)*int(f[j]) for j in range(2,f.degree()+1))
    c2=(3*f1**2*c0**5*pow(8,-1,MOD)-f2*c0**3*14)%u
    ans=[]
    for k in range(5):
        m0=z**k
        m1=k*z**(k-1) if k else poly()
        m2=comb(k,2)*z**(k-2) if k>=2 else poly()
        val=(delta*m0*c0+14*delta**2*(m0*c1+m1*c0)+9*d3**3*(m0*c2+m1*c1+m2*c0))%u
        ans.append(trace(val,u))
    return ans

def order_at_three():
    # Newton sums from point counts, including both points at infinity.
    traces=[]
    for k in range(1,6):
        field=fq_default_ctx(3,k,"a")
        count=2
        for digits in product(range(3),repeat=k):
            x=field(list(digits))
            y=field(0)
            for c in reversed(list(F)):
                y=y*x+int(c)%3
            count+=1 if y==0 else 2 if y.is_square() else 0
        traces.append(3**k+1-count)
    coeff=[1]
    for k in range(1,6):
        value=-sum(coeff[k-j]*traces[j-1] for j in range(1,k+1))
        assert value%k==0
        coeff.append(value//k)
    return sum(coeff)+sum(3**j*coeff[5-j] for j in range(1,6))

if __name__=="__main__":
    from sympy import Matrix
    order=order_at_three()
    assert order==1564
    rows=[]
    for point,expected in zip([(0,7),(1,64),(4,23183),(-1,512)],
            [[12246,7908,3195,10332,18690],[7176,3195,2805,3381,18069],
             [17253,13206,1392,6873,13182],[2448,14040,15888,2937,7785]]):
        result=direct(*point,order)
        print(point,result,flush=True)
        assert result==[e%27 for e in expected]
        assert all(e%3==0 for e in result)
        rows.append([e//3 for e in result])
    m=Matrix(rows)
    minors=[(-1)**i*m[:,[j for j in range(5) if i!=j]].det()%9 for i in range(5)]
    assert minors==[6,6,6,3,6]
    print("order",order,"signed maximal minors of the normalized rows modulo 9",minors)

