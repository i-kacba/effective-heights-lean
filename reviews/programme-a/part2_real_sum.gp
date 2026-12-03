\\ Numerical probe of PART2 section 2, "Real sum of packet marks":
\\ for every positive packet (a,b,c) with D != 0 the sum of its three marks on
\\ E_D : y^2 = x^3 + 16 D has real Abel coordinate in one fixed open third.
\\ Marks: P_a = (4bc, 4(a^3-b^3-c^3)) and cyclically. Numerical evidence only.
\\ Run: gp -q part2_real_sum.gp
default(realprecision, 60);
abel(E, P) = {
  my(z = ellpointtoz(E, P), w1 = E.omega[1], w2 = E.omega[2], beta, alpha);
  beta = imag(z) / imag(w2);
  if (abs(beta - round(beta)) > 1e-30, error("not a real point"));
  alpha = real(z - round(beta) * w2) / real(w1);
  alpha - floor(alpha);
}
packet_sum(a, b, c) = {
  my(D = (a^3 - b^3 - c^3)^2 - 4*b^3*c^3, E, s);
  if (D == 0, return([]));
  E = ellinit([0, 0, 0, 0, 16*D]);
  s = abel(E, [4*b*c, 4*(a^3 - b^3 - c^3)]) + abel(E, [4*a*c, 4*(b^3 - a^3 - c^3)])
    + abel(E, [4*a*b, 4*(c^3 - a^3 - b^3)]);
  [sign(D), s - floor(s)];
}
{
  my(lo = [1, 1], hi = [0, 0], n = [0, 0], r, v, k, a, b, c, N = 20000);
  setrand(20261203);
  for (i = 1, N,
    a = (random(10^6) + 1) / 10^5; b = (random(10^6) + 1) / 10^5;
    c = (random(10^6) + 1) / 10^5;
    if (i % 4 == 0, c = a + b - 1/(random(1000) + 2));  \\ bias towards D near 0
    if (c <= 0, next);
    r = packet_sum(a, b, c);
    if (r == [], next);
    k = if (r[1] > 0, 1, 2); v = r[2];
    n[k]++; lo[k] = min(lo[k], v); hi[k] = max(hi[k], v));
  print("D>0: ", n[1], " packets, sum of Abel coordinates mod 1 in [", lo[1], ", ", hi[1], "]");
  print("D<0: ", n[2], " packets, sum of Abel coordinates mod 1 in [", lo[2], ", ", hi[2], "]");
}
\\ the integral bound I < 3 pi and the two tail bounds
{
  my(I = intnum(u = 0, Pi, sin(u/2)^(-2/3)), f(t) = intnum(u = 0, t, sin(u/2)^(-2/3)) / (2*I));
  print("I = ", I, "  3 pi = ", 3*Pi);
  print("f(pi/2) = ", f(Pi/2), " < 5/12 = ", 5/12.);
  print("f(2pi/3) = ", f(2*Pi/3), " < 4/9 = ", 4/9.);
  print("2 f(pi/2) - 1/2 = ", 2*f(Pi/2) - 1/2, " < 1/3");
}
quit;
