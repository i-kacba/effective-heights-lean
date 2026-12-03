"""Compute the genus of the norm-three CM root fibre at nonzero two-torsion."""

from sympy import I, Poly, QQ, sqrt
from sympy.polys.fields import field


K=QQ.algebraic_field((-1+I*sqrt(3))/2)
R,s=field('s',K)
w=R(K.unit)
pi=1-w
D=s**3+1


def times_pi(point):
    # A pair (x,b) denotes the point (x,b*t), where t²=s³+1.
    x,b=point
    slope=2*b/(pi*x)
    u=D*slope**2-(1+w)*x
    return u,slope*(x-u)-b


def add_two_torsion(point):
    x,b=point
    slope=b/(x+1)
    u=D*slope**2-x+1
    return u,slope*(x-u)-b


def odd_degree(polynomial):
    poly=Poly(polynomial.as_expr(),*R.symbols,domain=K)
    return sum(f.degree() for f,e in poly.factor_list()[1] if e%2)


if __name__ == '__main__':
    x_r,y_r=times_pi((s,R(1)))
    x_m,y_m=times_pi((x_r,y_r))
    x_sum,y_sum=add_two_torsion((x_m,y_m))

    # The cube roots from the π-isogeny pencil and two-torsion shift.
    intercept_constant=1-2/pi
    even,odd=R(1),R(0)
    for linear,constant in ((intercept_constant,-1),(intercept_constant*y_r,-1),(y_m,-1-x_m)):
        even,odd=even*constant+D*odd*linear, even*linear+odd*constant

    intercept=-even/(D*odd)
    slope=(-y_sum-intercept)/x_sum
    discriminant=(D*slope**2-x_sum)**2-4*(D*intercept**2-1)/x_sum
    branch_degree=odd_degree(discriminant.numer)+odd_degree(discriminant.denom)
    branch_degree+=branch_degree%2  # include the point at infinity if ramified
    assert branch_degree==16
    genus=(branch_degree-2)//2
    print(f'branch degree {branch_degree}; root genus {genus}')
