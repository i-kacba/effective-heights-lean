"""Exact checks for the local polar quartic and its resolution."""

from itertools import product

from sympy import Matrix, Rational, expand, groebner, hessian, symbols


x, y, z = symbols("x y z")
coordinates = (x, y, z)
weights = (1, -2, 1)
quartic = y**2*z**2 - 2*x**2*z**2 + x**2*y**2
for pivot in coordinates:
    variables = [u for u in coordinates if u != pivot]
    chart = quartic.subs(pivot, 1)
    singular_ideal = [chart]+[chart.diff(u) for u in variables]
    assert groebner(singular_ideal, *variables) == groebner(variables, *variables)
    assert hessian(chart, variables).det().subs(dict.fromkeys(variables, 0)) != 0

u, v, t = symbols("u v t")
# After blowing up the curve of two poles, each affine exceptional chart
# has two simple roots in the exceptional direction.
for i, j in ((0,1),(0,2),(1,2)):
    equation = weights[i]*v*v+weights[j]*u*u+t*u*u*v*v
    one = expand(equation.subs(v, u*z)/u**2).subs(u,0)
    two = expand(equation.subs(u, v*z)/v**2).subs(v,0)
    for p in (one, two):
        assert groebner([p,p.diff(z)], z).polys[0].as_expr() == 1

matrix = Matrix([[z,z],[0,-y],[-x,0]])
assert Matrix([[x*y,x*z,y*z]])*matrix == Matrix([[0,0]])
assert [matrix[[i,j],:].det() for i,j in ((0,1),(0,2),(1,2))] == [-y*z,x*z,-x*y]

# Independent direct check of the only possible finite critical triples.
branches = (-1,0,1)
direct = {(i,j,k) for i,j,k in product(branches, repeat=3) if i-2*j+k == 0}
progressions = {(i,i+d,i+2*d) for i in branches for d in (-1,0,1)
                if i+d in branches and i+2*d in branches}
assert direct == progressions and len(direct) == 5
assert Matrix.diag(Rational(2),Rational(-4),Rational(2)).det() != 0
print("three polar nodes, simple pair-pole transforms, polar-ideal minors, and five finite critical value triples verified")
