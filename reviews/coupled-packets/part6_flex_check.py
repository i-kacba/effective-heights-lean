"""Referee recomputation of the last two C3 leaves at Delta = 5 (PART6 section 2).

Independent of part6_flex.py / part6_flex.gp: multiplication maps F_n(w), w = f(V),
are interpolated exactly from PARI's group law (part4_identity.interpolate), the flex
translation is f(P+T) = 1/(1-f(P)) (checked numerically in this review), and every
reading is derived from the board by the incidence relations, which are asserted here.
Each record gives two collinear triples; the ordinate eliminant
27(e3 + e1)^2 = e2(e2 + 9) in Y-normalised ordinates gives two polynomials in
Y = y(V)/sqrt(B); prints their degrees and the degree of their gcd.
Usage: python3 -B part6_flex_check.py
"""
from part4_identity import interpolate, pari

RECORDS = (
    ((1, 0, 0), (0, 5, 0), (-1, 3, 1), (-1, -1, 2), (-1, 1, 0), (1, -4, 2), (-1, 3, 2), (0, -4, 1), (0, -3, 1)),
    ((1, 0, 0), (0, 5, 0), (-1, 3, 2), (-1, -1, 1), (-1, -1, 2), (1, -4, 1), (-1, 1, 0), (0, -4, 2), (0, -3, 2)),
)


def sub(*vs):
    a, b, t = vs[0]
    for v in vs[1:]:
        a, b, t = a - v[0], b - v[1], t - v[2]
    return (a, b, t % 3)


def add(*vs):
    return (sum(v[0] for v in vs), sum(v[1] for v in vs), sum(v[2] for v in vs) % 3)


def translate(r, t):
    for _ in range(t % 3):
        r = 1 / (1 - r)
    return r


def eliminant(readings):
    Ys = [(r + 1) / (r - 1) for r in readings]
    e1 = sum(Ys)
    e2 = Ys[0] * Ys[1] + Ys[0] * Ys[2] + Ys[1] * Ys[2]
    e3 = Ys[0] * Ys[1] * Ys[2]
    G = 27 * (e3 + e1) ** 2 - e2 * (e2 + 9) ** 2
    GY = pari.substpol(G, "w", (pari("Y") + 1) / (pari("Y") - 1))
    num = pari.numerator(GY)
    return num / pari.content(num)


def main():
    w = pari("w")
    F2 = (2 * w - 1) ** 3 / (w * (2 - w) ** 3)
    F3 = interpolate(3, 9, 25, 10)
    F4 = pari.substpol(F2, "w", F2)
    F5 = interpolate(5, 25, 70, 30)
    V = (0, 1, 0)
    for idx, Z in enumerate(RECORDS, 1):
        t = Z[7][2]
        assert Z[1] == (0, 5, 0) and Z[7] == (0, -4, t) and Z[8] == (0, -3, t)
        q = F5
        b = translate(1 / F4, t)            # f(-4V + tT)
        c = translate(1 / F3, t)            # f(-3V + tT)
        w4 = 1 / (q * b)                    # middle column (1,4,7)
        w6 = 1 / (b * c)                    # last row (6,7,8)
        if idx == 1:
            assert Z[2] == sub(Z[6], (0, 0, 1))
            w2 = 1 - b * c                  # f(Z6 - T) = (w6 - 1)/w6
            w0 = 1 / (q * w2)               # first row
            w3 = q * w2 * b * c             # first column
            second = (w0, w4, 1 / w)        # Z0 + Z4 - V = O
            assert sub(add(Z[0], Z[4]), V) == (0, 0, 0)
        else:
            assert Z[3] == sub(Z[4], (0, 0, 1))
            w3 = 1 - q * b                  # f(Z4 - T)
            w0 = b * c / w3                 # first column, with w6
            w2 = w3 / (q * b * c)           # first row
            second = (w0, w6, 1 / w)        # Z0 + Z6 - V = O
            assert sub(add(Z[0], Z[6]), V) == (0, 0, 0)
        assert sub(Z[3], Z[7], Z[2]) == (0, 0, 0)
        first = (w3, 1 / b, 1 / w2)         # Z3 - Z7 - Z2 = O
        P1, P2 = eliminant(first), eliminant(second)
        g = pari.gcd(P1, P2)
        print(f"record {idx}: degrees {int(pari.poldegree(P1))}, {int(pari.poldegree(P2))}; gcd degree {int(pari.poldegree(g))}")


if __name__ == "__main__":
    main()
