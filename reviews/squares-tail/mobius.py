"""Referee's numerical check of claim (ii) of squares/tail/REPORT.md for q = 3, 5:
the subgroup of PGL_2(C) preserving the branch set of C_q -> P^1_t (as a set,
colours ignored) has order exactly 8.  Since every automorphism of C_q preserves
the unique degree-8 pencil, its image on the t-line lies in this stabiliser,
so |Aut C_q| <= 8 * 8 = 64.

Branch points: the 12(q^2-1) roots of Q(u) = (1-u^4)^N0 P(x(u)), x(u) =
2u^2/(i(1-u^4)), u = (t-i)/(t+i), P = P_-1 P_0 P_1 (x([q]P) from PARI's ellxn).
Search: every ordered triple of distinct branch points (a', b', c') as the image
of a fixed triple (a, b, c); keep the Mobius map if it sends two further test
points into the set, then confirm on the whole set.
Needs numpy and cypari2.  Run: python3 -I mobius.py
"""
import numpy as np
import cypari2

pari = cypari2.Pari()
pari.set_real_precision(60)


def branch_points(q):
    pari(f"E = ellinit([-1,0]); NB = ellxn(E, {q}); N = NB[1]; B = NB[2]; r = {q}^2;")
    pari("P = prod(j = -1, 1, ((2*x + j)*B - N)/(x + j)); Pe = substpol(P, x^2, y); N0 = 3*(r - 1);")
    pari("Qu = sum(k = 0, poldegree(Pe), polcoeff(Pe, k)*(-4*u^4)^k*(1 - u^4)^(N0 - 2*k));")
    assert int(pari("poldegree(gcd(Qu, Qu'))")) == 0
    roots = pari("polroots(Qu)")
    return np.array([complex(z) for z in roots])


def mobius_from_triples(a, b, c, a2, b2, c2):
    """matrix sending a,b,c to a2,b2,c2 (all finite, distinct)"""
    def to_std(p, q_, r):  # sends p,q,r to 0, oo, 1
        return np.array([[r - q_, -p * (r - q_)], [r - p, -q_ * (r - p)]], dtype=complex)
    M1 = to_std(a, b, c)
    M2 = to_std(a2, b2, c2)
    return np.linalg.inv(M2) @ M1


def apply(M, z):
    return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])


def in_set(w, S, tol=1e-7):
    d = np.abs(w[:, None] - S[None, :]) / (1 + np.abs(S[None, :]))
    return d.min(axis=1) < tol


for q in (3, 5):
    S = branch_points(q)
    n = len(S)
    assert n == 12 * (q * q - 1)
    a, b, c, d, e = S[0], S[1], S[2], S[3], S[4]
    lam_d = ((d - a) * (b - c)) / ((d - c) * (b - a))
    lam_e = ((e - a) * (b - c)) / ((e - c) * (b - a))
    found = []
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a2, b2 = S[i], S[j]
            mask = np.ones(n, bool)
            mask[[i, j]] = False
            c2 = S[mask]
            # image of d: cross-ratio (w; a2, b2, c2) = lam_d
            wd = (a2 * (b2 - c2) - lam_d * c2 * (b2 - a2)) / ((b2 - c2) - lam_d * (b2 - a2))
            ok = in_set(wd, S)
            if not ok.any():
                continue
            we = (a2 * (b2 - c2[ok]) - lam_e * c2[ok] * (b2 - a2)) / ((b2 - c2[ok]) - lam_e * (b2 - a2))
            ok2 = in_set(we, S)
            for c2v in c2[ok][ok2]:
                M = mobius_from_triples(a, b, c, a2, b2, c2v)
                if in_set(apply(M, S), S).all():
                    found.append(M / np.sqrt(np.linalg.det(M)))
    print(f"q={q}: {n} branch points; Mobius maps preserving the set: {len(found)}")
    assert len(found) == 8
    # the eight maps are the dihedral group u -> i^k u, u -> i^k / u
    for M in found:
        w = apply(M, np.array([0.3 + 0.1j]))[0]
        z = 0.3 + 0.1j
        assert min(abs(w - 1j ** k * z) for k in range(4)) < 1e-8 or \
            min(abs(w - 1j ** k / z) for k in range(4)) < 1e-8
print("ALL PASS: the set stabiliser is the dihedral group of order 8 for q = 3, 5")
