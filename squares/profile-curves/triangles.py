"""Replay the three triangle profiles with PARI, FLINT and SymPy."""

from pathlib import Path
import sys

import sympy as sp

SQUARES = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SQUARES / "effective"))
sys.path.insert(0, str(SQUARES / "exceptional"))
from curves import D, S, components, equation
from profile_root_rank import rank_certificate

TRIANGLES = ((1, 4, 5), (2, 3, 5), (2, 5, 3))


def plane(c):
    factors = components(c)
    f, = [g for g, k in factors if g.total_degree() > 1]
    raw = equation(c)
    assert raw == (4 if c == (1, 4, 5) else 1)*D**2*S*f
    assert f(1, 0) == 0 and f.derivative(0)(1, 0) != 0
    return f


def poles_and_gradient(c, f):
    u, v, z, W = sp.symbols("u v z W")
    a, b, h = [n if n != max(c) else -n for n in c]
    third = -(a*u+b*v)/h
    polar = sp.cancel((v*v*third**2-2*u*u*third**2+u*u*v*v)/(u-v))
    cubic = sp.Poly(polar.subs(v, 1), u)
    assert cubic.degree() == 3 and cubic.discriminant() and cubic.eval(1)
    assert sp.diff(u*u-2*v*v+third**2, u).subs({u: 1, v: 1}) != 0

    # z=step/centre, W=centre^2, now in units of the axis step.
    lines = [sp.Poly(b*b*((1+i*z)**3*W-(1+i*z))-4*n*n*(W-1), W)
             for i, n in ((-1, a), (1, h))]
    A, B = lines[0].all_coeffs()
    C, G = lines[1].all_coeffs()
    assert sp.degree(sp.gcd(A, B), z) == 0
    pol = sp.Poly(A*G-B*C, z)
    result = []
    for q, _ in pol.factor_list()[1]:
        if q.eval(0) == 0 or sp.rem(B, q.as_expr(), z) == 0:
            continue
        mod = q.monic()
        def red(expr):
            return sp.Poly(expr, z, domain=sp.QQ) % mod
        invW = red(-A)*red(B).invert(mod) % mod
        if invW == red(1):
            continue
        # The saturated plane equation in d^2=1/W, s=z.
        dp = [red(1)]
        zp = [red(1)]
        for _ in range(int(f.total_degree())):
            dp.append(dp[-1]*invW % mod)
            zp.append(zp[-1]*red(z) % mod)
        value = red(0)
        for (i, j), coef in f.terms():
            assert i % 2 == 0
            value += int(coef)*dp[i//2]*zp[j]
        assert value % mod
        result.append(mod.degree())
    return result


def main():
    for c in TRIANGLES:
        f = plane(c)
        grad = poles_and_gradient(c, f)
        rank = rank_certificate(f, 79)
        assert rank["rank_lower_bound"] == 4 and rank["augmented_rank_lower_bound"] == 5
        print(c, "plane degree", f.total_degree(), "gradient factors", grad,
              "root/augmented ranks", 4, 5, "witnesses", rank["witness"], flush=True)
        s2 = sum(v*v for v in c)
        g = (3*s2-10)//2
        print("genera marked/plane/CM/root", 3*s2-5, g, (g-2)//2, 1+16*(g-1)+36)
        print("constant and linear s", f(0,0), f.derivative(1)(0,0))
        assert not f.derivative(0)(0,0)


if __name__ == "__main__":
    main()

