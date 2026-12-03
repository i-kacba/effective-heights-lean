"""Referee's plane equations for full-support relations (independent of squares/effective/curves.py).

Division polynomials of E: y^2 = x^3 - x by the classical recursion (own code), the
normalised abscissae X_i = (1 + i s)/d on rows i = -1, 0, 1, and the Kummer condition
that three abscissae are those of points P1 +- P2 +- P3 = O:
    (x1 x2 + x1 x3 + x2 x3 + 1)^2 - 4 x1 x2 x3 (x1 + x2 + x3) = 0,
verified here against the group law over a finite field.  Needs python-flint.
"""
import random
from flint import fmpz_poly, fmpz_mpoly_ctx, nmod_poly

X = fmpz_poly([0, 1])
FF = X**3 - X


def divpols(n):
    """c[k] with psi_k = c[k] * y^(k even)"""
    c = [fmpz_poly([0]), fmpz_poly([1]), fmpz_poly([2]), 3*X**4 - 6*X**2 - 1,
         4*(X**6 - 5*X**4 - 5*X**2 + 1)]
    for k in range(5, n + 3):
        m = k // 2
        if k % 2:
            if m % 2 == 0:
                c.append(c[m+2]*c[m]**3*FF**2 - c[m-1]*c[m+1]**3)
            else:
                c.append(c[m+2]*c[m]**3 - c[m-1]*c[m+1]**3*FF**2)
        else:
            c.append(c[m]*(c[m+2]*c[m-1]**2 - c[m-2]*c[m+1]**2) / 2)
    return c


def mulx(n):
    """x([n]P) = N/B as coprime integer polynomials"""
    if n == 1:
        return X, fmpz_poly([1])
    c = divpols(n + 1)
    if n % 2:
        B = c[n]**2
        N = X*B - c[n-1]*c[n+1]*FF
    else:
        B = c[n]**2*FF
        N = X*B - c[n-1]*c[n+1]
    g = N.gcd(B)
    return N // g, B // g


def _check_mulx():
    p = 10007
    for n in range(1, 11):
        N, B = mulx(n)
        assert N.degree() == n*n and B.degree() == n*n - 1
        for _ in range(20):  # compare with naive group law over F_p
            while True:
                x0 = random.randrange(p)
                rhs = (x0**3 - x0) % p
                y0 = pow(rhs, (p + 1)//4, p)
                if y0*y0 % p == rhs and y0:
                    break
            P = (x0, y0)
            Qp = None
            for _ in range(n):
                Qp = _add(Qp, P, p)
            if Qp is None or int(B(x0)) % p == 0:
                continue
            assert int(N(x0)) * pow(int(B(x0)), -1, p) % p == Qp[0]


def _add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = (3*P[0]*P[0] - 1)*pow(2*P[1], -1, p) % p
    else:
        lam = (Q[1] - P[1])*pow(Q[0] - P[0], -1, p) % p
    x3 = (lam*lam - P[0] - Q[0]) % p
    return (x3, (lam*(P[0] - x3) - P[1]) % p)


def _check_kummer():
    p = 10007
    for _ in range(50):
        pts = []
        while len(pts) < 2:
            x0 = random.randrange(p)
            rhs = (x0**3 - x0) % p
            y0 = pow(rhs, (p + 1)//4, p)
            if y0*y0 % p == rhs and y0:
                pts.append((x0, y0))
        R = _add(pts[0], pts[1], p)
        if R is None:
            continue
        x1, x2, x3 = pts[0][0], pts[1][0], R[0]
        assert ((x1*x2 + x1*x3 + x2*x3 + 1)**2 - 4*x1*x2*x3*(x1 + x2 + x3)) % p == 0


CTX = fmpz_mpoly_ctx.get(("d", "s"))
D, S = CTX.gens()


def homog(poly, deg, row):
    """d^deg * poly((1 + row*s)/d)"""
    out = CTX.from_dict({})
    base = 1 + row*S
    coeffs = poly.coeffs()
    for j, cf in enumerate(coeffs):
        if cf:
            out += int(cf) * base**j * D**(deg - j)
    return out


def plane(profile):
    """the Kummer polynomial in (d, s) with all powers of d and s removed"""
    nums, dens = [], []
    for n, row in zip(profile, (-1, 0, 1)):
        N, B = mulx(n)
        nums.append(homog(N, n*n, row))
        dens.append(homog(B, n*n, row))
    a, b, c = nums
    A, B_, C = dens
    pairs = a*b*C + a*B_*c + A*b*c + A*B_*C
    total = a*B_*C + A*b*C + A*B_*c
    K = pairs**2 - 4*total*a*b*c
    removed = [0, 0]
    for k, g in enumerate((D, S)):
        while True:
            q, r = divmod(K, g)
            if r != 0:
                break
            K = q
            removed[k] += 1
    return K, removed


if __name__ == "__main__":
    _check_mulx()
    _check_kummer()
    print("division maps and Kummer relation checked against the group law over F_10007")
