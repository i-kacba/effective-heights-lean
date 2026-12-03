\\ Referee check of one intersection number of squares/exceptional/REPORT.md, 5.2.
\\ T_6, E: Y^2 = X^3 - X, coordinates (R_-1, R_0, R_1, C_-1, C_0, C_1), z = 1.
\\ Phi = [[1,1,0,0,0,0],[0,0,1,0,0,0]], so det(Phi Phi^*) = 2 and the report's
\\ formula predicts deg(Phi o g) = d_6 * 2 = 32 and L_Phi^2 = 2 * 32 = 64.
\\ Direct count: P_{R_1} = Q2 fixes the line r + t = c and the sign of Y_{R_1}.
\\ On that line X_{R_-1} = 2 X_{R_0} - c.  Count P' = P_{R_0} on E with
\\ x(Q1 - P') = 2 x(P') - c; each solution fixes r and the two row signs, and the
\\ three column signs are free (factor 8).  The count also tests the claimed
\\ orthogonality: the cross term <u_{R_-1}, u_{R_0}> must vanish for 4*8 = 32.
default(realprecision, 60);
E = ellinit([-1, 0]);
setrand(20261203);
Q1 = ellztopoint(E, 0.3127 + 0.4719*I);
c = 0.731 - 0.284*I;
x1 = Q1[1]; y1 = Q1[2];
\\ (y1 + y')^2 = (x1 + 3x' - c)(x1 - x')^2 with y'^2 = x'^3 - x':
\\ g(x') := y1^2 + x'^3 - x' - (x1 + 3x' - c)(x1 - x')^2 = -2 y1 y',  so
\\ g^2 - 4 y1^2 (x'^3 - x') = 0 (degree 6; x' = x1 is a spurious double root
\\ coming from P' = -Q1 after clearing the denominator (x1 - x')^2).
g = y1^2 + x^3 - x - (x1 + 3*x - c)*(x1 - x)^2;
F = g^2 - 4*y1^2*(x^3 - x);
rts = polroots(F);
good = 0;
{
for (k = 1, #rts,
  xp = rts[k];
  if (abs(xp - x1) < 1e-20, next);
  yp = -subst(g, x, xp) / (2*y1);
  P = [xp, yp];
  if (abs(yp^2 - xp^3 + xp) > 1e-30, next);
  D = elladd(E, Q1, ellneg(E, P));
  if (abs(D[1] - (2*xp - c)) < 1e-30, good++));
}
print("degree-6 roots: ", #rts, ", spurious (x' = x1): ", #rts - good, ", genuine solutions: ", good);
print("deg(Phi o g) = ", good, " * 8 = ", good*8, "  (formula: 16 * det = 32)");
print("L_Phi^2 = 2 * deg = ", 2*good*8, "  (formula: 32 * det = 64)");
quit;
