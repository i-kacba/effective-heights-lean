#!/usr/bin/env python3
"""Solve the conic contact systems and certify their branch counts."""

import json
from pathlib import Path

import sympy as sp

from root_conic_contacts import CELLS, setup
from root_genus import binary_rank, genus


PARAM = sp.Symbol("u")


def quad(coefficients):
    a,b,c,d,e,f=coefficients
    return sp.Matrix(((2*a,b,c),(b,2*d,e),(c,e,2*f)))


def coefficients(M):
    return [M[0,0]/2,M[0,1],M[0,2],M[1,1]/2,M[1,2],M[2,2]/2]


def evaluate(M,p):
    v=sp.Matrix(p)
    return sp.simplify((v.T*M*v)[0])


def test(c,seen):
    c=list(map(sp.sympify,c))
    M=quad(c)
    if not sp.simplify(M.det()):
        return "singular candidate"
    seed=next(w for w in c if w)
    key=tuple(sp.simplify(w/seed) for w in c)
    if key in seen:
        return "duplicate"
    seen.add(key)
    M=quad(key)
    adj=M.adjugate()
    tangents={i for i,line in enumerate(CELLS) if not evaluate(adj,line)}
    meetings=[(P,I) for P,I in setup() if not evaluate(M,P)]
    supports=[ix-tangents for _,ix in meetings]
    for i in range(9):
        if i not in tangents:
            supports.extend([{i}]*(2-sum(i in ix for _,ix in meetings)))
    assert all(supports)
    b=len(supports)
    if b>4:
        return "too many branch points"
    rank=binary_rank([{j for j in range(9) if (j in row) != (4 in row)}
                      for row in supports])
    degree=2**rank
    r,t,z=sp.symbols("r t z")
    F=sum(w*m for w,m in zip(key,[r*r,r*t,r*z,t*t,t*z,z*z]))
    print(json.dumps({"equation":str(F),"coefficients":[str(w) for w in key],
                      "branches":b,"rank":rank,"genus":genus(0,degree,b),
                      "components":256//degree}),flush=True)
    return "candidate"


def solve(entry,seen):
    tangents=entry["extra_tangent"]+[line for _,line in entry["contacts"] if line]
    dual_matrix=sp.Matrix([(a*a,a*b,a*c,b*b,b*c,c*c) for a,b,c in tangents])
    dual=dual_matrix.nullspace()
    if not dual:
        return ["infeasible dual linear system"]
    if len(dual)==1:
        M=quad(dual[0])
        if not M.det():
            return ["singular dual conic"]
        c=coefficients(M.adjugate())
        primal=sp.Matrix(entry["basis"]).T
        if primal.row_join(sp.Matrix(c)).rank()!=primal.rank():
            return ["dual conic fails primal constraints"]
        return [test(c,seen)]
    basis=entry["basis"]
    if len(basis)>2:
        raise RuntimeError("contact system has two non-pencil spaces")
    c=basis[-1]
    out=[]
    if not any(evaluate(quad(c).adjugate(),line) for line in tangents):
        out.append(test(c,seen))
    if len(basis)==2:
        c=[a+PARAM*b for a,b in zip(*basis)]
        adj=quad(c).adjugate()
        common=sp.Poly(0,PARAM,domain=sp.QQ)
        for line in tangents:
            common=common.gcd(sp.Poly(evaluate(adj,line),PARAM,domain=sp.QQ))
        if common.is_zero:
            out.append("unresolved pencil")
        else:
            for value in common.all_roots(radicals=True):
                out.append(test([g.subs(PARAM,value) for g in c],seen))
    return out or ["infeasible tangent equations"]


if __name__=="__main__":
    seen=set()
    path=Path(__file__).with_name("root_conic_contacts.out")
    for line in path.read_text().splitlines():
        entry=json.loads(line)
        if "system" in entry:
            print(json.dumps({"system":entry["system"],"result":solve(entry,seen)}),flush=True)
