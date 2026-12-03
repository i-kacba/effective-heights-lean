#!/usr/bin/env python3
"""Independent re-enumeration of PART6's eight-line gluing (one cell line omitted), no symmetry reduction.

    nice -n 19 python3 part6_omit_quartics.py OMIT > part6_omit_quartics_OMIT.out    (sympy, python-flint)

Same definitions as part6_pure_quartics.py, restricted to the eight kept cell lines: a quartic whose
restrictions to the kept lines are squares q_k^2 (the omitted restriction is arbitrary).  Restriction to
the union of eight lines is injective with H^1(O(-4)) = 0, so the compatible tuples are exactly the
quartics.  Crossings, incidences, gauge and symmetries are recomputed for the kept lines only.  Every
sign class is processed; orbit representatives are counted (symmetries preserving the kept set) for
comparison with the author's 33,024 / 16,512 / 16,904.  One-dimensional leaves give quartics, which are
factored; higher-dimensional leaves are reported with the factorization of their generic member.
"""
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

import sympy as sp
from flint import fmpz_mat, nmod_mat

import part5_quartic_screen as S
import part6_pure_quartics as Q

r, t, z = sp.symbols("r t z")


def crossings_kept(kept):
    pts = {}
    for a, b in combinations(kept, 2):
        (i1, j1), (i2, j2) = S.CELLS[a], S.CELLS[b]
        tt, zz = j1 - j2, i2 - i1
        rr = -(i1*tt + j1*zz)
        g = next(c for c in (rr, tt, zz) if c)
        P = tuple(Fraction(c, g) for c in (rr, tt, zz))
        pts.setdefault(P, set()).update((a, b))
    return {P: sorted(s) for P, s in pts.items()}


def setup(kept):
    pts = crossings_kept(kept)
    inc = S.incidences(pts)
    gauge = []
    for k in kept:
        v = 0
        for n, (P, k0, km) in enumerate(inc):
            if k in (k0, km):
                v ^= 1 << n
        gauge.append(v)
    Gb = S.echelon_high(gauge)
    assert len(Gb) == len(kept) - 1
    free = [n for n in range(len(inc)) if n not in Gb]
    R = S.rows(inc)
    maps = []
    for swap, st, sz in product((False, True), (1, -1), (1, -1)):
        def img_line(k):
            i, j = S.CELLS[k]
            i2, j2 = (j, i) if swap else (i, j)
            return S.CELLS.index((st*i2, sz*j2))
        if {img_line(k) for k in kept} != set(kept):
            continue
        def img_point(P):
            rr, tt, zz = P
            t2, z2 = (zz, tt) if swap else (tt, zz)
            X = (rr, st*t2, sz*z2)
            g = next(x for x in X if x)
            return tuple(x / g for x in X)
        def image_inc(n):
            P, k0, km = inc[n]
            Y = img_point(P)
            s_ = {img_line(k): int(k == km) for k in pts[P]}
            v = 0
            for m, (R_, c0, cm) in enumerate(inc):
                if R_ == Y and s_[c0] ^ s_[cm]:
                    v ^= 1 << m
            return v
        def reduce(v):
            for h in sorted(Gb, reverse=True):
                if v >> h & 1:
                    v ^= Gb[h]
            return v
        imgs = []
        for f in free:
            v = reduce(image_inc(f))
            imgs.append(sum(1 << m for m, g in enumerate(free) if v >> g & 1))
        table = [0]
        for col in imgs:
            table += [x ^ col for x in table]
        maps.append(table)
    return pts, inc, free, R, maps


def main(omit):
    kept = [k for k in range(9) if k != omit]
    pts, inc, free, R, maps = setup(kept)
    M45, _, _ = Q.restriction_inverse()
    rows40 = [list(M45.row(5*k + c)) for k in kept for c in range(5)]
    sel = []
    for n in range(40):
        if sp.Matrix([rows40[m] for m in sel + [n]]).rank() == len(sel) + 1:
            sel.append(n)
        if len(sel) == 15:
            break
    inv = sp.Matrix([rows40[m] for m in sel]).inv()
    triples = Q.triple_conditions(pts)
    zero_rows = [[int(c == 3*omit + d) for c in range(27)] for d in range(3)]
    counts, found, families = Counter(), Counter(), []
    for mask in range(1 << len(free)):
        counts["orbit representatives"] += min(tb[mask] for tb in maps) == mask
        signs = sum(1 << f for n, f in enumerate(free) if mask >> n & 1)
        rows = [R[n][1] if signs >> n & 1 else R[n][0] for n in range(len(inc))] + zero_rows
        if nmod_mat(rows, S.PRIME).rank() == 27:
            counts["full value rank"] += 1
            continue
        K, nul = fmpz_mat(rows).nullspace()
        basis = [[int(K[i, j]) for i in range(27)] for j in range(nul)]
        if not basis:
            counts["zero kernel"] += 1
            continue
        if any(all(not any(v[3*k:3*k + 3]) for v in basis) for k in kept):
            counts["forced vanishing q_k"] += 1
            continue
        forced = sum(all(Q.apply(Q.value_functional(ls[0], P), v) == 0 for v in basis) for P, ls in pts.items())
        if forced > 3:
            counts["more than three forced zero crossings"] += 1
            continue
        sgn = {(P, km): (-1 if signs >> n & 1 else 1) for n, (P, k0, km) in enumerate(inc)}
        leaves = []

        def dfs(B, depth):
            if not B:
                return
            if depth == len(triples):
                leaves.append(B)
                return
            P, a, b, c, w, al, be, ga = triples[depth]
            val = Q.value_functional(a, P)
            ell = [sgn[(P, c)]*x for x in Q.grad_functional(c, P, w)]
            ell = [e - al*x - be*sgn[(P, b)]*y - 2*ga*v
                   for e, x, y, v in zip(ell, Q.grad_functional(a, P, w), Q.grad_functional(b, P, w), val)]
            v0 = [Q.apply(val, v) for v in B]
            e0 = [Q.apply(ell, v) for v in B]
            if not any(v0) or not any(e0):
                dfs(B, depth + 1)
                return
            dfs(Q.restrict(B, val), depth + 1)
            dfs(Q.restrict(B, ell), depth + 1)
        dfs([[Fraction(x) for x in v] for v in basis], 0)
        for B in leaves:
            counts[f"leaves of dimension {len(B)}"] += 1
            lam = sp.symbols(f"l0:{len(B)}")
            q = [sum(sp.Rational(v[i])*l for v, l in zip(B, lam)) for i in range(27)]
            sq = Q.squares_vector(q)
            sq40 = [sp.expand(sq[5*k + c]) for k in kept for c in range(5)]
            coeffs = inv * sp.Matrix([sq40[m] for m in sel])
            check = sp.Matrix(rows40) * coeffs - sp.Matrix(sq40)
            assert all(sp.expand(x) == 0 for x in check), "gluing conditions do not reconstruct a quartic"
            F = sp.expand(sum(cf*r**a*t**b*z**c for cf, (a, b, c) in zip(coeffs, Q.TERMS)))
            if F == 0:
                counts["zero quartic"] += 1
                continue
            if len(B) == 1:
                P_ = sp.Poly(F.subs(lam[0], 1), r, t, z)
                P_ = sp.Poly(P_.as_expr() / P_.LC(), r, t, z)
                facs = sp.factor_list(P_.as_expr())[1]
                if len(facs) == 1 and facs[0][1] == 1:
                    found[sp.sstr(P_.as_expr())] += 1
                else:
                    counts["reducible over Q"] += 1
            else:
                facs = sp.factor_list(F, r, t, z, *lam)[1]
                rtz = [(f, e) for f, e in facs if sp.Poly(f, r, t, z).total_degree() > 0]
                if len(rtz) == 1 and rtz[0][1] == 1 and sp.Poly(rtz[0][0], r, t, z).total_degree() == 4:
                    families.append(sp.sstr(sp.factor(F)))
                    counts["family with irreducible generic member"] += 1
                else:
                    counts["family with reducible generic member"] += 1
    print(json.dumps({"omit": omit, "free_signs": len(free), "symmetries": len(maps), "counts": counts,
                      "irreducible_quartics": found, "families": sorted(set(families))}), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]))
