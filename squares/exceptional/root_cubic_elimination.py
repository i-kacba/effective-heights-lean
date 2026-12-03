#!/usr/bin/env python3
"""Eliminate residual odd-contact systems for low-genus cubics."""

import argparse
import json
from pathlib import Path
from subprocess import run

import sympy as sp

from cubic_incidence import direction, restriction
from geometry_orbits import cross
from root_conic_contacts import CELLS


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def coefficient_rows(line):
    p=next(x for e in ((1,0,0),(0,1,0),(0,0,1)) if any(x:=cross(line,e)))
    q=direction(line,p)
    return [restriction(p,q,k) for k in range(4)]


def solve(entry,singular):
    basis=entry["basis"]
    names=["w"+str(j) for j in range(len(basis))]
    weights=sp.symbols(names)
    coeff=[dot(c,weights) for c in zip(*basis)]
    constraints=[]
    for row in entry["residual"]:
        a,b,c=(dot(x,coeff) for x in row)
        constraints.append(b*b-4*a*c)
    value=lambda f:str(f).replace("**","^")
    code=['LIB "elim.lib";',f'ring S=0,({",".join(names)}),dp;',
          'printlevel=-1;',
          f'ideal A={",".join(map(value,constraints)) or "0"};',
          'ideal B;']
    for line in [*CELLS,(0,1,0),(0,0,1)]:
        rows=coefficient_rows(line)
        values=[dot(x,coeff) for x in rows]
        if not any(values):
            return {"status":"forced arrangement line"}
        code.extend([f'B={",".join(map(value,values))};','A=sat(A,B)[1];'])
    code.extend(['A=std(A);', 'print("DIM="+string(dim(A)));',
                 'print("BASIS="+string(A));','quit;'])
    result=run([singular,"-q","--no-rc"],input="\n".join(code)+"\n",
               text=True,capture_output=True,check=True)
    if result.stderr or "error occurred" in result.stdout:
        raise ArithmeticError(result.stdout+result.stderr)
    lines=result.stdout.splitlines()
    dim,= [int(line[4:]) for line in lines if line.startswith("DIM=")]
    if dim<0:
        return {"status":"empty"}
    return {"status":"residual","affine_dimension":dim,
            "basis":[line[6:] for line in lines if line.startswith("BASIS=")]}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system",type=int)
    parser.add_argument("--singular",default="Singular")
    args=parser.parse_args()
    path=Path(__file__).with_name("root_cubic_contacts.out")
    for line in path.read_text().splitlines():
        entry=json.loads(line)
        if "system" in entry and (args.system is None or entry["system"]==args.system):
            print(json.dumps({"system":entry["system"],**solve(entry,args.singular)}),flush=True)
