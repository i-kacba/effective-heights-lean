"""Numerical probe of the complex-place term behind the Eisenstein floor constant 0.484.

PART2 §1 item 4 subtracts 0.484 for nonidentity Eisenstein words; the Part 1 referee
derived 0.676 from Xi_3 >= -(log 3)/4 and Xi_C >= -log(10/3)/3. Since Xi_2 >= 0 and
Xi_v = 0 at p >= 5, the constant 0.484 needs inf over complex t of e_C(t) + Xi_C(t)
to be at least -(0.484 - (log 3)/4) = -0.2093. Formulas are those of SPEC §1 at the
complex place (ordinary modulus, weight one). This is a numerical observation only.

Run from the repository root:  nice -n 19 python3 -B reviews/gram-cone/p23_complex_floor.py
"""
import cmath
from math import log


def psi_and_step(U, W):
    A = U * (U - 8 * W) ** 3
    B = 64 * W * (U + W) ** 3
    n0 = max(abs(U), abs(W))
    n1 = max(abs(A), abs(B))
    return log(n1 / (64 * n0 ** 4)) / 6, (A / n1, B / n1)


def xi(t, depth=40):
    U, W = (complex(t), 1.0 + 0j) if abs(t) <= 1 else (1.0 + 0j, 1 / complex(t))
    total = 0.0
    for m in range(depth):
        p, (U, W) = psi_and_step(U, W)
        total += p / 4 ** (m + 1)
    return total


def e(t):
    return max(0.0, log(abs(t))) / 6 if t != 0 else 0.0


if __name__ == "__main__":
    best_xi = (1e9, None)
    best_sum = (1e9, None)
    # polar grid in log|t| and arg t, then local refinement
    for i in range(-400, 401):
        r = 10 ** (i / 80)
        for k in range(360):
            t = r * cmath.exp(2j * cmath.pi * k / 360)
            x = xi(t)
            if x < best_xi[0]:
                best_xi = (x, t)
            if x + e(t) < best_sum[0]:
                best_sum = (x + e(t), t)
    for label, (val, t0) in (("Xi_C", best_xi), ("e_C + Xi_C", best_sum)):
        step = abs(t0) * 0.01 + 1e-6
        t = t0
        for _ in range(60):
            cands = [t + step * cmath.exp(2j * cmath.pi * k / 8) for k in range(8)] + [t]
            f = (lambda z: xi(z)) if label == "Xi_C" else (lambda z: xi(z) + e(z))
            t = min(cands, key=f)
            val = f(t)
            step *= 0.7
        print(f"inf {label} ~ {val:.6f} at t ~ {t:.6f}")
    print("needed for 0.484:", -(0.484 - log(3) / 4))
    print("Part 1 referee's bound -log(10/3)/3 =", -log(10 / 3) / 3)
