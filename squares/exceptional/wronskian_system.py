#!/usr/bin/env python3
"""Generate or solve one coefficient chart in the exact plane enumeration."""

import argparse
import json
from itertools import combinations

from sage.all__sagemath_singular import QQ, PolynomialRing, TermOrder, matrix

from wronskian import columns, deficient


def chart(d, lead):
    terms = [(a,n-a) for n in range(d,-1,-1) for a in range(n,-1,-1)]
    return terms[lead],terms[lead+1:]


def list_systems():
    for d in range(3,81):
        for lead in range(d+1):
            term, free = chart(d,lead)
            print(json.dumps({"degree":d,"lead":lead,"monomial":term,
                              "parameters":len(free)}))


def reducible_ideal(d,lead,S):
    """Closed union of the projective multiplication images, in this chart."""
    term,free = chart(d,lead)
    ideals = []
    for left_degree in range(1,d//2+1):
        right_degree = d-left_degree
        for left_lead in range(left_degree+1):
            right_lead = lead-left_lead
            if not 0 <= right_lead <= right_degree:
                continue
            # Only homogeneous terms belong to factors; keep the exponent
            # of the third homogeneous variable explicitly.
            def powers(n,first):
                return [(a,b,n-a-b) for a,b in [chart(n,first)[0]]+chart(n,first)[1]]

            xl,xr = powers(left_degree,left_lead),powers(right_degree,right_lead)
            # Lower affine degrees encode positive homogeneous powers of z.
            factor_count = len(xl)+len(xr)-2
            names = ["a"+str(k) for k in range(factor_count)]+list(S.variable_names())
            order = TermOrder("lex",factor_count)+TermOrder("degrevlex",S.ngens())
            P = PolynomialRing(QQ,names,order=order)
            factors = P.gens()[:factor_count]
            coefs = [P.one()]+list(P.gens()[factor_count:])
            alpha = [P.one()]+list(factors[:len(xl)-1])
            beta = [P.one()]+list(factors[len(xl)-1:])
            equations = {(a,b,d-a-b):-c for (a,b),c in zip([term]+free,coefs)}
            for u,a in zip(xl,alpha):
                for v,b in zip(xr,beta):
                    e = tuple(x+y for x,y in zip(u,v))
                    equations[e] = equations.get(e,P.zero())+a*b
            P_elim = P.ideal(list(equations.values())).elimination_ideal(factors)
            ideals.append(S.ideal([S({e[factor_count:]:v for e,v in g.dict().items()})
                                   for g in P_elim.gens()]))
    answer = ideals[0]
    for I in ideals[1:]:
        answer = answer.intersection(I)
    return answer


def system(d,lead,remove_reducible=False):
    term,free = chart(d,lead)
    names = ["r","t"]+["c"+str(i) for i in range(len(free))]
    order = TermOrder("deglex",2) + TermOrder("degrevlex",len(free))
    R = PolynomialRing(QQ,names,order=order)
    r,t,*coeff = R.gens()
    F = r**term[0]*t**term[1] + sum(c*r**a*t**b for c,(a,b) in zip(coeff,free))
    reduce = lambda g: g.reduce([F])
    S = PolynomialRing(QQ,names[2:])
    eqs = []
    print(json.dumps({"stage":"entries","degree":d,"lead":lead,"equation":str(F)}),flush=True)
    entries = list(columns(F, r, t, 5, range(6), reduce))
    for ids in combinations(range(6),5):
        print(json.dumps({"stage":"determinant","columns":ids}),flush=True)
        residual = reduce(matrix(R,[entries[i] for i in ids]).determinant())
        by_exp = {}
        for exps,value in residual.dict().items():
            by_exp.setdefault(exps[:2],{})[exps[2:]] = value
        eqs.extend(S(terms) for terms in by_exp.values())

    print(json.dumps({"stage":"Groebner","equations":len(eqs)}),flush=True)
    I = S.ideal(eqs)
    G = I.groebner_basis()
    if S.one() in G:
        print(json.dumps({"status":"no curve"}),flush=True)
        return
    if remove_reducible:
        print(json.dumps({"stage":"reducibility ideal and saturation"}),flush=True)
        I = I.saturation(reducible_ideal(d,lead,S))[0]
    dim = I.dimension()
    print(json.dumps({"stage":"dimension","dimension":dim}),flush=True)
    if S.one() in I:
        print(json.dumps({"status":"no curve"}),flush=True)
        return
    if dim != 0:
        print(json.dumps({"status":"nonfinite coefficient scheme; remove reducible planes",
                          "basis":[str(g) for g in G]}),flush=True)
        return
    from sage.rings.qqbar import QQbar, number_field_elements_from_algebraics
    for point in I.variety(ring=QQbar):
        K,values,_ = number_field_elements_from_algebraics([point[g] for g in S.gens()])
        P = PolynomialRing(K,("r","t"))
        r,t = P.gens()
        plane = r**term[0]*t**term[1]+sum(c*r**a*t**b for c,(a,b) in zip(values,free))
        factors = list(plane.factor())
        if len(factors) == 1 and factors[0][1] == 1 and deficient(plane):
            print(json.dumps({"status":"anomalous plane candidate","degree":d,
                              "equation":str(plane),"field":str(K)}),flush=True)
        else:
            print(json.dumps({"status":"discarded coefficient point",
                              "equation":str(plane)}),flush=True)
    print(json.dumps({"status":"coefficient scheme solved"}),flush=True)


def controls():
    R = PolynomialRing(QQ,("r","t"))
    r,t = R.gens()
    examples = [
        ("J0",3*r**4-6*r**2*(t**2+1)-(t**2-1)**2,True),
        ("J1",5*r**4-2*r**2*(t**2+1)+(t**2-1)**2,True),
        ("ordinary cubic A",r**3-r*t**2+3*r*t-t**2-r-t,False),
        ("ordinary cubic B",r**3-r*t**2-r+2*t,False),
    ]
    for name,F,expected in examples:
        answer = deficient(F)
        assert answer == expected
        rank = next(k for k in range(6,0,-1) if not deficient(F,k))
        print(json.dumps({"name":name,"equation":str(F),"rank_at_most_4":answer,
                          "rank":rank}),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list",action="store_true")
    mode.add_argument("--controls",action="store_true")
    mode.add_argument("--system",nargs=2,type=int,metavar=("DEGREE","LEAD"))
    parser.add_argument("--remove-reducible",action="store_true")
    args = parser.parse_args()
    if args.list:
        list_systems()
    elif args.controls:
        controls()
    else:
        d, lead = args.system
        if d not in range(3,81) or lead not in range(d+1):
            parser.error("out of range")
        system(d,lead,args.remove_reducible)


if __name__ == "__main__":
    main()
