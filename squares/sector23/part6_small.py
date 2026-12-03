"""Independent low-place checks, including the two new norm-500 exclusions."""
from fractions import Fraction
from math import gcd,isqrt,prod
from part3_discs import entries,residue_charts
from part4_extend import prime_list
from part6_local import PAIRS,forms,power_discs
from part6_endpoint import physical_x


def seven_boundary(a,b):
    S={0,1,2,4}
    return (2*b*b-a*a)%7 in S and all((a+r*b)*(-1)**(b//2)*(1+r)%7 in S for r in (3,-3))


def seven(a,b,reverse):
    if reverse:
        a,b=b,a
    if not seven_boundary(a,b):
        return False
    D=2*b*b-a*a
    v=0
    while D%7==0:
        D//=7
        v+=1
    return v%2==0 and (reverse or D%7 in (1,2,4))


def check_seven():
    for pair,k in [((289,319),3),((359,449),2)]:
        a,b=pair
        assert not list(power_discs(a,b,7,k))
        assert not any(seven(a,b,r) for r in (0,1))
        print('all charts empty',pair,'modulo',7**k)
    # Direct physical multiplication gives the missing cell at the zero disc.
    for d in range(0,343,7):
        z=(2*physical_x(289,d,343)-physical_x(319,d,343))%343
        squares={i*i%343 for i in range(343)}
        assert any((z+j*d)%343 not in squares for j in (-1,0,1))
    # At the two reverse discs derive the saturated value by evaluating the
    # actual abscissae three extra 7-adic digits deep before division.
    for d0 in (1,-1):
        d=d0+49
        m=7**4
        z=2*physical_x(359,d,m)-physical_x(449,d,m)
        numerator=(z-d0*d)%m
        assert numerator%(7**2)==0
        ratio=numerator//(7**2)*(-d0)%49
        assert ratio%7==0 and ratio%49!=0
    # Exercise every residue class of a,b mod 28 for admissible a mod 8.
    count=0
    for a in range(1,57,2):
        for b in range(1,29,2):
            if a%8 not in (1,7) or gcd(a,b)!=1 or a==b:
                continue
            for reverse in (False,True):
                D=2*a*a-b*b if reverse else 2*b*b-a*a
                k=1
                while D%7==0:
                    D//=7
                    k+=1
                charts={1,6} if reverse else {0}
                if k==1:
                    passes=bool(set(residue_charts((0,b,a),7,entries)[1]) & charts)
                else:
                    passes=next(power_discs(a,b,7,k,charts),False) is not False
                assert passes==seven(a,b,reverse),(a,b,k,reverse)
                count+=1
    # Include the reversed even-valuation, nonsquare-unit case absent at tiny indices.
    for a,b in ((359,449),):
        for B in range(b,b+4*343*7,4*7):
            D=2*a*a-B*B
            if gcd(a,B)==1 and D%49==0 and (D//49)%7 in (3,5,6) and seven(a,B,True):
                assert next(power_discs(a,B,7,3,{1,6}),False) is not False
                print('reversed nonsquare leading unit lifts',a,B,D//49%7)
                break
        else:
            raise AssertionError('missing reverse example')
    print('independently checked 7-adic cases',count)


def check_five():
    # Compare the square class (including large valuations) of the physical
    # missing middle to N on BOTH allowed discs, using unrelated Kummer arithmetic.
    count=0
    for a in (1,3,7):
        for b in range(1,501,2):
            N=(a*a+b*b)//2
            if N%5 or gcd(a,b)>1:
                continue
            unit=N
            k=0
            while unit%5==0:
                unit//=5
                k+=1
            m=5**(k+1)
            for d in (5,10,25,50,125):
                x,y=physical_x(a,d,m),physical_x(b,d,m)
                z=(x+y)*pow(2,-1,m)%m
                # At the pole use translation by (0,0): reciprocals of the multiples.
                zrev=(pow(x,-1,m)+pow(y,-1,m))*pow(2,-1,m)%m
                assert (z*a*a*b*b-N)%m==0 and (zrev-N)%m==0
                count+=2
    print('physical cusp and pole comparisons at 5',count)


def collision_comparison():
    from part4_periods import Orbit
    for p in (p for p in prime_list(151) if p%8==3):
        sq={r*r%p for r in range(p)}
        orders={Orbit(p,d).order() for d in range(2,p-1)
                if (1+d)%p in sq and (1-d)%p in sq}
        for a,b in [(1,k) for k in range(3,60,2)]+list(PAIRS):
            predicted=gcd((p+1)//4,abs(a*a-b*b))>1
            actual=any((a-b)%n==0 or (a+b)%n==0 for n in orders)
            assert actual==predicted,(p,a,b,orders)
    for q in (3401,6161,8399):
        n=q*q-1
        ls=[p for p in prime_list(isqrt(n)+1) if n%p==0]
        # Each of q-1 and q+1 is even and has all its odd divisors below q.
        density=Fraction(1,2)*prod((Fraction(p-2,p-1) for p in ls))
        assert density=={3401:Fraction(75,512),6161:Fraction(847,6656),
                         8399:Fraction(4675,36864)}[q]
        for value in (2*q*q-1,(q*q+1)//2,2*q*q+1):
            assert isqrt(value)**2<value<(isqrt(value)+1)**2
        print('supersingular subfamily',q,ls,'fraction requiring a generic witness',density)


def other_placements():
    from part4_sieve import Place
    for q in (3401,6161,8399):
        for row in ((0,1,q),(1,0,q)):
            for p in prime_list(501):
                place=Place(p)
                af=lambda n,d,P: (entries(n,d,P) if d in (None,0,1,P-1) else
                    place.generic(n,(d,pow(d,-1,P),[pow(pow(d,-1,P)-h,-1,P) for h in (-1,0,1)])))
                original=residue_charts(row,p,entries)[1]
                alternate=residue_charts(row,p,af)[1]
                assert original==alternate
                if not original:
                    print('other placement',row,'obstruction at',p)
                    break
            else:
                print('other placement',row,'passes residues through 501')


if __name__=='__main__':
    check_seven()
    check_five()
    collision_comparison()
    other_placements()
