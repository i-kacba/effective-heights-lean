#!/usr/bin/env python3
"""Plane-first exceptional-curve test over Q(i); Python with SymPy.

For an irreducible plane polynomial, factor the relative square classes
over its function field, then compute the constant relation space by
exact linear algebra in each character block.
"""

import argparse
from itertools import combinations, product

import sympy as sp

r, t, z, U = sp.symbols("r t z U")
I = sp.I
COEFF = sp.QQ_I
BASE = COEFF.frac_field(t)
CELL = [[r+i*t+j for j in (-1, 0, 1)] for i in (-1, 0, 1)]
RADICANDS = [sp.prod(line) for line in CELL] + [t*sp.prod(line) for line in zip(*CELL)]
DERIVATIVES = [(1,i) for i in (-1,0,1)] + [(t,-r-j) for j in (-1,0,1)]
DEGREE = 80
HEIGHT = 2**2300


def rpoly(expression):
    return sp.Poly(expression, r, domain=BASE)


def inverse(value, modulus):
    previous, current = modulus, value
    a, b = rpoly(0), rpoly(1)
    while not current.is_zero:
        q, remainder = previous.div(current)
        previous, current = current, remainder
        a, b = b, a-q*b
    if previous.degree() != 0:
        raise ArithmeticError("nonunit in curve field")
    answer = a.quo_ground(previous.LC()) % modulus
    assert ((answer*value)%modulus).as_expr() == 1
    return answer


def square_root_in_curve(value, modulus):
    """Return one square root, or None, in Q(i)(t)[r]/(modulus)."""
    if value.is_zero:
        return value
    num, den = sp.cancel(value.as_expr()).as_numer_denom()
    d = modulus.degree()
    # With all 2d choices of (r,u), a collision in r+c*u rules out
    # at most one c per pair. A square-free characteristic polynomial
    # therefore makes the degree test conclusive.
    for c in range(1, (2*d)*(2*d-1)//2+2):
        norm = sp.resultant(modulus.as_expr(), den*(U-r)**2-c*c*num, r)
        norm = sp.cancel(norm).as_numer_denom()[0]
        if sp.degree(norm, U) != 2*d:
            continue
        _, factors = sp.factor_list(norm, U, t, extension=I)
        active = [(f,e) for f,e in factors if sp.degree(f,U)>0]
        if any(e!=1 for _,e in active):
            continue
        if len(active)==1:
            return None
        assert sorted(sp.degree(f,U) for f,_ in active)==[d,d]
        a = rpoly(0)
        b = rpoly(0)
        for coeff in sp.Poly(active[0][0], U, domain=BASE).all_coeffs():
            a,b = ((a*rpoly(r)+c*b*value+rpoly(coeff)) % modulus,
                   (c*a+b*rpoly(r)) % modulus)
        assert not b.is_zero
        answer = (-a*inverse(b, modulus)) % modulus
        assert (answer**2-value) % modulus==rpoly(0)
        return answer
    raise ArithmeticError("failed to choose a primitive element")


def constant_kernel(elements):
    expressions = [sp.cancel(a.as_expr()) for a in elements]
    factors = [a.as_numer_denom() for a in expressions]
    common = sp.prod(den for _,den in factors)
    columns = [
        sp.Poly(sp.cancel(num*common/den),r,t,domain=COEFF)
        for num,den in factors
    ]
    powers = sorted({term for col in columns for term in col.monoms()})
    if not powers:
        return sp.eye(len(elements)).columnspace()
    matrix = sp.Matrix([[col.coeff_monomial(term) for col in columns] for term in powers])
    return matrix.nullspace()


def chord_roots(modulus):
    """Fast square-root witnesses when an axis is a signed chord."""
    result={}
    for group, xs in ((range(3), [r+i*t for i in (-1,0,1)]),
                      (range(3,6), [(r+j)/t for j in (-1,0,1)])):
        for a,b in product((0,1), repeat=2):
            phases=(a,0,b)
            x,y,z0=[(-1)**p*v for p,v in zip(phases,xs)]
            total=x+y+z0
            pairs=x*y+x*z0+y*z0
            if not (rpoly((pairs+1)**2-4*total*x*y*z0)%modulus).is_zero:
                continue
            lines=[rpoly(total*v-(pairs+1)/2)%modulus for v in (x,y,z0)]
            if any(line.is_zero for line in lines):
                continue
            for i,j in product(range(3),repeat=2):
                result[group[i],group[j]]=(rpoly(I**(phases[j]-phases[i]))*lines[i]
                                          *inverse(lines[j],modulus))%modulus
    return result


def relations(plane):
    polynomial = sp.Poly(plane,r,t,domain=COEFF)
    if polynomial.total_degree() < 3 or not polynomial.degree(r):
        return None
    parts = polynomial.factor_list()[1]
    if len(parts)!=1 or parts[0][1]!=1:
        return None
    modulus = rpoly(plane).monic()
    values = [rpoly(g)%modulus for g in RADICANDS]
    if any(w.is_zero for w in values):
        return None
    shortcuts = chord_roots(modulus)
    classes = []
    for i,value in enumerate(values):
        for chosen in classes:
            j=chosen[0][0]
            ratio = (value*inverse(values[j], modulus))%modulus
            root = shortcuts.get((i,j))
            if root is None:
                root = square_root_in_curve(ratio, modulus)
            elif (root**2-ratio)%modulus != rpoly(0):
                raise ArithmeticError("invalid chord shortcut")
            if root is not None:
                chosen.append((i,root))
                break
        else:
            classes.append([(i,rpoly(1))])

    F_r,F_t = sp.diff(plane,r), sp.diff(plane,t)
    vectors = []
    for group in classes:
        elements=[]
        for i,root in group:
            a,b=DERIVATIVES[i]
            elements.append((rpoly(F_t*a-F_r*b)*inverse(root, modulus))%modulus)
        for kernel in constant_kernel(elements):
            row=[sp.S.Zero]*6
            for (i,_),coefficient in zip(group,kernel):
                row[i]=sp.expand(coefficient)
            vectors.append(tuple(row))
    return [tuple(i for i,_ in block) for block in classes], vectors


def sign_of(expression):
    sign=sp.sign(expression)
    if sign not in (-1,0,1):
        expression=sp.to_number_field(expression).to_root()
        sign=sp.sign(expression)
    if sign not in (-1,0,1):
        raise ArithmeticError(f"cannot isolate real sign: {expression}")
    return int(sign)


def positive_common_root(polynomials, value):
    field=sp.QQ if value.is_Rational else sp.QQ.algebraic_field(value)
    polynomials=[sp.Poly(p.subs(t,value),r,domain=field) for p in polynomials]
    nonzero=[p for p in polynomials if not p.is_zero]
    if not nonzero:
        return True
    g=nonzero[0]
    for p in nonzero[1:]:
        g=g.gcd(p)
    variable=sp.Poly(r,r,domain=field)
    while g.degree()>0 and g.nth(0)==0:
        g=g.exquo(variable)
    if g.degree()<=0:
        return False
    sturm=g.sturm()
    at_zero=[sign_of(p.nth(0)) for p in sturm]
    at_infinity=[sign_of(p.LC()) for p in sturm]

    def variations(signs):
        signs=[s for s in signs if s]
        return sum(a!=b for a,b in zip(signs,signs[1:]))

    return variations(at_zero)>variations(at_infinity)


def between(left,right):
    denominator=1
    while True:
        first=int(sp.floor(left*denominator))+1
        point=sp.Rational(first,denominator)
        if point<right:
            return point
        denominator*=2


def meets_chamber(plane):
    """Two-variable projection and univariate Sturm tests for the real chart."""
    real,imag=plane.subs(r,r+1+t).expand(complex=True).as_real_imag()
    repl={sp.re(r):r,sp.re(t):t,sp.im(r):0,sp.im(t):0}
    polynomials=[p.xreplace(repl).expand() for p in (real,imag)]
    forbidden=(sp.S.Zero,sp.Rational(1,2),sp.S.One,sp.Integer(2))
    projection=t*(2*t-1)*(t-1)*(t-2)
    factors=set()
    for polynomial in polynomials:
        if polynomial==0:
            continue
        for f,_ in sp.factor_list(polynomial,r,t)[1]:
            if not f.has(r):
                projection*=f
            elif f!=r:
                factors.add(f)
    for f in factors:
        projection*=sp.Poly(f,r).LC() * sp.discriminant(f,r)
        trailing=f.subs(r,0)
        if trailing:
            projection*=trailing
    for a,b in combinations(sorted(factors,key=str),2):
        projection*=sp.resultant(a,b,r)
    poly=sp.Poly(projection,t,domain=sp.QQ)
    if poly.is_zero:
        raise ArithmeticError("zero projection polynomial")
    roots=[x for x in sp.real_roots(poly,multiple=True) if x>=0]
    roots=list(dict.fromkeys(roots))
    samples=[x for x in roots if x not in forbidden]
    samples.extend(between(a,b) for a,b in zip(roots,roots[1:]))
    samples.append(sp.floor(roots[-1])+1)
    return any(positive_common_root(polynomials,value) for value in samples)


def plane_images(plane):
    polynomial=sp.Poly(plane,r,t,domain=COEFF)
    terms=polynomial.terms()
    degree=polynomial.total_degree()
    for swap,neg_t,neg_z in product((0,1),repeat=3):
        image=0
        for (i,j),coefficient in terms:
            k=degree-i-j
            image+=coefficient*(-1)**(neg_t*j+neg_z*k)*r**i*t**(k if swap else j)
        yield image


def charts(degree):
    return [(a,b,degree-a-b) for a in range(degree+1) for b in range(degree-a+1)]


def primitive_gaussian(coefficients):
    divisor=(0,0)
    for x,y in coefficients:
        a,b=divisor
        while x or y:
            norm=x*x+y*y
            q=(2*(a*x+b*y)+norm)//(2*norm)
            s=(2*(b*x-a*y)+norm)//(2*norm)
            a,b,x,y=x,y,a-q*x+s*y,b-q*y-s*x
        if a*a+b*b==1:
            return True
        divisor=a,b
    return False


def plane_candidate(degree,index):
    powers=charts(degree)
    locations={p:j for j,p in enumerate(powers)}
    radix=2*HEIGHT+1
    coeffs=[]
    for _ in powers:
        index,re = divmod(index,radix)
        index,im = divmod(index,radix)
        coeffs.append((re-HEIGHT,im-HEIGHT))
    if index:
        raise ValueError("counter exceeds this degree")
    if not primitive_gaussian(coeffs):
        return None
    if not any(k==0 and (x or y) for (_,_,k),(x,y) in zip(powers,coeffs)):
        return None
    for swap,neg_t,neg_z,unit in product((0,1),(0,1),(0,1),range(4)):
        conjugate=[(0,0)]*len(coeffs)
        for (a,b,c),(x,y) in zip(powers,coeffs):
            phase=(unit+2*(neg_t*b+neg_z*c))%4
            conjugate[locations[(a,c,b) if swap else (a,b,c)]]=(
                (x,y),(-y,x),(-x,-y),(y,-x))[phase]
        if conjugate<coeffs:
            return None
    return sum((x+I*y)*r**a*t**b for (a,b,_),(x,y) in zip(powers,coeffs) if x or y)


def orbit_size_text():
    # The count of fixed homogeneous coefficient arrays is S^number of
    # permitted monomial cycles. Zero is removed before Burnside averaging.
    histogram={}
    for d in range(3,DEGREE+1):
        powers=charts(d)
        for swap,neg_t,neg_z,unit in product((0,1),(0,1),(0,1),range(4)):
            used=set()
            allowed=0
            for exponent in powers:
                if exponent in used:
                    continue
                here=exponent
                phase=0
                while here not in used:
                    used.add(here)
                    a,b,c=here
                    phase += unit+2*(neg_t*b+neg_z*c)
                    here=(a,c,b) if swap else here
                allowed += phase%4==0
            histogram[allowed]=histogram.get(allowed,0)+1
    assert sum(histogram.values())==32*(DEGREE-2)
    print("S=(2*2^2300+1)^2")
    print(f"orbit count = (sum_j histogram[j]*S^j - {32*(DEGREE-2)})/32")
    print("histogram:", sorted(histogram.items()))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plane", help="polynomial in r,t,i (use I for sqrt(-1))")
    parser.add_argument("--slice", nargs=3, type=int, metavar=("DEG","START","COUNT"))
    parser.add_argument("--orbit-count", action="store_true")
    parser.add_argument("--real", action="store_true", help="also test the positive chamber")
    args=parser.parse_args()
    if args.orbit_count:
        orbit_size_text()
        return
    if args.slice is not None:
        d,start,count=args.slice
        if not (3<=d<=DEGREE and 0<=start and 0<=count):
            parser.error("invalid slice")
        for index in range(start,start+count):
            f=plane_candidate(d,index)
            if f is None:
                continue
            conclusion=relations(f)
            if conclusion is not None and len(conclusion[1])>=2:
                basis=sp.Matrix(conclusion[1])
                short=any(basis[:,[j for j in range(6) if j not in (a,b)]].rank()<basis.rows
                          for a in range(6) for b in range(a+1,6))
                if not short and (not args.real or any(meets_chamber(g) for g in plane_images(f))):
                    print(index,f,conclusion,flush=True)
        return
    if not args.plane:
        parser.error("select --plane, --slice, or --orbit-count")
    f=sp.sympify(args.plane, locals={"r":r,"t":t,"I":I})
    print(relations(f))
    if args.real:
        print("meets positive chamber:",meets_chamber(f))


if __name__=="__main__":
    main()

