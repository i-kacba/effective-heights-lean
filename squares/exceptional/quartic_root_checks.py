#!/usr/bin/env python3
"""Verify exact root-genus and marked-rank controls for the five quartics."""

import argparse
import json
from pathlib import Path
from subprocess import run

import sympy as sp

from root_conic_contacts import setup


def singular(code,binary):
    executed=run([binary,"-q","--no-rc"],input="\n".join([*code,"quit;"]),
                 text=True,capture_output=True,check=True)
    if "error occurred" in executed.stdout or executed.stderr:
        raise ArithmeticError(executed.stdout+executed.stderr)
    return [line for line in executed.stdout.splitlines() if "=" in line]


def ranked(f,n,binary,indices=None):
    indices=tuple(range(n)) if indices is None else indices
    equation=str(f).replace("**","^")
    cell=[[f"(r+({i})*t+({j}))" for j in (-1,0,1)] for i in (-1,0,1)]
    rad=["*".join(row) for row in cell]+["t*"+"*".join(row) for row in zip(*cell)]
    diffs=[("1",str(i)) for i in (-1,0,1)]+[("t",f"-r-({j})") for j in (-1,0,1)]
    for j in (-1,1):
        rad.append(f"(t+({j}))*r*(r^2-(t+({j}))^2)")
        diffs.append((f"t+({j})","-r"))
    code=["ring S=1000003,(r,t),dp;",f"poly F={equation};","ideal I=std(F);",
          "poly Fr=diff(F,r); poly Ft=diff(F,t);",
          "proc tangent(poly a) { return(reduce(Ft*diff(a,r)-Fr*diff(a,t),I)); }",
          f"matrix M[{n}][{n}];","poly g,dg,term;"]
    for k,i in enumerate(indices,1):
        g,(a,b)=rad[i],diffs[i]
        code.extend([f"g=reduce({g},I);","dg=tangent(g);",
                     f"term=reduce(Ft*({a})-Fr*({b}),I);"])
        for j in range(1,n+1):
            code.append(f"M[{j},{k}]=reduce(term*g^{n-j},I);")
            if j<n:
                code.append(f"term=reduce(2*g*tangent(term)-{2*j-1}*dg*term,I);")
    code.append("print(\"NONZERO=\"+string(reduce(det(M),I)!=0));")
    result,=singular(code,binary)
    return result.endswith("1")


def singular_crossings(F):
    r,t,z=sp.symbols("r t z")
    gradient=[sp.diff(F,u) for u in (r,t,z)]
    arrangements=[]
    for P,lines in setup():
        if any(g.subs(dict(zip((r,t,z),P))) for g in gradient):
            continue
        axis=next(i for i,v in enumerate(P) if v)
        parameter=list(P)
        free=[j for j in range(3) if j!=axis]
        u,v=sp.symbols("u v")
        parameter[free[0]]+=u
        parameter[free[1]]+=v
        poly=sp.Poly(F.subs(dict(zip((r,t,z),parameter))),u,v)
        terms=poly.terms()
        mult=min(sum(e) for e,_ in terms)
        cone=sum(c*u**a*v**b for (a,b),c in terms if a+b==mult)
        ordinary=(mult==2 and sp.Poly(cone,u,v).coeff_monomial(u*v)**2
                  !=4*sp.Poly(cone,u,v).coeff_monomial(u*u)*sp.Poly(cone,u,v).coeff_monomial(v*v))
        arrangements.append(dict(point=P,multiplicity=int(mult),ordinary_node=bool(ordinary),
                                 cell_lines=sorted(lines),tangent=str(cone)))
    return arrangements


def check(s,binpath):
    r,t,z=sp.symbols("r t z")
    F=sp.sympify(s,locals={"r":r,"t":t,"z":z})
    f=F.subs(z,1)
    equation=str(f).replace("**","^")
    code=['LIB "normal.lib"; LIB "absfact.lib";','ring S=0,(r,t),dp;',
          'printlevel=-1;',f'poly F={equation};',"print(\"GENUS=\"+string(genus(ideal(F))));",
          "def T=absFactorize(F); setring T;",
          'print("ABS="+string(absolute_factors[4]));']
    values=dict(line.split("=",1) for line in singular(code,binpath)
                if line.startswith(("GENUS=","ABS=")))
    assert values["ABS"]=="1"
    from itertools import combinations
    five=next((selection for selection in combinations(range(6),5)
               if ranked(f,5,binpath,selection)),None)
    return dict(equation=s,base_genus=int(values["GENUS"]),absolute_factors=1,
                singular_crossings=singular_crossings(F),five_mark_witness=five,
                full_six_mod_prime=ranked(f,6,binpath),
                full_eight_mod_prime=ranked(f,8,binpath))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--singular",default="Singular")
    args=parser.parse_args()
    path=Path(__file__).with_name("quartic_linear_verify.out")
    for line in path.read_text().splitlines():
        print(json.dumps(check(json.loads(line)["equation"],args.singular)),flush=True)
