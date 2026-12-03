\\ Referee recomputation for classical/gram-cone/PART5.md: the constants of (1)-(5) and §3, and the
\\ ranks of the ten census curves (PART4 §6), by 2-descent and, for rank one, by root number and
\\ L'(E,1) (Gross-Zagier-Kolyvagin). High-precision floating point; the margins are large except
\\ where printed.
\\ Run from the repository root:
\\   nice -n 19 gp -fq reviews/gram-cone/p23_part5_arith.gp < /dev/null

default(realprecision, 50);
{
  my(c = 0.677 + 2*log(2)/3 + log(6)/2, err = 2*c + 0.599, floor0 = 0.2608);
  print("cancellation constant c = ", c, "   (claimed < 2.035)");
  print("cell error 2c + 0.599 = ", err, "   (claimed 4.6689557..., < 4.669)");
  print("PART4 PART5 chord root bound: (7/8)*36 = ", 7/8*36., " > (4+1/16)*6 + 4 = ", (4+1/16)*6+4.);
  print("2 + 2*4.669 = ", 2 + 2*4.669, "   (claimed 11.338)");
  print("2 + 4.669/0.2608 = ", 2 + 4.669/floor0, "   (claimed < 19.903)");
  print("(2/3 + sqrt(137/27 + 20/0.2608))^2 = ", (2/3 + sqrt(137/27 + 20/floor0))^2, "   (claimed < 94.262)");
  print("(2/3 + sqrt(137/27 + 40))^2 = ", (2/3 + sqrt(137/27 + 40))^2, "   (claimed < 54.471)");
  print("(sqrt(87) + 2/3)^2 = ", (sqrt(87) + 2/3)^2, "   (PART4, < 100)");
  print("Hermite basis bounds at h/mu < 2000: rank 2 ", floor(2/sqrt(3)*2000), ", rank 3 ", floor((2^(1/3)*2000)^(3/2)),
        "   (claimed 2,309 and 126,491)");
}
{
  foreach([-343, 8, 9, 36, 80, 100, 108, 297, 784, 1225], B,
    my(E = ellinit([0,0,0,0,B]), z = ellrankinit(E), r, w = ellrootno(E), ar);
    for(i = 1, #z[3], my(f = z[3][i]); if(type(f[1]) == "t_POL", f = bnfinit(f, 1));
                       if(bnfcertify(f) != 1, error("class group not certified for ", B)));
    r = ellrank(z); ar = ellanalyticrank(E);
    print("B0 = ", B, ": 2-descent rank in [", r[1], ", ", r[2], "] (class groups certified); root number ", w,
          ", analytic rank ", ar[1], ", L^(r)(E,1)/r! = ", ar[2]));
}
