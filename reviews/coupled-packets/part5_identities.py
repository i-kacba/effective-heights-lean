"""Referee checks for PART5 (independent of the author's scripts).

1. Chord ordinates: for y = m x + b meeting y^2 = x^3 + B, e1 = m^3 + 3b, e2 = 3b^2,
   e3 = b^3 - B m^3 and 27 (e3 + B e1)^2 = e2 (e2 + 9B)^2.
2. Repeated packet (R, R, J): 2 y_R y_J = x_R^3 - 2 y_R^2 and x_J^3 = x_R^6 / (2 y_R)^2;
   the normalisation R = (x, 1/2), J = (x^2, x^3 - 1/2), B = 1/4 - x^3 satisfies the trace.
3. Translation by T = (r, 0) on y^2 = x^3 - r^3: X -> (X+2)/(X-1), y -> -3 y/(X-1)^2.
4. Fermat cubic inputs: #E(F_7), #E(F_13) for y^2 = x^3 - 432, PARI rank bounds of
   y^2 = x^3 - 432 and y^2 = x^3 + 16.
5. The nine-distinct Delta = 6 record, by an independent route: multiplication maps F_n
   interpolated exactly from PARI's group law (as in part4_identity.py), readings
   w(A+2V) = 1/(u1 u5), w(3V) = u3, w(-A-5V) = u1 u5 u6 read off the board, and the
   ordinate identity of item 1; factor degrees of the numerator in Y = y(V)/sqrt(B).
Usage: python3 -B part5_identities.py
"""
import sympy as sp
import cypari2

from part4_identity import interpolate, pari

PACKETS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]
RECORD = [(1, 0), (0, 6), (-1, -3), (-1, -4), (1, 5), (1, 1), (0, -1), (-1, -2), (0, -5)]


def symbolic():
    m, b, B, x = sp.symbols("m b B x")
    X = sp.symbols("X")
    poly = sp.expand(X**3 + B - (m * X + b)**2)
    s1, s2, s3 = m**2, -2 * m * b, b**2 - B        # roots: x^3 - m^2 x^2 - 2mb x + (B - b^2)
    assert sp.expand(poly - (X**3 - s1 * X**2 + s2 * X - s3)) == 0
    e1 = sp.expand(m * s1 + 3 * b)
    e2 = sp.expand(m**2 * s2 + 2 * m * b * s1 + 3 * b**2)
    e3 = sp.expand(m**3 * s3 + m**2 * b * s2 + m * b**2 * s1 + b**3)
    assert (e1, e2, e3) == (sp.expand(m**3 + 3 * b), 3 * b**2, sp.expand(b**3 - B * m**3))
    assert sp.expand(27 * (e3 + B * e1)**2 - e2 * (e2 + 9 * B)**2) == 0
    print("1. chord ordinate symmetric functions and the eliminant verified")
    yR, xR = sp.symbols("yR xR")
    Bv = yR**2 - xR**3
    yJ = sp.solve(sp.Eq(yR**2 + 2 * yR * sp.Symbol("t") + Bv, 0), sp.Symbol("t"))[0]
    assert sp.simplify(2 * yR * yJ - (xR**3 - 2 * yR**2)) == 0
    assert sp.simplify(yJ**2 - Bv - xR**6 / (2 * yR)**2) == 0
    R, J, Bn = (x, sp.Rational(1, 2)), (x**2, x**3 - sp.Rational(1, 2)), sp.Rational(1, 4) - x**3
    for P in (R, J):
        assert sp.expand(P[1]**2 - P[0]**3 - Bn) == 0
    assert sp.expand(R[1] * R[1] + 2 * R[1] * J[1] + Bn) == 0
    print("2. repeated-packet trace, abscissa relation and normalisation verified")


def translation():
    count = 0
    for r in range(2, 60):
        if count >= 20:
            break
        E = pari.ellinit([0, -r**3])
        T = [r, 0]
        for P in pari.ellratpoints(E, 40):
            if len(P) != 2 or P[1] == 0:
                continue
            Q = pari.elladd(E, P, T)
            Xp = P[0] / r
            assert Q[0] / r == (Xp + 2) / (Xp - 1)
            assert Q[1] == -3 * P[1] / (Xp - 1)**2
            count += 1
    print(f"3. translation by the two-torsion point verified on {count} rational points")


def fermat():
    E = pari.ellinit([0, -432])
    print("4. #E(F_7), #E(F_13) for y^2 = x^3 - 432:", pari.ellcard(E, 7), pari.ellcard(E, 13))
    for a6 in (-432, 16):
        print("   ellrank bounds y^2 = x^3 +", a6, ":", pari.ellrank(pari.ellinit([0, a6]))[:2])


def nine_distinct():
    lab = {i: v for i, v in enumerate(RECORD)}
    A, V = (1, 0), (0, 1)
    # readings used: last row (-V, -A-2V, -5V) and middle column (6V, A+5V, -A-2V)
    assert [lab[i] for i in PACKETS[2]] == [(0, -1), (-1, -2), (0, -5)]
    assert [lab[i] for i in PACKETS[4]] == [(0, 6), (1, 5), (-1, -2)]
    w = pari("w")
    F2 = (2 * w - 1)**3 / (w * (2 - w)**3)
    F3 = interpolate(3, 9, 25, 10)
    F5 = interpolate(5, 25, 70, 30)
    F6 = pari.substpol(F2, "w", F3)
    u1, u3, u5, u6 = w, F3, F5, F6
    readings = [1 / (u1 * u5), u3, u1 * u5 * u6]      # A+2V, 3V, -A-5V (sum O)
    Ys = [(r + 1) / (r - 1) for r in readings]
    e1 = Ys[0] + Ys[1] + Ys[2]
    e2 = Ys[0] * Ys[1] + Ys[0] * Ys[2] + Ys[1] * Ys[2]
    e3 = Ys[0] * Ys[1] * Ys[2]
    G = 27 * (e3 + e1)**2 - e2 * (e2 + 9)**2           # normalised by y = K Y, B = K^2
    Y = pari("Y")
    GY = pari.substpol(G, "w", (Y + 1) / (Y - 1))
    num = pari.numerator(GY)
    num = num / pari.content(num)
    fac = pari.factor(num)
    rows = [(int(pari.poldegree(fac[i, 0])), int(fac[i, 1]), str(fac[i, 0]) if pari.poldegree(fac[i, 0]) <= 2 else "")
            for i in range(int(pari.matsize(fac)[0]))]
    print("5. nine-distinct record: numerator degree", int(pari.poldegree(num)), "factors (degree, multiplicity, small factor):", rows)


if __name__ == "__main__":
    symbolic()
    translation()
    fermat()
    nine_distinct()
