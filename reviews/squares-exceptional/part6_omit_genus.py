#!/usr/bin/env python3
"""Genera of the eight-line quartics found by part6_omit_quartics.py (PART6 §2, rational quartic images).

    nice -n 19 python3 part6_omit_genus.py SINGULAR > part6_omit_genus.out       (sympy)

For every omission: each distinct irreducible-over-Q quartic (up to the symmetries preserving the kept
lines) gets Singular's absolute factorization and geometric genus; rational ones are listed.  For each
one-parameter family F(1, p): the parameters where the member is singular are the roots of the
eliminant of (F, F_r, F_t, F_z) saturated by (r, t, z); the generic member and every special member
(over the field of its parameter) get absolute factorization and genus, and p = oo is checked too.
"""
import json
import subprocess
import sys
from itertools import product

import sympy as sp

r, t, z, p, a, l0, l1 = sp.symbols("r t z p a l0 l1")
CELLS = [(i, j) for i, j in product((-1, 0, 1), repeat=2)]


def run(singular, code):
    res = subprocess.run([singular, "-q"], input=code + "\nquit;\n", capture_output=True, text=True,
                         timeout=1800)
    if "error" in res.stdout or res.stderr.strip():
        raise RuntimeError(res.stdout[-2000:] + res.stderr[-2000:])
    return res.stdout


def genus_and_factors(singular, F, minpoly=None):
    gens = (r, t, a) if minpoly else (r, t)
    f = sp.Poly(sp.expand(F.subs(z, 1)), *gens).clear_denoms()[1].as_expr()
    f = sp.sstr(sp.expand(f)).replace("**", "^")
    ring = "ring S=(0,a),(r,t),dp; minpoly=" + sp.sstr(minpoly).replace("**", "^") + ";" if minpoly \
        else "ring S=0,(r,t),dp;"
    code = f'LIB "normal.lib"; LIB "absfact.lib"; {ring} printlevel=-1; poly F={f};\n' \
           '"GENUS", genus(ideal(F));\n'
    if not minpoly:
        code += 'def T=absFactorize(F); setring T; "ABS", absolute_factors[4];\n'
    out = run(singular, code)
    vals = dict(line.split()[:2] for line in out.splitlines() if line.split() and line.split()[0] in ("GENUS", "ABS"))
    if "GENUS" not in vals:
        raise RuntimeError("no genus for " + f[:200] + " :: " + out[-600:])
    return int(vals["GENUS"]), int(vals.get("ABS", "0"))


def canonical(F, kept):
    imgs = []
    for swap, st, sz in product((False, True), (1, -1), (1, -1)):
        perm = {CELLS.index((i, j)): CELLS.index((st*(j if swap else i), sz*(i if swap else j))) for i, j in CELLS}
        if {perm[k] for k in kept} != set(kept):
            continue
        G = sp.Poly(sp.expand(F.subs({t: st*(z if swap else t), z: sz*(t if swap else z)}, simultaneous=True)),
                    r, t, z)
        G = sp.expand(G.as_expr() / G.coeff_monomial(r**4))
        imgs.append(sp.sstr(G))
    return min(imgs)


def family_check(singular, fam):
    F = sp.expand(fam.subs({l0: 1, l1: p}))
    code = ('LIB "elim.lib"; ring R=0,(r,t,z,p),dp; short=0; poly F=' + sp.sstr(F).replace("**", "^") + ';\n'
            'ideal I=F,diff(F,r),diff(F,t),diff(F,z); I=sat(I,ideal(r,t,z)); ideal E=eliminate(I,r*t*z);\n'
            '"ELIM="+string(E);')
    out = run(singular, code)
    elim = [e for l in out.splitlines() if l.startswith("ELIM=") for e in l[5:].split(",")]
    polys = [sp.sympify(e.replace("^", "**"), locals={"p": p}) for e in elim]
    g = polys[0]
    for q in polys[1:]:
        g = sp.gcd(g, q)
    special = []
    gen = genus_and_factors(singular, F.subs(p, sp.Rational(7, 11)))
    for fac, _ in sp.factor_list(g, p)[1]:
        fac = sp.Poly(fac, p)
        if fac.degree() == 1:
            p0 = sp.solve(fac.as_expr(), p)[0]
            G = sp.expand(F.subs(p, p0))
            if G == 0:
                special.append((str(fac.as_expr()), "zero quartic"))
                continue
            gg, ab = genus_and_factors(singular, G)
            special.append((str(fac.as_expr()), {"genus": gg, "absolute_factors": ab}))
        else:
            # Singular's genus() does not accept extension fields: use the conic quotient instead
            # (the family is even, F = G(r^2, t^2, z^2)), numerically at every root of the factor.
            gs = sorted({conic_genus(F, complex(root)) for root in sp.Poly(fac, p).nroots(n=50)}, key=str)
            special.append((str(fac.as_expr()), {"genus via conic quotient (numerical)": gs}))
    inf = sp.expand(fam.subs({l0: 0, l1: 1}))
    gi, ai = genus_and_factors(singular, inf)
    return {"generic genus (p = 7/11)": gen, "singular-member parameters": special,
            "p = oo": {"genus": gi, "absolute_factors": ai}}


def conic_genus(F, p0):
    """F even in r, t, z: F = G(R, T, Z).  For a smooth conic G = 0 the (Z/2)^2 cover by squaring has
    genus b - 3, b = number of points of the conic where R, T or Z has odd valuation."""
    import mpmath as mp
    mp.mp.dps = 50
    R_, T_, Z_ = sp.symbols("R T Z")
    G = sp.expand(F.subs({r**2: R_, t**2: T_, z**2: Z_}).subs(p, sp.Float(p0.real, 50) + sp.I*sp.Float(p0.imag, 50)))
    assert not G.has(r) and not G.has(t) and not G.has(z), "family is not even"
    M = sp.hessian(G, (R_, T_, Z_))
    if abs(complex(M.det())) < 1e-30:
        return "degenerate conic"
    points = []
    for var, others in ((R_, (T_, Z_)), (T_, (R_, Z_)), (Z_, (R_, T_))):
        g = sp.Poly(G.subs(var, 0).subs(others[1], 1), others[0])
        coeffs = [complex(c) for c in g.all_coeffs()]
        lead = len(coeffs) - 1
        roots = list(mp.polyroots(coeffs, maxsteps=200, extraprec=200)) if lead > 0 else []
        roots += [mp.inf] * (2 - lead)
        tangent = len(roots) == 2 and roots[0] != mp.inf and roots[1] != mp.inf and abs(roots[0] - roots[1]) < 1e-20 \
            or roots.count(mp.inf) == 2
        if tangent:
            continue
        for x in roots:
            pt = {var: 0, others[0]: 1 if x == mp.inf else x, others[1]: 0 if x == mp.inf else 1}
            vec = [pt[R_], pt[T_], pt[Z_]]
            k = next(i for i, c in enumerate(vec) if abs(c) > 1e-25)
            vec = tuple(complex(c / vec[k]) for c in vec)
            if not any(max(abs(a_ - b_) for a_, b_ in zip(vec, q)) < 1e-15 for q in points):
                points.append(vec)
    return len(points) - 3


def main(singular):
    for omit in (0, 1, 4):
        try:
            d = json.loads(open(f"part6_omit_quartics_{omit}.out").readline())
        except (FileNotFoundError, ValueError):
            print(json.dumps({"omit": omit, "status": "no output"}))
            continue
        kept = [k for k in range(9) if k != omit]
        reps = sorted({canonical(sp.sympify(s, locals={"r": r, "t": t, "z": z}), kept)
                       for s in d["irreducible_quartics"]})
        table = []
        for s in reps:
            F = sp.sympify(s, locals={"r": r, "t": t, "z": z})
            g, ab = genus_and_factors(singular, F)
            table.append((s, g, ab))
        rational = [(s, g) for s, g, ab in table if ab == 1 and g == 0]
        print(json.dumps({"omit": omit, "distinct_up_to_symmetry": len(reps),
                          "absolutely_irreducible": sum(ab == 1 for _, _, ab in table),
                          "genus_counts": {str(k): sum(1 for _, g, ab in table if ab == 1 and g == k) for k in range(4)},
                          "absolutely_reducible": [s for s, _, ab in table if ab != 1],
                          "rational": rational}), flush=True)
        for fam in d["families"]:
            famx = sp.sympify(fam, locals={"r": r, "t": t, "z": z, "l0": l0, "l1": l1})
            print(json.dumps({"omit": omit, "family": fam[:120] + "...", **family_check(singular, famx)}),
                  flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
