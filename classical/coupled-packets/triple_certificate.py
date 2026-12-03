"""A three-packet positive distinct specialization on the cross surface.

The third packet is the mixed conic on omitted row 1, with designated
slot 2 in zero-based indexing. The cross data are from cross_certificate.
"""
from fractions import Fraction
from cross_certificate import (add, cross_interval, interval, mul, physical,
                               power, root, sub)

LEFT=Fraction(305,1000)
RIGHT=Fraction(306,1000)

def third_constraint(j):
    values=cross_interval(interval(j))
    # Products of two retained roots for omitted row 1.
    a,b,c=[root(mul(values[0][i],values[2][i]),3) for i in range(3)]
    value=sub(add(add(power(a,2),mul(a,b)),power(b,2)),mul(c,add(a,b)))
    return value

if __name__=="__main__":
    assert physical(cross_interval((LEFT,RIGHT)))
    assert third_constraint(LEFT)[1]<0
    assert third_constraint(RIGHT)[0]>0
    print("positive distinct for all j in",LEFT,RIGHT)
    print("third relation has a real root in this interval")

def eliminant():
    from sympy import Poly, cancel, factor_list, symbols
    j=symbols("j")
    A,M,N=Fraction(343,27),Fraction(227691,15625),Fraction(125000,227691)
    ell3=j*(j+1-N)/(A-(M-1)*j)
    h=j+(M-1)*ell3
    z=ell3+N-j
    a=z*A*ell3/j
    b=h*ell3
    c=N*(j+1-N)
    norm=((a-b)**6-c**3*(a+b)**3+3*c*c*(a**4+7*a*a*b*b+b**4)
          -3*c*(a-b)**4*(a+b))
    numerator=Poly(cancel(norm).as_numer_denom()[0],j)
    factors=[f for f,e in factor_list(numerator)[1] if f.count_roots(LEFT,RIGHT)]
    assert len(factors)==1 and factors[0].degree()==5
    assert factors[0].count_roots(LEFT,RIGHT)==1
    return factors[0]

def rank_certificate(f):
    from sympy import primerange
    from pair_certificate import marks, pari, rank
    from cross_certificate import cross_mod
    coeffs=list(map(int,f.all_coeffs()))
    g=pari.Pol(coeffs)
    ell=7
    rows=[]
    torsion_prime=None
    for p in primerange(5,15000):
        if p%3!=2 or coeffs[0]%p==0:
            continue
        gp=g*pari.Mod(1,p)
        if gp.gcd(gp.deriv()).poldegree()>0:
            continue
        for jm in pari.polrootsmod(g,p):
            j=int(jm.lift())
            board=cross_mod(p,j)
            if board is None:
                continue
            D,P=marks(board,p)
            if not D:
                continue
            if (p+1)%ell:
                torsion_prime=torsion_prime or p
                continue
            E=pari.ellinit([0,pari.Mod(16*D,p)])
            projected=[E.ellmul(list(Q),(p+1)//ell) for Q in P]
            gen=next((Q for Q in projected if len(Q)>1),None)
            if gen is None:
                continue
            multiples=[E.ellmul(gen,i) for i in range(ell)]
            row=[multiples.index(Q) for Q in projected]
            if rank(rows+[row],ell)>len(rows):
                rows.append(row)
                print(p,j,row)
        if len(rows)>=6 and torsion_prime is not None:
            break
    assert len(rows)==6 and torsion_prime is not None
    print("rank 6, torsion control prime",torsion_prime)

if __name__=="__main__":
    f=eliminant()
    print("irreducible degree-five factor:",f.as_expr())
    rank_certificate(f)
