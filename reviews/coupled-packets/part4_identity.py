"""Referee check of the PART4 Delta = 10 one-variable certificate, independent route.

F_n(w) := w([n]P) as a rational function of w(P), w = (y + K)/(y - K), K^2 = B.
  * F_2 closed form (checked against PARI doubling), F_4 = F_2 o F_2;
  * F_5 determined by exact interpolation from PARI's group law: degree 25 over
    degree 25, 70 exact samples on twists y^2 = x^3 + s^2, then confirmed on 30
    further samples.
The packets (R, R, -5V) and (R, 4V, 2V) give w(R)^2 = w(5V) and
w(R) w(4V) w(2V) = 1, hence F_5 F_4^2 F_2^2 = 1 at q = w(V). The numerator is
factored over Q (PARI); it is also rewritten in Y = y(V)/K, Y = (w+1)/(w-1), and
compared with the author's degree-48 polynomial (leading coefficient 269).
Also checks that both arrays contain these two packets as actual packets.
Usage: python3 -B part4_identity.py
"""
import cypari2

pari = cypari2.Pari()
pari.allocatemem(400 * 10**6)

PACKETS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)]
ARRAYS = [
    [(2, -2), (2, -2), (0, -5), (1, 0), (0, 4), (-1, -2), (0, 1), (0, 2), (-2, 6)],
    [(1, 0), (1, 0), (10, 10), (-8, -8), (0, 1), (4, 3), (-4, -4), (-2, -2), (-9, -8)],
]
VS = [(0, 1), (-2, -2)]


def samples(n, count):
    out = {}
    for s in range(2, 400):
        E = pari.ellinit([0, s * s])
        for P in pari.ellratpoints(E, 30):
            if len(P) != 2 or P[1] in (s, -s) or P[0] == 0 or P[1] == 0:
                continue
            R = pari.ellmul(E, P, n)
            if len(R) != 2 or R[1] in (s, -s):
                continue
            wq = (P[1] + s) / (P[1] - s)
            out.setdefault(wq, (R[1] + s) / (R[1] - s))
            if len(out) >= count:
                return list(out.items())
    return list(out.items())


def interpolate(n, deg, fit, check):
    data = samples(n, fit + check)
    assert len(data) >= fit + check, len(data)
    rows = [[wq ** i for i in range(deg + 1)] + [-wr * wq ** i for i in range(deg + 1)] for wq, wr in data[:fit]]
    M = pari.matrix(len(rows), 2 * deg + 2, [x for r in rows for x in r])
    K = pari.matker(M)
    assert int(pari.matsize(K)[1]) == 1
    col = [K[i, 0] for i in range(2 * deg + 2)]
    w = pari("w")
    N = sum(col[i] * w ** i for i in range(deg + 1))
    D = sum(col[deg + 1 + i] * w ** i for i in range(deg + 1))
    g = pari.gcd(N, D)
    N, D = N / g, D / g
    for wq, wr in data[fit:]:
        assert pari.substpol(N, "w", wq) / pari.substpol(D, "w", wq) == wr
    return N / D


def main():
    for A, V in zip(ARRAYS, VS):
        R = A[0]
        assert A[1] == R
        need1 = sorted([R, R, (-5 * V[0], -5 * V[1])])
        need2 = sorted([R, (4 * V[0], 4 * V[1]), (2 * V[0], 2 * V[1])])
        packs = [sorted(A[i] for i in p) for p in PACKETS]
        assert need1 in packs and need2 in packs
    print("both arrays contain the packets (R,R,-5V) and (R,4V,2V)")
    w = pari("w")
    F2 = (2 * w - 1) ** 3 / (w * (2 - w) ** 3)
    for wq, wr in samples(2, 15):
        assert pari.substpol(F2, "w", wq) == wr
    F4 = pari.substpol(F2, "w", F2)
    F4i = interpolate(4, 16, 40, 10)
    assert pari.simplify(F4 - F4i) == 0
    print("F_2 closed form and F_4 = F_2 o F_2 confirmed by PARI group law")
    F5 = interpolate(5, 25, 70, 30)
    print("F_5 interpolated: degrees", int(pari.poldegree(pari.numerator(F5))), "/",
          int(pari.poldegree(pari.denominator(F5))))
    G = F5 * F4 ** 2 * F2 ** 2 - 1
    num = pari.numerator(G)
    num = num / pari.content(num)
    fac = pari.factor(num)
    print("numerator in w: degree", int(pari.poldegree(num)), "factors:",
          [(int(pari.poldegree(fac[i, 0])), int(fac[i, 1])) for i in range(int(pari.matsize(fac)[0]))])
    # in Y: w = (Y+1)/(Y-1)
    Y = pari("Y")
    GY = pari.substpol(G, "w", (Y + 1) / (Y - 1))
    numY = pari.numerator(pari.simplify(GY))
    numY = numY / pari.content(numY)
    if pari.pollead(numY) < 0:
        numY = -numY
    facY = pari.factor(numY)
    degs = [(int(pari.poldegree(facY[i, 0])), int(facY[i, 1])) for i in range(int(pari.matsize(facY)[0]))]
    print("numerator in Y: degree", int(pari.poldegree(numY)), "leading coefficient", pari.pollead(numY),
          "factors (degree, multiplicity):", degs)
    small = [str(facY[i, 0]) for i in range(int(pari.matsize(facY)[0])) if int(pari.poldegree(facY[i, 0])) <= 2]
    print("factors of degree <= 2 in Y:", small)


if __name__ == "__main__":
    main()
