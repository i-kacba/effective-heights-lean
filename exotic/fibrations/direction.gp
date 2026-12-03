E = ellinit([0,0,0,0,-27]);
r = ellrank(E);
tor = elltors(E);
if (r[1] != 0 || r[2] != 0 || tor[1] != 2, error("unexpected Mordell-Weil data"));
print("rank bounds ", [r[1],r[2]], ", torsion ", tor);
f = x^6+(x+1)^3-1;
if (gcd(f,deriv(f)) != 1, error("sextic is not squarefree"));
print("residual sextic derivative gcd = ", gcd(f,deriv(f)));
