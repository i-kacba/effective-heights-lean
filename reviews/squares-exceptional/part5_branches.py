#!/usr/bin/env python3
"""Branch places and base genus of the single-axis relation curves (PART5 §4), independently.

    nice -n 19 python3 part5_branches.py SINGULAR PROFILE... > part5_branches.out      (sympy)

Input: the base curves derived from the group law in part5_profiles.py (part5_profiles_equations.out).
A place of B is a branch place of the nine-root cover iff some cell form L_ij has odd valuation there
(the ratios are L_ij/r and some cell form does not vanish at the point).  We find all of them:
  * at each of the 20 crossings lying on B: Hamburger-Noether expansions (Singular hnoether.lib,
    hnexpansion + param) give every branch, and the order of each cell form through the point along
    the branch parametrization gives its valuation;
  * at every other point of a cell line: the restriction of F to the line is factored exactly; at a
    smooth point of B the valuation is the root multiplicity; singular non-crossing points are reported.
Base genus: Singular normal.lib genus() of the projective closure.
"""
import json
import subprocess
import sys
from fractions import Fraction
from itertools import combinations, product

import sympy as sp

r, t, z = sp.symbols("r t z")
CELLS = [(1, i, j) for i, j in product((-1, 0, 1), repeat=2)]


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def norm(v):
    v = [Fraction(c) for c in v]
    k = next(c for c in v if c != 0)
    return tuple(c / k for c in v)


def crossings():
    pts = {}
    for a, b in combinations(range(9), 2):
        P = norm(cross(CELLS[a], CELLS[b]))
        pts.setdefault(P, set()).update((a, b))
    return pts


def load(profile):
    import itertools
    for line in itertools.chain(open("part5_profiles_equations.out"), open("part6_profiles_equations.out")):
        if line.startswith("{") and '"F"' in line:
            d = json.loads(line)
            if tuple(d["profile"]) == profile:
                return sp.sympify(d["F"], locals={"r": r, "t": t, "z": z})
    raise KeyError(profile)


def local_chart(F, P):
    """Local equation at P in coordinates (x, y) and the cell forms through P, as strings."""
    k = next(n for n in range(3) if P[n] != 0)
    free = [n for n in range(3) if n != k]
    x, y = sp.symbols("x y")
    coords = [None]*3
    coords[k] = sp.Integer(1)
    coords[free[0]] = sp.Rational(P[free[0]] / P[k]) + x
    coords[free[1]] = sp.Rational(P[free[1]] / P[k]) + y
    sub = dict(zip((r, t, z), coords))
    f = sp.expand(F.subs(sub, simultaneous=True))
    lines = []
    for n, C in enumerate(CELLS):
        if sum(c*p for c, p in zip(C, P)) == 0:
            lines.append((n, sp.expand(sum(c*v for c, v in zip(C, coords)))))
    den = sp.lcm([sp.Rational(c).q for c in sp.Poly(f, x, y).coeffs()])
    return sp.sstr(sp.expand(f*den)), lines


SING_POINT = r"""
%(ring)s
poly f = %(f)s;
list L = hnexpansion(f);
int ext = (typeof(L[1]) == "ring");
if (ext) { def S1 = L[1]; setring S1; list H = hne; } else { list H = L; }
%(lines)s
string out = "POINT %(tag)s branches " + string(size(H));
int i, j, k, ok;
for (i = 1; i <= size(H); i++) {
  list pp = param(H[i], 1);
  ideal p = pp[1];
  intvec ex = pp[2];
  int m = ord(p[1]); if (ord(p[2]) < m) { m = ord(p[2]); }
  out = out + " | mult " + string(m) + " contacts";
  for (j = 1; j <= size(LL); j++) {
    poly g = subst(LL[j], x, p[1]);
    g = subst(g, y, p[2]);
    int o = ord(g);
    ok = 1;
    for (k = 1; k <= 2; k++) { if (ex[k] != -1 && ex[k] < o) { ok = 0; } }
    out = out + " " + string(o);
    if (!ok) { out = out + "?"; }
    kill g, o;
  }
  kill pp, p, ex, m;
}
out;
kill i, j, k, ok, out, H, L, ext;
"""


def singular_script(F, profile):
    pts = crossings()
    parts = ['LIB "hnoether.lib"; LIB "normal.lib";',
             "ring G = 0, (r, t), dp;",
             f"poly F = {sp.sstr(sp.expand(F.subs(z, 1)))};",
             '"GENUS", genus(ideal(F));']
    meta = {}
    for P in sorted(pts):
        if F.subs(dict(zip((r, t, z), P))) != 0:
            continue
        f, lines = local_chart(F, P)
        tag = ":".join(str(c) for c in P)
        meta[tag] = [n for n, _ in lines]
        decl = "list LL = " + ", ".join(sp.sstr(l) for _, l in lines) + ";"
        parts.append(SING_POINT % dict(ring="ring S0 = 0, (x, y), ds;", f=f, lines=decl, tag=tag))
        parts.append("kill LL;")
        parts.append("setring G;")
        parts.append("if (defined(S0)) { kill S0; } if (defined(S1)) { kill S1; }")
    parts.append("quit;")
    return "\n".join(parts), meta


def noncrossing(F):
    """Contacts of B with each cell line away from crossings: (odd smooth places, singular points)."""
    pts = crossings()
    odd_places = 0
    singular = []
    s, w = sp.symbols("s w")
    grads = [sp.diff(F, v) for v in (r, t, z)]
    for n, C in enumerate(CELLS):
        # parametrize the cell line by (s, w): pick two independent points on it
        cand = [norm(cross(C, e)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if any(cross(C, e))]
        basis = next((a, b) for a, b in combinations(cand, 2) if any(cross(a, b)))
        pt = [s*basis[0][k] + w*basis[1][k] for k in range(3)]
        sub = dict(zip((r, t, z), pt))
        g = sp.Poly(sp.expand(F.subs(sub, simultaneous=True)), s, w)
        if g.is_zero:
            raise ValueError("curve contains a cell line")
        on_line = [P for P, ix in pts.items() if n in ix]
        for fac, m in sp.factor_list(g.as_expr(), s, w)[1]:
            fac = sp.Poly(fac, s, w)
            if fac.total_degree() == 1:
                a, b = fac.coeff_monomial(s), fac.coeff_monomial(w)
                root = norm([-b*basis[0][k] + a*basis[1][k] for k in range(3)])
                if root in on_line:
                    continue
            gr = [sp.Poly(sp.expand(q.subs(sub, simultaneous=True)), s, w) for q in grads]
            if fac.degree(s) == 0:          # the factor is w: the point s = 1, w = 0
                sing = all(q.as_expr().subs({s: 1, w: 0}) == 0 for q in gr)
            else:
                h = fac.as_expr().subs(w, 1)
                sing = all(sp.rem(q.as_expr().subs(w, 1), h, s) == 0 for q in gr)
            if sing:
                singular.append((n, str(fac.as_expr()), int(m), basis))
            elif m % 2:
                odd_places += fac.total_degree()
    return odd_places, singular


def singular_noncrossing_script(F, entries):
    """Hamburger-Noether data at singular points of B on one cell line away from crossings.

    A factor h(s, w) of the restriction gives conjugate points a*B0 + B1 with h(a, 1) = 0; we work over
    Q(a) and count branch places with multiplicity deg h."""
    a, x, y, s, w = sp.symbols("a x y s w")
    parts = ['LIB "hnoether.lib";']
    for num, (n, fac, m, basis) in enumerate(entries):
        h = sp.Poly(sp.sympify(fac, locals={"s": s, "w": w}).subs({s: a, w: 1}), a)
        assert h.degree() == sp.Poly(sp.sympify(fac, locals={"s": s, "w": w}), s, w).total_degree()
        P = [a*basis[0][k] + basis[1][k] for k in range(3)]
        k = next(c for c in range(3) if P[c] != 0 and sp.sympify(P[c]).is_number)
        free = [c for c in range(3) if c != k]
        coords = [None]*3
        coords[k] = sp.Integer(1)
        coords[free[0]] = P[free[0]]/P[k] + x
        coords[free[1]] = P[free[1]]/P[k] + y
        f = sp.expand(F.subs(dict(zip((r, t, z), coords)), simultaneous=True))
        f = sp.Poly(f, x, y)
        f = sp.Poly(sum(sp.rem(sp.expand(c), h.as_expr(), a)*x**i*y**j for (i, j), c in f.terms()), x, y)
        line = sp.expand(sum(c*v for c, v in zip(CELLS[n], coords)))
        ring = f"ring S0 = (0, a), (x, y), ds; minpoly = {sp.sstr(h.as_expr())};"
        parts.append(SING_POINT % dict(ring=ring, f=sp.sstr(f.as_expr()),
                                       lines=f"list LL = {sp.sstr(line)};", tag=f"line{n}:{fac.replace(' ', '')}:deg{h.degree()}"))
        parts.append("kill LL; if (defined(S0)) { kill S0; } if (defined(S1)) { kill S1; }")
    parts.append("quit;")
    return "\n".join(parts)


def main():
    singular_bin = sys.argv[1]
    for prof in sys.argv[2:]:
        profile = tuple(int(c) for c in prof)
        F = load(profile)
        script, meta = singular_script(F, profile)
        res = subprocess.run([singular_bin, "-q"], input=script, capture_output=True, text=True,
                             timeout=3000)
        genus = None
        crossing_branch = 0
        detail = []
        for line in res.stdout.splitlines():
            if line.startswith("GENUS"):
                genus = int(line.split()[-1])
            if line.startswith("POINT"):
                head, *branches = line.split(" | ")
                tag = head.split()[1]
                for br in branches:
                    contacts = br.split("contacts")[1].split()
                    assert not any(c.endswith("?") for c in contacts), "inexact parametrization"
                    if any(int(c) % 2 for c in contacts):
                        crossing_branch += 1
                detail.append(line)
        odd, sing = noncrossing(F)
        extra = 0
        if sing:
            res2 = subprocess.run([singular_bin, "-q"], input=singular_noncrossing_script(F, sing),
                                  capture_output=True, text=True, timeout=3000)
            for line in res2.stdout.splitlines():
                if line.startswith("POINT"):
                    head, *branches = line.split(" | ")
                    deg = int(head.split()[1].split(":deg")[1])
                    for br in branches:
                        contacts = br.split("contacts")[1].split()
                        assert not any(c.endswith("?") for c in contacts), "inexact parametrization"
                        if any(int(c) % 2 for c in contacts):
                            extra += deg
                    detail.append(line)
            if res2.stderr.strip():
                detail.append("SINGULAR STDERR (non-crossing): " + res2.stderr.strip()[:800])
        print(json.dumps({"profile": profile, "degree": sp.Poly(F, r, t, z).total_degree(),
                          "base_genus": genus, "branch_places_at_crossings": crossing_branch,
                          "odd_smooth_noncrossing_places": odd,
                          "singular_noncrossing_points_on_cell_lines": [e[:3] for e in sing],
                          "branch_places_at_singular_noncrossing_points": extra,
                          "b": crossing_branch + odd + extra}), flush=True)
        for line in detail:
            print("   ", line)
        if res.stderr.strip():
            print("    SINGULAR STDERR:", res.stderr.strip()[:1500])


if __name__ == "__main__":
    main()
