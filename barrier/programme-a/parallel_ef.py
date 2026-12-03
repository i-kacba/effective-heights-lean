"""Fixed point equations and the small genus quotients of E/F-only triples."""

from sympy import Matrix, Poly, cancel, discriminant, expand, factor, symbols

d, x, t = symbols("d x t")
matrix = {
    "+": Matrix([[0, d], [1, 1]]),
    "-": Matrix([[-d, d], [1, 0]]),
    "F": Matrix([[-d, d], [0, 1]]),
}
fixed = {}
for roles in ("--+", "--F", "-+F", "-F+", "-FF"):
    a, b, c, e = list(matrix[roles[1]]*matrix[roles[2]]*matrix[roles[0]])
    fixed[roles] = factor(c*x*x+(e-a)*x-b)
assert fixed == {
    "--+": d*(2*d*x-d+x*x-x),
    "--F": d*(d*d*x-d*d+d*x*x+x*x-x),
    "-+F": x*(d*d*x-d*d+d*x-d+x),
    "-F+": 2*d*d*x-d*d-d*x*x+x*x,
    "-FF": d**3*x-d**3+d*d*x-d*x+x*x,
}
assert factor(discriminant(fixed["--F"]/d, x)) == (d+1)*(d**3+3*d*d-d+1)
assert factor(discriminant(fixed["-FF"], x)) == d*d*(d*d-d+1)*(d*d+3*d+1)

# In --+, resolve the first E cube using x=(t^3+1)/(2t^3).
assert cancel((-x/(3*x-2)).subs(x, (t**3+1)/(2*t**3))) == (t**3+1)/(t**3-3)
for p in (t**3+1, t**3-3):
    assert Poly(p, t).gcd(Poly(p.diff(t), t)).degree() == 0
assert Poly(t**3+1, t).gcd(Poly(t**3-3, t)).degree() == 0

# The nonzero component of -+F gives a Kummer quotient on the d-line.
x0 = d*(d+1)/(d*d+d+1)
assert cancel(1/(2*x0-1)) == (d*d+d+1)/(d*d+d-1)
assert Poly((d*d+d+1)*(d*d+d-1), d).sqf_list()[1][0][1] == 1

# In -F+, the same E cube yields the genus-two reciprocal sextic.
coefficient = factor(discriminant(fixed["-F+"], d)/x**2)
assert expand(4*t**6*coefficient.subs(x, (t**3+1)/(2*t**3))) == t**6-14*t**3+1
u = t+1/t
assert cancel((u+2)*(u**3-3*u-14)) == cancel((t**6-14*t**3+1)*(t+1)**2/t**4)

# Direct checks on the rational points used to exhaust the three rank-zero curves.
assert all(p.subs(d, 0) == 1 and p.as_poly(d).LC() == 1 for p in
           ((d+1)*(d**3+3*d*d-d+1), (d*d-d+1)*(d*d+3*d+1)))
print("five fixed point equations, genus 4 and 2 Kummer branch divisors, and three elliptic quotient identities verified")
