#!/usr/bin/env python3
"""Verify the families left by the two even quartic eliminations."""

import json
from pathlib import Path

from sympy import Rational as Q, expand, groebner, symbols, sympify

from cubic_incidence import systems
from geometry_orbits import branch_data


ROOT = Path(__file__).parent
u,v,s,r,t,z = symbols("u0 u1 s r t z")
MONS = (r**4,r*r*t*t,r*r*z*z,t**4,t*t*z*z,z**4)


def load(name, count):
    with (ROOT/name).open() as handle:
        rows = [json.loads(line) for line in handle]
    assert sum(row.get("stage")=="start" for row in rows) == count
    assert sum(row.get("stage")=="complete" for row in rows) == count
    charts = lambda stage: {(tuple(row["odd"]),row["lead"])
                            for row in rows if row.get("stage")==stage}
    assert len(charts("start"))==count and charts("start")==charts("complete")
    assert all(row.get("status") in {None,"reducible quartic","reducible family",
                                    "rank at least five","unresolved family"} for row in rows)
    return [row for row in rows if row.get("status")=="unresolved family"]


def check_line_types():
    lines,_ = branch_data()
    for blocks in systems():
        bad = {tuple(map(abs,L)) for L,mask in lines.items()
               if any(len({mask>>j&1 for j in block})>1 for block in blocks)}
        assert {(1,1,1),(1,1,0),(1,0,1)} <= bad
        if blocks==((0,1,2),(3,4,5)):
            assert (1,0,0) in bad
        else:
            assert {(0,1,0),(0,0,1)} <= bad


def unpack(row):
    template = sum(sympify(c)*m for c,m in zip(row["template"],MONS))
    equations = list(map(sympify,row["ideal"]))
    return template,equations


def check_axes():
    families = load("even_quartics_axes.out",28)
    assert len(families)==2
    for row in families:
        F,ideal = unpack(row)
        if F.has(v):
            root = (u/2-v)**2
            assert groebner(ideal,u,v,s,domain="QQ")==groebner([s-root],u,v,s,domain="QQ")
            square = (u*r*r/2+(1-u/2)*t*t+(v-u/2)*z*z)**2
        else:
            root = (u-Q(1,2))**2
            k = root-s
            assert groebner(ideal,u,s,domain="QQ")==groebner([u*k,(s-Q(1,4))*k],u,s,domain="QQ")
            assert k.subs({u:0,s:Q(1,4)})==0
            square = (r*r/2-t*t/2+(u-Q(1,2))*z*z)**2
        assert expand(F.subs(s,root)-square)==0
    print("Axes system: both residual families are reducible.")


def check_pure():
    row, = load("even_quartics_pure.out",3)
    F,ideal = unpack(row)
    k = (u-2*v)**2-4*s
    expected = [(v*v-1)*k,(u-v-1)*k,(s-Q(1,4))*k]
    assert groebner(ideal,u,v,s,domain="QQ")==groebner(expected,u,v,s,domain="QQ")
    square = (u*r*r/2+(1-u/2)*t*t+(v-u/2)*z*z)**2
    assert expand(F.subs(s,(u/2-v)**2)-square)==0
    J0=3*r**4-6*r*r*(t*t+z*z)-(t*t-z*z)**2
    J1=5*r**4-2*r*r*(t*t+z*z)+(t*t-z*z)**2
    assert expand(4*F.subs({u:0,v:-1,s:Q(1,4)})+J0)==0
    assert expand(4*F.subs({u:2,v:1,s:Q(1,4)})-J1)==0
    print("Pure system: the residual family is reducible except for J0 and J1.")


if __name__=="__main__":
    check_line_types()
    check_axes()
    check_pure()
