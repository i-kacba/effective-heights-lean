"""Referee's independent genus computation for full-support relation curves, by numerical
monodromy (claim (i) of squares/fibrations/FULL-SUPPORT.md).

The plane polynomial K(d, s) (fs_plane.py, own code) is even in d.  U is the curve
G(T, s) = 0 with T = d^2 (the quotient by the CM reflection d -> -d), B the curve
K(d, s) = 0 (the plane curve), C the double cover of B given by the ordinate
y_0^2 = x_0^3 - x_0 = (1 - d^2)/d^3 (the signed curve: it separates P from -P).

For the projection U -> P^1_T of degree n = deg_s G, the local monodromy at every
root of the square-free discriminant and at T = oo is computed by tracking the n
roots in s around a small circle (adaptive steps, chordal matching).  Then
    g(U) = 1 - n + (1/2) sum_b (n - cycles_b),
B -> P^1_d is the pull-back by d -> d^2 (branch points +-sqrt(b); at d = 0, oo the
square of the local permutation), and C -> B is ramified exactly at the places of B
over d = 0, +-1, oo of odd ramification index (where d(1 - d^2) has odd order).
No genus formula, singularity analysis or fixed-point count of the report is used.

Run: python3 -I fs_monodromy.py a b c                 (one process; needs python-flint, cypari2)
     python3 -I fs_monodromy.py a b c J N CACHE        (share J of N, resumable checkpoint in CACHE)
     python3 -I fs_monodromy.py a b c combine N CACHE  (genera from the N shares)
"""
import os
import sys
import time
import cypari2
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from fs_plane import plane

pari = cypari2.Pari()
pari.allocatemem(800 * 10**6)
pari.set_real_precision(int(__import__("os").environ.get("FS_PREC", "60")))

pari('read("%s")' % __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "fs_monodromy.gp"))


def to_gp(K):
    terms = K.to_dict()
    parts = []
    for (i, j), c in terms.items():
        assert i % 2 == 0
        parts.append(f"({int(c)})*y^{i//2}*x^{j}")
    return pari(" + ".join(parts))


def roots_of_discriminant(profile):
    K, removed = plane(profile)
    G = to_gp(K)                                # x = s (fibre), y = T = d^2 (base)
    n = int(pari.poldegree(G, "x"))
    R = pari.polresultant(G, pari.deriv(G, "x"), "x")
    Rs = R / pari.gcd(R, pari.deriv(R))
    return G, n, int(pari.poldegree(R)), list(pari.polroots(Rs))


def run_part(profile, part, parts, cache):
    """local monodromy at the discriminant roots k with k = part mod parts (k = -1: infinity);
    results are appended to a checkpoint file, so an interrupted run resumes"""
    t0 = time.time()
    G, n, degR, bs = roots_of_discriminant(profile)
    print(f"{profile}: n = {n}, discriminant degree {degR}, distinct roots {len(bs)} "
          f"(part {part}/{parts}, {time.time()-t0:.0f}s)", flush=True)
    path = os.path.join(cache, "%d_%d_%d.part%d" % (*profile, part))
    done = set()
    if os.path.exists(path):
        done = {int(line.split()[0]) for line in open(path)}
    todo = ([-1] if part == 0 else []) + [k for k in range(len(bs)) if k % parts == part]
    todo = [k for k in todo if k not in done]
    with open(path, "a") as out:
        for k in todo:
            if k == -1:
                b, r = 0, 2 * max(abs(complex(c)) for c in bs) + 1
            else:
                b = bs[k]
                r = 0.3 * min(abs(complex(b) - complex(c)) for c in bs if c is not b)
            perm = pari('mloop')(G, b, r)
            cy = sorted((int(c) for c in pari('cyc')(perm)), reverse=True)
            z = complex(b) if k >= 0 else complex("inf")
            out.write(f"{k} {z.real!r} {z.imag!r} {' '.join(map(str, cy))}\n")
            out.flush()
    print(f"part {part}/{parts} finished ({time.time()-t0:.0f}s)", flush=True)


def combine(profile, parts, cache):
    cycles, n, cy_inf = {}, None, None
    for j in range(parts):
        for line in open(os.path.join(cache, "%d_%d_%d.part%d" % (*profile, j))):
            f = line.split()
            k, z, cy = int(f[0]), complex(float(f[1]), float(f[2])), [int(v) for v in f[3:]]
            n = sum(cy)
            if k == -1:
                cy_inf = cy
            else:
                cycles[k] = (z, cy)
    return finish(profile, n, cycles, cy_inf)


def finish(profile, n, cycles, cy_inf):
    total = sum(n - len(cy) for z, cy in cycles.values()) + (n - len(cy_inf))
    assert total % 2 == 0
    gU = 1 - n + total // 2

    def at(value):
        for z, cy in cycles.values():
            if abs(z - value) < 1e-12:
                return cy
        return [1] * n
    cy0, cy1 = at(0), at(1)

    def squared(cy):  # cycle type of the square of a permutation
        out = []
        for L in cy:
            out += [L // 2, L // 2] if L % 2 == 0 else [L]
        return out
    # B over the d-line: two copies of every finite nonzero branch point
    totB = sum(2 * (n - len(cy)) for z, cy in cycles.values() if abs(z) > 1e-12)
    totB += (n - len(squared(cy0))) + (n - len(squared(cy_inf)))
    assert totB % 2 == 0
    gB = 1 - n + totB // 2
    # C -> B: places over d in {0, oo} have index = cycle length of the square; over d = +-1
    # the cycle lengths at T = 1 (d -> d^2 unramified there), counted twice
    odd = sum(1 for L in squared(cy0) if L % 2) + sum(1 for L in squared(cy_inf) if L % 2) \
        + 2 * sum(1 for L in cy1 if L % 2)
    assert odd % 2 == 0
    gC = 2 * gB - 1 + odd // 2
    print(f"{profile}: {len(cycles)} finite branch candidates; g(U) = {gU}, g(B) = {gB}, g(C) = {gC}, "
          f"branch places of C -> B: {odd}; cycle types at T=0 {cy0[:6]}..., T=1 {cy1[:6]}..., "
          f"oo {cy_inf[:6]}...", flush=True)
    return gU, gB, gC, odd


if __name__ == "__main__":
    # fs_monodromy.py a b c                    one process, then the genera
    # fs_monodromy.py a b c PART PARTS CACHE   one share of the branch points (resumable)
    # fs_monodromy.py a b c combine PARTS CACHE
    prof = tuple(int(v) for v in sys.argv[1:4])
    if len(sys.argv) == 4:
        import tempfile
        cache = tempfile.mkdtemp()
        run_part(prof, 0, 1, cache)
        combine(prof, 1, cache)
    elif sys.argv[4] == "combine":
        combine(prof, int(sys.argv[5]), sys.argv[6])
    else:
        run_part(prof, int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
