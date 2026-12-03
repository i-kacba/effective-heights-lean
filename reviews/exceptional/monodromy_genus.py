"""Geometric genus and irreducibility of a plane curve f(a, b) = 0 by numerical monodromy.

Independent of any normalisation or Puiseux code.  Project to the a-line.  The
critical values (zeros of the b-discriminant and of the leading coefficient)
are computed exactly as an integer polynomial and then numerically.  Roots in
b are tracked along explicit loops from one base point around every critical
value and around infinity, which gives permutations of the n sheets.
  * The group they generate is transitive  <=>  f is absolutely irreducible.
  * For an irreducible curve, Riemann-Hurwitz for the normalisation gives
    2g - 2 = -2n + sum_k (n - #cycles(sigma_k)),
    where k runs over the finite critical values and infinity.
Tracking is adaptive: a step is accepted only if every root moves less than a
third of the minimal root separation.  Validated on curves of known genus.
"""

import cmath
import sys

import mpmath as mp
import numpy as np
from sympy import Poly, discriminant, symbols, factor_list, degree

a, b = symbols('a b')


def critical_values(f):
    P = Poly(f, b)
    n = P.degree()
    disc = Poly(discriminant(f, b), a)
    lead = Poly(P.LC(), a)
    crit = []
    mp.mp.dps = 60
    for poly in (disc, lead):
        if poly.degree() <= 0:
            continue
        sqfree = Poly(1, a)
        for fac, _ in factor_list(poly.as_expr())[1]:
            fp = Poly(fac, a)
            if fp.degree() > 0:
                sqfree = sqfree * fp
        coeffs = [int(c) for c in sqfree.all_coeffs()]
        roots = mp.polyroots(coeffs, maxsteps=500, extraprec=400)
        crit += [complex(r) for r in roots]
    # deduplicate
    out = []
    for z in crit:
        if all(abs(z - w) > 1e-9 for w in out):
            out.append(z)
    return n, out


def make_evaluator(f):
    P = Poly(f, b)
    coeffs = [Poly(c, a) for c in P.all_coeffs()]
    coeff_lists = [[complex(int(x)) for x in c.all_coeffs()] for c in coeffs]

    def roots_at(z):
        cs = [np.polyval(cl, z) for cl in coeff_lists]
        r = np.roots(cs)
        # Newton polish
        dcs = np.polyder(cs)
        for _ in range(3):
            r = r - np.polyval(cs, r) / np.polyval(dcs, r)
        return r
    return roots_at


def track(roots_at, path_points, start_roots):
    """Follow the sheets along a polyline; return the final roots in start order."""
    current = np.array(start_roots)
    for z0, z1 in zip(path_points[:-1], path_points[1:]):
        t, h = 0.0, 1.0 / 64
        while t < 1.0 - 1e-15:
            h = min(h, 1.0 - t)
            z = z0 + (z1 - z0) * (t + h)
            new = roots_at(z)
            sep = min(abs(x - y) for i, x in enumerate(current) for y in current[i + 1:])
            # match greedily by distance
            order, used = [], set()
            ok = True
            for x in current:
                d = [abs(x - y) if j not in used else 1e300 for j, y in enumerate(new)]
                j = int(np.argmin(d))
                if d[j] > sep / 3:
                    ok = False
                    break
                used.add(j)
                order.append(j)
            if not ok:
                h /= 2
                if h < 1e-12:
                    raise RuntimeError('step underflow')
                continue
            current = new[order]
            t += h
            h = min(2 * h, 1.0 / 16)
    return current


def permutation(start, end):
    return [int(np.argmin([abs(e - s) for s in start])) for e in end]


def cycles(perm):
    seen, count = set(), 0
    for i in range(len(perm)):
        if i in seen:
            continue
        count += 1
        j = i
        while j not in seen:
            seen.add(j)
            j = perm[j]
    return count


def orbit_count(perms, n):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for p in perms:
        for i, j in enumerate(p):
            parent[find(i)] = find(j)
    return len({find(i) for i in range(n)})


def genus(f, base=None, verbose=False):
    n, crit = critical_values(f)
    roots_at = make_evaluator(f)
    if base is None:
        base = complex(0.3173, -0.2719) * (1 + max([abs(z) for z in crit] + [1]))
    start = roots_at(base)
    perms, ram = [], 0
    R = 3 * (1 + max(abs(z) for z in crit))
    for k, zc in enumerate(crit):
        others = [abs(zc - w) for w in crit if w != zc]
        r = 0.3 * min(others) if others else 0.5
        r = min(r, 0.5)
        entry = zc + r * (base - zc) / abs(base - zc)
        circle = [zc + (entry - zc) * cmath.exp(2j * cmath.pi * s / 64) for s in range(65)]
        path = [base, entry] + circle[1:] + [base]
        end = track(roots_at, path, start)
        p = permutation(start, end)
        perms.append(p)
        ram += n - cycles(p)
    # infinity: large circle from the base point
    entry = R * base / abs(base)
    circle = [entry * cmath.exp(2j * cmath.pi * s / 256) for s in range(257)]
    end = track(roots_at, [base, entry] + circle[1:] + [base], start)
    pinf = permutation(start, end)
    ram += n - cycles(pinf)
    orbits = orbit_count(perms + [pinf], n)
    g2 = -2 * n + ram
    assert g2 % 2 == 0
    return dict(sheets=n, critical=len(crit), orbits=orbits, genus=g2 // 2 + 1)


if __name__ == '__main__':
    tests = {
        'smooth cubic (genus 1)': b**2 - a**3 - a - 1,
        'nodal cubic (genus 0)': b**2 - a**3 - a**2,
        'Fermat quartic (genus 3)': a**4 + b**4 + 1,
        'Fermat sextic (genus 10)': a**6 + b**6 + 1,
        'y^2 = x^5 + 1 (genus 2)': b**2 - a**5 - 1,
    }
    for name, f in tests.items():
        print(name, genus(f))
