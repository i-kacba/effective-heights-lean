"""Exact Gauss-reduction certificates and the surviving class-68 packet."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[2]
prior = run_path(str(ROOT / "exotic" / "parity" / "cube_height_search.py"))
interval = prior["height_interval"]
add = prior["add"]

for d, (generators, _, _) in prior["DATA"].items():
    P, R = (tuple(map(Q, point)) for point in generators)
    B = 16*d
    assert all(y*y == x**3+B for x, y in (P,R))
    a, c = (interval(B, point[0], 5) for point in (P,R))
    plus = interval(B, add(P,R)[0], 5)
    minus = interval(B, add(P,(R[0],-R[1]))[0], 5)
    b = ((plus[0]-minus[1])/4, (plus[1]-minus[0])/4)
    assert 0 < a[0] <= a[1] < c[0] and 2*max(abs(b[0]),abs(b[1])) < a[0]
    assert b[0]*b[1] > 0
    b2 = sorted(x*x for x in b)
    det = a[0]*c[0]-b2[1], a[1]*c[1]-b2[0]
    p = {68:17,181:181,199:199}[d]

    def project(x):
        return x.numerator * pow(x.denominator % p, -1, p) % p

    t = tuple((-project(x)*pow(project(y),-1,p)) % p for x,y in (P,R))
    print(d, "shortest height interval", a, "regulator interval", det,
          "additive residue functional at", p, t)
    if d == 68:
        doubles = add(P,P), add(R,R)
        packet = tuple((x,-y) for x,y in (doubles[1],doubles[0],add(P,R)))
        y = [point[1] for point in packet]
        assert y[0]*y[1]+y[0]*y[2]+y[1]*y[2] == -B
        assert any(point[0] <= 0 for point in packet)
        print("68 nonzero-axis packet", packet)
