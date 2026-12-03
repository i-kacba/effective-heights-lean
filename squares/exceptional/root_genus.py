#!/usr/bin/env python3
"""Exact root-cover genera on lines, the two-mark curves, and the known quartics."""

import json
from itertools import combinations, product

import sympy as sp

from geometry_orbits import canonical, cross


I = (-1,0,1)
CELLS = [(1,i,j) for i,j in product(I,repeat=2)]
x = sp.Symbol("x")


def genus(g,degree,branches):
    twice = degree*(4*g-4+branches)
    assert twice%4==0
    return 1+twice//4


def line_cover(line):
    restrictions = [canonical(cross(line,f)) for f in CELLS if any(cross(line,f))]
    branches = len(set(restrictions))
    degree = 2**(branches-1)
    return dict(line=line,branches=branches,relative_degree=degree,
                components=2**(len(restrictions)-1)//degree,
                root_degree=degree//2, genus=genus(0,degree,branches))


def lines():
    points = {canonical(cross(a,b)) for a,b in combinations(CELLS,2)}
    candidates = {canonical(cross(a,b)) for a,b in combinations(sorted(points),2)}
    cell_lines = {canonical(line) for line in CELLS}
    small = [line_cover(line) for line in sorted(candidates-cell_lines)
             if line_cover(line)["branches"]<=4]
    print(json.dumps({"section":"lines","crossings":len(points),
                      "tested_noncell_lines":len(candidates-cell_lines),"low_genus":small}))
    for line in sorted(cell_lines):
        print(json.dumps({"section":"zero-cell line",**line_cover(line)}))


def parity_on_p1(function):
    P,Q = (sp.Poly(p,x,domain=sp.QQ) for p in sp.cancel(function).as_numer_denom())
    factors = set()
    for f in (P,Q):
        for g,e in f.sqf_list()[1]:
            if e%2:
                # Break into rational irreducibles to use a common coordinate system.
                factors.symmetric_difference_update(h.monic() for h,_ in g.factor_list()[1])
    if (P.degree()-Q.degree())%2:
        factors.add(None)
    return factors


def binary_rank(rows):
    basis = {}
    for row in rows:
        while row:
            pivot = max(row)
            if pivot in basis:
                row = row ^ basis[pivot]
            else:
                basis[pivot] = row
                break
    return len(basis)


def two_mark():
    doubl = (x*x+1)**2/(4*x*(x*x-1))
    for profile,r,t in [((0,1,2),doubl,x-doubl),
                        ((0,2,1),x,doubl-x),
                        ((1,0,2),(doubl+x)/2,(x-doubl)/2)]:
        parities = [parity_on_p1((r+i*t+j)/r) for i,j in product(I,repeat=2)]
        places = set.union(*parities)
        ids = {p:i for i,p in enumerate(sorted(places,key=str))}
        rank = binary_rank([{ids[p] for p in row} for row in parities])
        degree=2**rank
        branches=sum(1 if p is None else p.degree() for p in places)
        print(json.dumps({"section":"two mark", "profile":profile,
                          "branches":branches,"rank":rank,"relative_degree":degree,
                          "root_degree":2*degree,"components":256//degree,
                          "genus":genus(0,degree,branches),
                          "branch_factors":[str(p.as_expr()) if p else "infinity"
                                            for p in sorted(places,key=str)]}))


def square_up_to_constant(function, extension=None):
    domain = sp.QQ if extension is None else sp.QQ.algebraic_field(extension)
    P,Q = (sp.Poly(p,x,domain=domain) for p in sp.cancel(function).as_numer_denom())
    if P.is_zero:
        return sp.S.One,sp.S.Zero
    products=[]
    for f in (P,Q):
        _,factors=f.sqf_list()
        if any(e%2 for _,e in factors):
            return None
        products.append(sp.prod(g.as_expr()**(e//2) for g,e in factors))
    return P.LC()/Q.LC(),products[0]/products[1]


def product_in_quadratic(first,second,delta):
    a,b=first
    c,d=second
    return sp.cancel(a*c+b*d*delta),sp.cancel(a*d+b*c)


def square_in_quadratic(value,delta):
    a,b=value
    if not b:
        return square_up_to_constant(a) is not None or square_up_to_constant(a/delta) is not None
    norm=square_up_to_constant(a*a-b*b*delta)
    if norm is None:
        return False
    k,h=norm
    root=sp.sqrt(k)
    extension=None if root.is_Rational else root
    return any(square_up_to_constant(a+sgn*root*h,extension) is not None for sgn in (-1,1))


def quadratic_cover_size(values,delta):
    representatives=[(1,0)]
    for value in values:
        coset=[product_in_quadratic(v,value,delta) for v in representatives]
        if not any(square_in_quadratic(v,delta) for v in coset):
            representatives += coset
    return len(representatives)


def quartics():
    for name,delta in [("J0",3*(1-x*x)/(x*x+3)),("J1",(x*x-5)/(x*x-1))]:
        # x=(t+z)/r and sqrt(delta)=(t-z)/r. L_00/r=1.
        values=[(1+sp.Rational(i+j,2)*x,sp.Rational(i-j,2))
                for i,j in product(I,repeat=2) if i or j]
        degree=quadratic_cover_size(values,delta)
        # Both branches at each node have odd contact with its three
        # cell lines. In J1 the tangent cell line has order 3 on its
        # tangent branch and order 1 on the other branch.
        branches=4
        print(json.dumps({"section":"known quartic","plane":name,
                          "relative_degree":degree,"components":256//degree,
                          "root_degree":2*degree,"branches":branches,
                          "genus":genus(1,degree,branches)}),flush=True)


def symmetric_profile():
    g=-x**8+8*x**6-10*x**4-16*x**2+3
    delta=g/(4*(x*x-1)**2)
    B=sp.Poly(g,x)
    assert B.gcd(B.diff()).degree()==0 and g.subs(x,1)==g.subs(x,-1)==-16
    norms=[sp.Poly(4*(x*x-1)**2*(1+j*x)**2-g,x) for j in I]
    assert all(n.gcd(B).degree()==0 for n in norms)
    assert all(a.gcd(b).degree()==0 for a,b in combinations(norms,2))
    places=[[(str(f.as_expr()),f.degree(),m) for f,m in n.factor_list()[1]]
            for n in norms]
    degree=quadratic_cover_size([(1+j*x,sp.Integer(i)) for i,j in product(I,repeat=2)
                                  if i or j],delta)
    # Two unramified points over each of d=-1,1,infinity are already odd
    # for some cell. The remaining places come in two opposite sheets
    # above each odd norm root.
    b=6+2*sum(k for group in places for _,k,m in group if m%2)
    print(json.dumps({"section":"symmetric full-support profile","profile":[1,2,1],
                      "norm_factors":places,"base_genus":3,"branches":b,
                      "relative_degree":degree,"components":256//degree,
                      "root_degree":4*degree,"genus":genus(3,degree,b)}))


if __name__=="__main__":
    lines()
    two_mark()
    quartics()
    symmetric_profile()
