#!/usr/bin/env python3
"""Eliminate the remaining cubic incidence cases using exact Sage algebra."""

import argparse
import ast
import json
import sys
from collections import Counter
from pathlib import Path

from sage.all__sagemath_singular import QQ, PolynomialRing, prod

from cubic_incidence import MONS, direction, restriction
from geometry_orbits import branch_data
from wronskian import deficient


def source(handle, orbit, active=False):
    for line in handle:
        if line.startswith("SYSTEM"):
            active = int(line.split()[1]) == orbit
        elif active and line.startswith("FAMILY"):
            polynomials, _, data = line[7:].partition(" contacts ")
            contacts, _, counts = data.partition(" counts ")
            yield ast.literal_eval(polynomials), ast.literal_eval(contacts), ast.literal_eval(counts)


def dot(values, weights):
    return sum(a*b for a,b in zip(values,weights))


def coeffs(polynomials):
    from sympy import Poly, symbols, sympify
    r,t,z = symbols("r t z")
    polys = [Poly(sympify(f, locals={"r":r,"t":t,"z":z}),r,t,z) for f in polynomials]
    return [[QQ(str(f.coeff_monomial(exps))) for exps in MONS] for f in polys]


def conditions(blocks, contacts, counts):
    masks, points = branch_data()
    lines = sorted(masks)
    chosen = {p: dict(val) for p,val,_ in contacts}
    # A nontrivial common double cover of a cubic has map degree
    # 3 minus the multiplicity at the pencil center. A degree-one map
    # to E makes every mark in the block dependent on that map.
    centers = [(-i,1,0) for i in (-1,0,1)] + [(-i,0,1) for i in (-1,0,1)]
    centers = {min(centers[i], tuple(-x for x in centers[i])) for block in blocks for i in block}
    if any(p in centers and singular for p,_,singular in contacts):
        return None
    inequalities = []
    quadratics = []
    for p, point_lines in points.items():
        if p not in chosen:
            inequalities.append(restriction(p,p,0))
            continue
        for j in range(len(lines)):
            if j in chosen[p]:
                q = direction(lines[j],p)
                inequalities.append(restriction(p,q,chosen[p][j]))
    for j,line in enumerate(lines):
        mask = masks[line]
        forbidden = any(len({mask >> k & 1 for k in block})>1 for block in blocks)
        if not forbidden or counts[j] == 3:
            continue
        assert counts[j] == 1
        p, = [p for p in chosen if j in chosen[p]]
        q = direction(line,p)
        quadratics.append([restriction(p,q,k) for k in (1,2,3)])
    return inequalities,quadratics


def finite_planes(basis, inequalities, quadratics):
    from sage.rings.qqbar import QQbar
    for chart in range(len(basis)):
        live = len(basis)-chart-1
        P = PolynomialRing(QQ, ["u"+str(j) for j in range(live)]+["inv"])
        *parameters, inv = P.gens()
        vals = [P.zero()]*chart + [P.one()] + parameters
        F = [dot(vals,col) for col in zip(*basis)]
        inequations = [dot(F,v) for v in inequalities]
        if any(f.is_zero() for f in inequations):
            continue
        formulas = [b*b-4*a*c for a,b,c in
                    ([dot(F,v) for v in rows] for rows in quadratics)]
        if live == 0:
            if any(formulas):
                continue
            solutions = [{inv:1/prod(set(inequations)).constant_coefficient()}]
        else:
            I = P.ideal(formulas+[inv*prod(set(inequations))-1])
            G = I.groebner_basis()
            if P.one() in G:
                continue
            dim = I.dimension()
            if dim != 0:
                yield {"status":"positive dimensional contact family","chart":chart,"dim":dim}
                continue
            solutions = I.variety(ring=QQbar)
        for solution in solutions:
            vector = [f(*[solution[k] for k in P.gens()]) for f in F]
            from sage.rings.qqbar import number_field_elements_from_algebraics
            K, vector, _ = number_field_elements_from_algebraics(vector)
            R = PolynomialRing(K, ("r","t"))
            r,t = R.gens()
            plane = sum(c*r**i*t**j for c,(i,j,k) in zip(vector,MONS))
            if plane.total_degree() != 3:
                yield {"status":"reducible cubic","chart":chart}
                continue
            if not deficient(plane):
                yield {"status":"five independent differentials","chart":chart,"equation":str(plane)}
                continue
            factors = list(plane.factor())
            if len(factors) != 1 or factors[0][1] != 1:
                yield {"status":"reducible cubic","chart":chart,"equation":str(plane)}
                continue
            yield {"status":"anomalous plane candidate","chart":chart,
                   "equation":str(plane),"field":str(K)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orbit",type=int)
    parser.add_argument("--case",type=int)
    parser.add_argument("--stdin",action="store_true",help="read this orbit's incidence output")
    args = parser.parse_args()
    path = Path(__file__).with_name("cubic_incidence.out")
    from cubic_incidence import systems
    blocks = systems()[args.orbit]
    with path.open() as handle:
        cases = list(source(sys.stdin if args.stdin else handle,args.orbit,active=args.stdin))
    totals = Counter()
    for case,(polynomials,contacts,counts) in enumerate(cases):
        if args.case is not None and case != args.case:
            continue
        print(json.dumps({"orbit":args.orbit,"case":case,"stage":"start"}),flush=True)
        setup = conditions(blocks,contacts,counts)
        if setup is None:
            result = [{"status":"degree-one elliptic map or trivial square class"}]
        else:
            result = list(finite_planes(coeffs(polynomials),*setup))
        result = result or [{"status":"no cubic"}]
        totals.update(row["status"] for row in result)
        print(json.dumps({"orbit":args.orbit,"case":case,"result":result}),flush=True)
    print(json.dumps({"orbit":args.orbit,"totals":totals}),flush=True)


if __name__ == "__main__":
    main()
