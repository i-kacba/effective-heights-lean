\\ Referee check of PART2 section 3 inputs: rank, torsion, generators, heights, saturation, Gram.
default(parisize, 256*10^6);
P = 1152921504606847009;
print("isprime(P) = ", isprime(P));
data = [[68, [[-8,24],[16,72]]], [181, [[12,68],[220/9,3572/27]]], [199, [[249/4,3955/8],[2041/225,211589/3375]]]];
roots = [513069688043272976, 548864877302037079, 549350943894582055];
{
for (c = 1, #data,
  my(d = data[c][1], k = 16*d, E = ellinit([0,0,0,0,k]), A = data[c][2][1], B = data[c][2][2]);
  print("---- d = ", d, "  k = ", k);
  print("on curve: ", ellisoncurve(E, A), " ", ellisoncurve(E, B));
  print("torsion: ", elltors(E)[1]);
  my(r = ellrank(E));
  print("ellrank [r1,r2,s]: ", r[1..3]);
  my(K = bnfinit(x^3 + k, 1));
  print("cubic field x^3+", k, ": class group ", K.cyc, "  bnfcertify = ", bnfcertify(K));
  my(Mh = ellheightmatrix(E, [A, B]) / 2);
  print("Gram (1/2 h(x) convention): ", Mh);
  print("hA = ", Mh[1,1], " hB = ", Mh[2,2], " pairing = ", Mh[1,2], " regulator = ", matdet(Mh));
  print("hA+hB = ", Mh[1,1]+Mh[2,2], "  (hA+hB)/4 = ", (Mh[1,1]+Mh[2,2])/4);
  \\ normalisation check: h(x(nP))/(2 n^2)
  my(Q = ellmul(E, A, 20)); print("normalisation check hA vs h(x(20A))/(2*400): ", log(max(abs(numerator(Q[1])), denominator(Q[1])))/800.);
  my(W = ellsaturation(E, [A, B], 200));
  print("ellsaturation(B=200) changes basis? ", W != [A, B], "  regulator ratio ", matdet(ellheightmatrix(E,[A,B]))/matdet(ellheightmatrix(E,W)));
  print("sqrt root check mod P: ", (roots[c]^2 - k) % P == 0);
  print("root number: ", ellrootno(E), "  conductor: ", ellglobalred(E)[1]);
  \\ minimal nonzero height: smallest vector of the Gram form
  my(q = qfminim(Mh, 1.0, , 2)); print("vectors of height <= 1: ", q[1], "  min found: ", q[2]);
);
}
