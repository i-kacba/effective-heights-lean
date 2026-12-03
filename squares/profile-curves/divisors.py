"""Mumford specialization of the three known divisor classes on the genus-two descent."""

from itertools import product

from cypari2 import Pari
from flint import nmod_poly
from sympy import primerange


def add(P, Q, F):
    u, v = P
    U, V = Q
    h, a, b = u.xgcd(U)
    g, w, z = h.xgcd(v+V)
    den = (u*U)//(g*g)
    num = ((w*a*u*V+w*b*U*v+z*(v*V+F))//g) % den
    while den.degree() > 2:
        den = (F-num*num)//den
        den *= pow(int(den.leading_coefficient()), -1, int(F.modulus()))
        num = (-num) % den
    assert (F-num*num) % den == 0
    return den, num


def mul(k, P, F, O):
    value = O
    while k:
        if k & 1:
            value = add(value, P, F)
        P = add(P, P, F)
        k //= 2
    return value


def local(p, a, check=False):
    x = nmod_poly([0,1],p)
    A = (5*x*x-2*x+1)*(x**4-12*x**3-26*x*x+52*x+1)
    B = (x*x-2*x+5)*(x**4+52*x**3-26*x*x-12*x+1)
    h = (A+a*B)*pow(a+1, -1, p)
    q = Pari()
    q.default("nbthreads", 1)
    hpari = q.Polrev([int(c) for c in h])*q.Mod(1, p)
    if h.degree() != 6 or h.gcd(h.derivative()).degree() > 0:
        return
    chi = q.hyperellcharpoly(hpari)
    order = int(chi(1))
    # Place a rational branch at infinity to use an odd degree Mumford model.
    roots = [r for r in range(p) if h(r) == 0 and r not in (0, 1, 4)]
    if not roots or order % 3 or order % 9 == 0:
        return
    r = roots[0]
    F = sum(int(h[i])*(r*x+1)**i*x**(6-i) for i in range(7))
    assert F.degree() == 5
    O = (x**0, 0*x)
    values = []
    for t, y in ((0,1-2*a),(1,8),(4,235-198*a)):
        u = pow((t-r)%p, -1, p)
        v = (y*u**3)%p
        assert F(u) == v*v%p
        P = (x-u, 0*x+v)
        value = mul(2*(order//3), P, F, O)
        if check:
            direct = O
            for _ in range(2*(order//3)):
                direct = add_one(direct, u, v, F)
            assert direct == value
        values.append(value)
    base = next((P for P in values if P != O), None)
    if base is None:
        return
    assert mul(3, base, F, O) == O
    table = [O, base, add(base, base, F)]
    return [table.index(P) for P in values], order, r



def add_one(D, t, y, F):
    # Independent one-point algorithm: impose the point on the interpolating
    # ordinate, including its extra jet if the divisor already contains it.
    u,v = D
    p = int(F.modulus())
    x = nmod_poly([0,1],p)
    if u(t) == 0 and (int(v(t))+y)%p == 0:
        u = u//(x-t)
        return u, v%u
    if u(t):
        h = (y-int(v(t)))*pow(int(u(t)),-1,p)
    else:
        quotient = (F-v*v)//u
        h = int(quotient(t))*pow(2*y,-1,p)
    v = v+h*u
    u = u*(x-t)
    if u.degree() > 2:
        u = (F-v*v)//u
        u *= pow(int(u.leading_coefficient()), -1, p)
        v = -v
    return u, v%u


def point_count(p,a):
    # For F_{p^2}=F_p(sqrt(n)), the quadratic character is the character
    # of the norm in F_p. Include both projective points at infinity over F_{p^2}.
    x = nmod_poly([0,1],p)
    A = (5*x*x-2*x+1)*(x**4-12*x**3-26*x*x+52*x+1)
    B = (x*x-2*x+5)*(x**4+52*x**3-26*x*x-12*x+1)
    h = (A+a*B)*pow(a+1,-1,p)
    def chi(v):
        return 0 if v%p==0 else 1 if pow(v%p,(p-1)//2,p)==1 else -1
    n = next(i for i in range(2,p) if chi(i)==-1)
    N = p+1+chi(int(h.leading_coefficient()))+sum(chi(int(h(t))) for t in range(p))
    N2 = p*p+2
    for s,t in product(range(p),repeat=2):
        u,v = 0,0
        for c in reversed(list(h)):
            u,v = (s*u+n*t*v+int(c))%p,(s*v+t*u)%p
        N2 += chi(u*u-n*v*v)
    return (N*N+N2)//2-p


def main():
    span = {(0,0,0)}
    for p in primerange(7, 400):
        for a in range(p):
            if a*a % p != 2:
                continue
            result = local(p, a)
            if result is None:
                continue
            row, order, r = result
            if tuple(row) in span:
                continue
            assert order == point_count(p,a)
            assert local(p,a,check=True) == result
            span = {tuple((b+k*c)%3 for b,c in zip(v,row)) for v in span for k in range(3)}
            print("prime, sqrt(2), group order, branch, character", p,a,order,r,row,flush=True)
            if len(span) == 27:
                assert point_count(7,4) == 55
                return
    raise AssertionError("specializations did not separate the three classes")


if __name__ == "__main__":
    main()

