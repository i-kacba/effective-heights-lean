#!/usr/bin/env python3
"""Quartic contact elimination in the independently even subspace."""

import argparse
import json
from itertools import combinations

from sage.all__sagemath_singular import QQ, PolynomialRing, TermOrder, matrix, prod, vector
from sage.rings.qqbar import QQbar, number_field_elements_from_algebraics

from wronskian import columns, deficient


P2 = PolynomialRing(QQ,("t","z"))
t,z = P2.gens()
corner_terms = [(t+z)**4,(t+z)**2*t*t,(t+z)**2*z*z,t**4,t*t*z*z,z**4]
corner_powers = [t**i*z**(4-i) for i in range(5)]
restriction_matrix = matrix(QQ,[[f.monomial_coefficient(m) for f in corner_terms]
                                for m in corner_powers])
assert restriction_matrix.rank() == 5
inverse = restriction_matrix[:,:5].inverse()
kernel, = restriction_matrix.right_kernel().basis()
known = [t+2*z,t+z,t+z/2,t,z]


def line_constraints(triple, ratios):
    a,b,c = triple
    witness = [(b*b-4*a*c,)]
    factors = [(QQ(0),QQ(1)),(QQ(1),QQ(0))]+[(QQ(1),-x) for x in ratios]
    for (x,y),(u,v) in combinations(factors,2):
        direction = vector(QQ,(x*u,x*v+y*u,y*v))
        equations = direction.cross_product(vector(triple))
        witness.append(list(equations))
    return witness


def filter_point(P,F,point,finished):
    values = [f(*[point[g] for g in P.gens()]) for f in F]
    if not all(any(all(g(*[point[h] for h in P.gens()])==0 for g in option)
                   for option in line) for line in finished):
        return
    K,values,_ = number_field_elements_from_algebraics(values)
    A,B,C,D,E,G = values
    R = PolynomialRing(K,("r","t"))
    r,t = R.gens()
    plane = A*r**4+B*r*r*t*t+C*r*r+D*t**4+E*t*t+G
    if plane.total_degree()!=4:
        return
    if not deficient(plane):
        print(json.dumps({"status":"rank at least five","plane":str(plane)}),flush=True)
    elif any(e != 1 or f.total_degree()!=4 for f,e in plane.factor()):
        print(json.dumps({"status":"reducible quartic","plane":str(plane)}),flush=True)
    else:
        print(json.dumps({"status":"anomalous plane candidate","plane":str(plane),
                          "field":str(K)}),flush=True)


def fibre_equations(P,F,basis,level):
    """Necessary equations from the two triple Wronskians at t=level."""
    names = ("r","t")+P.variable_names()
    order = TermOrder("deglex",2)+TermOrder("degrevlex",P.ngens())
    R = PolynomialRing(QQ,names,order=order)
    r,t = R.gens()[:2]

    def lift(f):
        coeffs = f.dict()
        if P.ngens()==1:
            coeffs = {(e,):v for e,v in coeffs.items()}
        return R({(0,0)+tuple(e):v for e,v in coeffs.items()})

    G = [lift(g) for g in basis if g]
    reduce = lambda g: g.reduce(G) if G else g
    A,B,C,D,E,G0 = map(lift,F)
    plane = A*r**4+B*r*r*t*t+C*r*r+D*t**4+E*t*t+G0
    fibre = plane.subs({t:level})
    for indices in (range(3),range(3,6)):
        W = [[reduce(f.subs({t:level})) for f in column]
             for column in columns(plane,r,t,3,indices,reduce)]
        residue = reduce(matrix(R,W).determinant())
        while residue and residue.degree(r)>=4:
            degree = residue.degree(r)
            terms = residue.dict()
            lead = R({(0,)+tuple(e[1:]):v for e,v in terms.items() if e[0]==degree})
            residue = reduce(A*residue-lead*r**(degree-4)*fibre)
        # When A=0 this chart supplies no additional constraint.
        necessary = reduce(A*residue)
        by_degree = {}
        for exps,v in necessary.dict().items():
            e = exps[2] if P.ngens()==1 else exps[2:]
            by_degree.setdefault(exps[0],{})[e]=v
        yield from map(P,by_degree.values())


def solve(odd, lead, case, pure=False, fibres=False):
    Qodd=prod(known[j] for j in odd)
    d=2-len(odd)//2
    P=PolynomialRing(QQ,["u"+str(j) for j in range(d-lead)]+["s"])
    *coeff,s = P.gens()
    corner_coeffs=[P.zero()]*lead+[P.one()]+coeff
    T=PolynomialRing(P,("T","Z"))
    T0,Z0=T.gens()
    square=sum(v*T0**(d-j)*Z0**j for j,v in enumerate(corner_coeffs))**2
    corner=square*sum(v*T0**e[0]*Z0**e[1] for e,v in P2(Qodd).dict().items())
    target=vector(P,[corner.monomial_coefficient(T0**j*Z0**(4-j)) for j in range(5)])
    F=list(inverse.change_ring(P)*target)+[P.zero()]
    F=[value+s*k for value,k in zip(F,kernel)]
    A,B,C,D,E,G=F
    # These are coefficients in the even binary-quartic restrictions.
    tests=[((A+B+D,C+E,G),(QQ(1),QQ(1)/4)),
           ((D,B+E,A+C+G),(QQ(1),QQ(4)))]
    if case=="center":
        tests.append(((D,E,G),(QQ(1),)))
    else:
        tests.extend([((A,C,G),(QQ(1),)),((A,B,D),(QQ(1),))])
    remaining=[line_constraints(triple,ratios) for triple,ratios in tests]
    if pure:
        remaining=[[(b*b-4*a*c,),(a,c)] for (a,b,c),_ in tests]
    seen=set()
    def visit(I,stage,levels=()):
        G=I.groebner_basis()
        if P.one() in G:
            return
        key=(stage,tuple(G),levels)
        if key in seen:
            return
        seen.add(key)
        if len(P.gens())==1:
            reduced=[g for g in G if not g.is_zero()]
            if reduced:
                for root in reduced[0].roots(ring=QQbar,multiplicities=False):
                    filter_point(P,F,{s:root},remaining)
                return
        elif I.dimension()==0:
            for point in I.variety(ring=QQbar):
                filter_point(P,F,point,remaining)
            return
        if stage==len(remaining):
            # A singular quadratic in r^2,t^2,z^2 gives a reducible
            # homogeneous quartic over the algebraic closure.
            determinant=matrix(P,((2*A,B,C),(B,2*D,E),(C,E,2*F[-1]))).determinant()
            if determinant in I:
                print(json.dumps({"status":"reducible family"}),flush=True)
                return
            if fibres and levels:
                where,*left = levels
                print(json.dumps({"stage":"fibre constraint","level":where}),flush=True)
                eq = list(fibre_equations(P,F,G,where))
                visit(P.ideal(list(G)+eq),stage,tuple(left))
                return
            print(json.dumps({"status":"unresolved family","template":[str(f) for f in F],
                              "ideal":[str(g) for g in G]}),flush=True)
            return
        for option in remaining[stage]:
            visit(P.ideal(list(G)+list(option)),stage+1,levels)
    visit(P.ideal(0),0,(3,5) if fibres else ())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case",choices=("center","axes"))
    parser.add_argument("--size",type=int,choices=(0,2,4))
    parser.add_argument("--pure",action="store_true",help="enforce square restrictions on every cell line")
    parser.add_argument("--fibres",action="store_true",help="add fixed-parameter pure triple Wronskians")
    args=parser.parse_args()
    for n in (0,2,4):
        if (args.pure and n!=0) or (args.size is not None and n!=args.size):
            continue
        for odd in combinations(range(len(known)),n):
            for lead in range(3-n//2):
                print(json.dumps({"stage":"start","case":args.case,"odd":odd,"lead":lead}),flush=True)
                solve(odd,lead,args.case,args.pure,args.fibres)
                print(json.dumps({"stage":"complete","case":args.case,"odd":odd,"lead":lead}),flush=True)


if __name__=="__main__":
    main()
