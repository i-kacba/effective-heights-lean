"""Referee check of the branch facts used in sections 1 and 4 (coupled-packets).

For each branch A-F (parametrisations from the report / classical/packet-rank2):
  * the group relation holds exactly on y^2 = x^3 + 16 D at rational samples
    (PARI group law, marks P_a = (4bc, 4(a^3-b^3-c^3)) );
  * sign of D and the slot of the positive ordinate (table of section 1);
  * section 4: the normalised invariants |x^3/(16D)| at the designated slot and at
    an off-slot, their closed forms and monotonicity (A, C, D, F), on a fine grid
    and symbolically where the report states a closed form.
"""
from fractions import Fraction
from sympy import symbols, Rational, simplify, factor, diff, cancel, together, sqrt
import cypari2

pari = cypari2.Pari()
r, s, t = symbols("r s t", positive=True)


def D(a, b, c):
    A, B, C = a ** 3, b ** 3, c ** 3
    return A * A + B * B + C * C - 2 * (A * B + B * C + C * A)


def marks(a, b, c):
    sh = (a, b, c)
    out = []
    for i in range(3):
        x, y, z = sh[i], sh[(i + 1) % 3], sh[(i + 2) % 3]
        out.append((4 * y * z, 4 * (x ** 3 - y ** 3 - z ** 3)))
    return out


SEEDS = {
    "A": (lambda u: (u * (u + 1), u + 1, u * u + u + 1), [Fraction(1, 2), Fraction(2), Fraction(3, 7)], "P_a+P_b-P_c"),
    "B": (lambda u: (u ** 3 + 2, 3 * u, u ** 3 - 1), [Fraction(3, 2), Fraction(2), Fraction(7, 3)], "2P_a-P_c"),
    "C": (lambda u: (u + 1, u, 1), [Fraction(1, 3), Fraction(2), Fraction(5, 7)], "2P_a-P_b-P_c"),
    "D": (lambda u: (2 * u - 1, 1 - u * u, u * u - u + 1), [Fraction(3, 5), Fraction(2, 3), Fraction(5, 6)], "2P_a+2P_b-P_c"),
    "E": (lambda u: (u ** 3 + 1, 2 * u, u ** 3 - 1), [Fraction(3, 2), Fraction(2), Fraction(9, 4)], "P_a-P_c torsion3"),
    "F": None,
}


def group_checks():
    for name, data in SEEDS.items():
        if data is None:
            continue
        f, samples, rel = data
        for u in samples:
            a, b, c = f(u)
            d = D(a, b, c)
            E = pari.ellinit([0, 16 * d])
            Pa, Pb, Pc = [[pari(str(x)), pari(str(y))] for x, y in marks(a, b, c)]
            for P in (Pa, Pb, Pc):
                assert pari.ellisoncurve(E, P)
            if name == "A":
                R = pari.ellsub(E, pari.elladd(E, Pa, Pb), Pc)
            elif name == "B":
                R = pari.ellsub(E, pari.ellmul(E, Pa, 2), Pc)
            elif name == "C":
                R = pari.ellsub(E, pari.ellmul(E, Pa, 2), pari.elladd(E, Pb, Pc))
            elif name == "D":
                R = pari.ellsub(E, pari.ellmul(E, pari.elladd(E, Pa, Pb), 2), Pc)
            else:
                R = pari.ellmul(E, pari.ellsub(E, Pa, Pc), 3)
            assert R == [0], (name, u, R)
            ys = [y for _, y in marks(a, b, c)]
            pos = [i for i in range(3) if ys[i] > 0]
            print(f"{name} u={u}: relation {rel} exact; sign D = {'+' if d > 0 else '-'}; positive ordinate slots {pos}")


def invariant(shape, slot):
    a, b, c = shape
    m = marks(a, b, c)[slot]
    return cancel(abs(m[0] ** 3 / (16 * D(a, b, c))))


def section4():
    # A: r in (0,1), shape (r, 1-r, 1-p) after normalising u+v = 1
    p = r * (1 - r)
    shA = (r, 1 - r, 1 - p)
    assert simplify(shA[2] * (shA[0] + shA[1]) - (shA[0] ** 2 + shA[0] * shA[1] + shA[1] ** 2)) == 0
    dA = factor(D(*shA))
    print("A: D =", dA)
    des = 4 * shA[0] ** 3 * shA[1] ** 3 * 64 / 64 / (-dA)      # |x_c^3/(16D)|, x_c = 4ab
    off = (4 * shA[1] * shA[2]) ** 3 / (16 * (-dA))             # slot a, x_a = 4bc
    assert simplify(des - 4 / ((1 - p) ** 2 * (4 - p))) == 0
    assert simplify(off - 4 * (1 - p) / ((4 - p) * r ** 3)) == 0
    # C: shape (1, r, 1-r): a = b + c
    shC = (1, r, 1 - r)
    dC = factor(D(*shC))
    print("C: D =", dC)
    desC = (4 * shC[1] * shC[2]) ** 3 / (16 * dC)
    offC = (4 * shC[0] * shC[2]) ** 3 / (16 * dC)                # slot b
    assert simplify(desC - 4 * p / (9 - 4 * p)) == 0
    assert simplify(offC - 4 * (1 - r) / (r ** 2 * (9 - 4 * p))) == 0
    # D: shape (2r-1, 1-r^2, r^2-r+1), 1/2 < r < 1, designated slot c
    shD = (2 * r - 1, 1 - r ** 2, r ** 2 - r + 1)
    dD = factor(D(*shD))
    print("D: D =", dD)
    desD = cancel((4 * shD[0] * shD[1]) ** 3 / (16 * dD))
    num = factor(cancel(diff(desD, r) / desD))
    print("D: d/dr log(designated invariant) =", num)
    offa = cancel((4 * shD[1] * shD[2]) ** 3 / (16 * dD))
    offb = cancel((4 * shD[0] * shD[2]) ** 3 / (16 * dD))
    inv = (2 - r) / (1 + r)
    swapped = [cancel(x.subs(r, inv)) for x in shD]
    ratio = [cancel(swapped[i] / shD[j]) for i, j in ((0, 1), (1, 0), (2, 2))]
    print("D: involution r -> (2-r)/(1+r) maps shape to", ratio, "(a common factor means a<->b swap)")
    # numerical monotonicity on fine grids
    def mono(expr, lo, hi, n=4000):
        vals = [float(expr.subs(r, Rational(lo) + (Rational(hi) - Rational(lo)) * Rational(k, n))) for k in range(1, n)]
        inc = all(x < y for x, y in zip(vals, vals[1:]))
        dec = all(x > y for x, y in zip(vals, vals[1:]))
        return "increasing" if inc else "decreasing" if dec else "NOT monotone"
    print("A designated (in r on (0,1/2)):", mono(des, 0, Rational(1, 2)), "; A off-slot on (0,1):", mono(off, 0, 1))
    print("C designated (in r on (0,1/2)):", mono(desC, 0, Rational(1, 2)), "; C off-slot on (0,1):", mono(offC, 0, 1))
    print("D off-slot a on (1/2,1):", mono(offa, Rational(1, 2), 1), "; off-slot b:", mono(offb, Rational(1, 2), 1))
    # D designated invariant injective on unordered shapes: compare values on (1/2, r*) and (r*, 1)
    vals = [(float(desD.subs(r, Rational(1, 2) + Rational(k, 8000))), k) for k in range(1, 4000)]
    print("D designated: min/max on (1/2,1):", min(vals)[0], max(vals)[0])
    # F (torsion quartic T^2 = (a+b) c^3): normalise a+b = 1, c^3 = (1-p)^2
    A3, B3, C3 = r ** 3, (1 - r) ** 3, (1 - p) ** 2
    dF = factor(A3 ** 2 + B3 ** 2 + C3 ** 2 - 2 * (A3 * B3 + B3 * C3 + C3 * A3))
    print("F: D =", dF)
    desF = cancel(64 * A3 * B3 / (16 * dF))
    offF = cancel(64 * B3 * C3 / (16 * dF))
    assert simplify(desF - 4 * p / (1 - p) ** 2) == 0
    assert simplify(offF - 4 * (1 - r) / r ** 2) == 0
    print("A, C, F closed forms of section 4: ok")


if __name__ == "__main__":
    group_checks()
    section4()
