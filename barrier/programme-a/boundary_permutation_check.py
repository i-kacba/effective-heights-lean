"""Verify the transverse mod-7 boundary branch at the identity permutation."""

from sympy import Matrix, Poly, Rational, cancel, diff, factor, symbols


q, x, y, z, u, v, w = symbols("q x y z u v w")
board = ((1, q*x, q*y), (q*u, 1, q*z), (q*v, q*w, 1))
leading, next_coeff = [], []
for i in range(3):
    a, b, c = (board[(i+1) % 3][j] * board[(i+2) % 3][j]
               for j in ((i+1) % 3, (i+2) % 3, i))
    equation = Poly(c*(a+b)-a*a-a*b-b*b, q)
    leading.append(equation.nth(2))
    next_coeff.append(equation.nth(3))

# The leading primitive cubic root has residue 2 modulo 7.
phi = {u: 2*x, v: 2*y, w: 2*z}
point = {x: 1, y: 3, z: 2}


def mod7(value):
    fraction = Rational(value)
    return int(fraction.p) * pow(int(fraction.q), -1, 7) % 7


derivatives = {}
for i, unknown in enumerate((w, v, u)):
    coefficient = diff(leading[i], unknown)
    assert mod7(coefficient.subs(phi, simultaneous=True).subs(point)) != 0
    assert mod7(leading[i].subs(phi, simultaneous=True).subs(point)) == 0
    derivatives[unknown] = cancel(
        (-next_coeff[i] / coefficient).subs(phi, simultaneous=True)
    )

balances = (u**3+v**3-x**3-y**3, x**3+w**3-u**3-z**3)
first = [
    factor(sum(diff(b, h).subs(phi, simultaneous=True)*d for h, d in derivatives.items()))
    for b in balances
]
for f in first:
    assert mod7(f.subs(point)) == 0
a, b = ([mod7(diff(f, t).subs(point)) for t in (y,z)] for f in first)
assert (a[0]*b[1]-a[1]*b[0]) % 7 == 2
assert sorted(mod7(h.subs(phi, simultaneous=True).subs(point)**3) for h in (x,z,v)) == [1,1,6]
print("boundary witness at (x,y,z)=(1,3,2) modulo 7")
print("reduced branch Jacobian determinant 2; off-axis cubes 1, 1, 6")

a, b, kappa, U, V = symbols("a b kappa U V")
weighted = ((q, 1, q**5*U), (1, q*kappa, q**5*V), (q**4*a, q**4*b, 1))
leading = []
for i, order in enumerate((9, 9, 2)):
    j, k = (i+1) % 3, (i+2) % 3
    fa, fb, fc = (weighted[j][l]*weighted[k][l] for l in (j,k,i))
    leading.append(Poly(fc*(fa+fb)-fa*fa-fa*fb-fb*fb, q).nth(order))
which = {kappa: 2, a: 1, b: -1, U: -1, V: 2}
assert all(mod7(f.subs(which)) == 0 for f in leading)
assert mod7(Matrix([[diff(f,t).subs(which) for t in (V,U,kappa)] for f in leading]).det()) != 0

c = kappa - 1
reduced = (a*a+c*b, b*b-c*a)
assert all(mod7(f.subs(which)) == 0 for f in reduced)
assert mod7(Matrix([[diff(f,t).subs(which) for t in (a,b)] for f in reduced]).det()) == 4
print("boundary witness at the transposition modulo 7")
print("reduced branch Jacobian determinant 4; off-cell orders 1, 1, 4, 4, 5, 5")
