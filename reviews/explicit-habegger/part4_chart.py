"""Referee checks of the algebraic identities in PART4 section 1 (plane chart and two-torsion reduction).

1. With b = 1 + t(a - 1) and b^2 - 1 = z^3 (a^2 - 1): a (t^2 - z^3) = t^2 - 2t + z^3, and t^2 = z^3 forces t in {0, 1}.
2. On y^2 = x^3 + 1, translation by T2 = (-1, 0) sends y to -3y/(1 + x)^2 (chord law), as used for the order-two offsets.
3. Norm of A + Bx + Cx^2 in Q[x]/(x^3 - g): A^3 + g B^3 + g^2 C^3 - 3 g A B C.
Run: python part4_chart.py   (needs sympy)
"""
from sympy import symbols, simplify, expand, Matrix, solve, factor

a, b, t, z = symbols("a b t z")
eq = expand((1 + t*(a - 1))**2 - 1 - z**3*(a**2 - 1))
# divide by (a - 1): the chart excludes a = 1
lhs = simplify(eq/(a - 1))
assert simplify(lhs - (a*(t**2 - z**3) - (t**2 - 2*t + z**3))) == 0
print("1. b^2 - 1 = z^3(a^2 - 1) with b = 1 + t(a-1) gives a(t^2 - z^3) = t^2 - 2t + z^3 (after dividing by a - 1)")
assert set(solve(expand((t**2 - 2*t + z**3).subs(z**3, t**2)), t)) == {0, 1}
print("   t^2 = z^3 forces 2t^2 - 2t = 0, i.e. t in {0, 1}")

x, y = symbols("x y")
# chord through P = (x, y) and T2 = (-1, 0) on y^2 = x^3 + 1
lam = (y - 0)/(x + 1)
x3 = lam**2 - x - (-1)
y3 = lam*(x - x3) - y
target = -3*y/(1 + x)**2
diff = simplify(expand((y3 - target)*(x + 1)**3).subs(y**3, y*(x**3 + 1)).subs(y**2, x**3 + 1))
assert simplify(diff) == 0, diff
print("2. y(P + T2) = -3y/(1 + x)^2 on y^2 = x^3 + 1 with T2 = (-1, 0): ok")

A, B, C, g = symbols("A B C g")
# multiplication-by-element matrix in basis 1, x, x^2 of Q[x]/(x^3 - g)
Mx = Matrix([[A, g*C, g*B], [B, A, g*C], [C, B, A]])
assert expand(Mx.det() - (A**3 + g*B**3 + g**2*C**3 - 3*g*A*B*C)) == 0
print("3. norm A^3 + g B^3 + g^2 C^3 - 3gABC: ok")
