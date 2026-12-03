"""Exact short identities on the packet slices and root projection."""

from sympy import Matrix, cancel, eye, ones, symbols

z, k, u, s = symbols('z k u s')
t = (z-k)/(z-1)
x1_cubed = 64*z/(z-1)**2
x2_cubed = 64*k*z/(z-k)**2
assert cancel(x1_cubed/x2_cubed - t**2/k) == 0
assert cancel(t.subs(z, k/z) - k/t) == 0
assert cancel(t.subs({z: (s**3-k**2)/(s**3-k)}) - s**3/k) == 0
assert cancel(t.subs({k: -1, z: 1/z}, simultaneous=True) + t.subs(k, -1)) == 0

# Arm matrix in the additive cell layout. Its output uses projective marks.
cells = [(i, j) for i in range(3) for j in range(3)]
arm = Matrix([[int((i == r) != (j == s)) for r, s in cells] for i, j in cells])
assert arm**2 + arm - 2*eye(9) == 2*ones(9)
assert set(arm+eye(9)) == {0, 1}

a, b, c = symbols('a b c')
r = a*a + a*b + b*b
p_a = (4*b*c, 4*(a**3-b**3-c**3))
p_b = (4*a*c, 4*(b**3-a**3-c**3))
p_c = (4*a*b, 4*(c**3-a**3-b**3))
slope = -2*r/c
assert cancel((p_b[1]-p_a[1])/(p_b[0]-p_a[0]) - slope) == 0
x_sum = slope**2-p_a[0]-p_b[0]
y_sum = slope*(p_a[0]-x_sum)-p_a[1]
assert cancel(x_sum - 4*(r**2-(a+b)*c**3)/c**2) == 0
assert all(cancel((read-target).subs(c, r/(a+b))) == 0 for read, target in zip((x_sum, y_sum), p_c))
double_slope = 3*p_c[0]**2/(2*p_c[1])
x_double = double_slope**2-2*p_c[0]
y_double = double_slope*(p_c[0]-x_double)-p_c[1]
assert cancel((x_sum-x_double).subs(c, a+b)) == 0
assert cancel((y_sum-y_double).subs(c, a+b)) == 0

print('Gauss slice, squared root ratios, packet conic, line and quartic verified')
