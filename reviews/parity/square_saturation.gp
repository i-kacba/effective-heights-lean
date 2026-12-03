\\ Referee check of the saturation of the 16 rank-two bases (PART2 section 2), independent of the
\\ author's height certificate: regulator from ellheightmatrix (1/2 h(x) normalisation), Hermite
\\ (gamma_2^2 = 4/3) and Voutier-Yabuta Lemma 2.2 (a = -n^2: hhat >= log(n)/8 + c, c >= 5/16 log 2),
\\ giving index <= sqrt(Reg * (4/3) / mu^2); and ellsaturation to 200 for comparison.
default(parisize, 128*10^6);
{
  foreach ([34, 41, 65, 137, 138, 145, 154, 161, 194, 210, 219, 226, 257, 265, 291, 299], n,
    my(E = ellinit([0, 0, 0, -n^2, 0]), R = ellrank(E));
    if (#R[4] < 2, R = ellrank(E, 2, R[4]));
    my(W = ellsaturation(E, R[4], 31), M = ellheightmatrix(E, W) / 2, reg = matdet(M));
    my(mu = log(n)/8 + (5/16)*log(2), ind = sqrt(reg * 4/3) / mu);
    my(W2 = ellsaturation(E, W, 200));
    print("n=", n, " basis=", W, " Reg=", reg, " index<=", ind, "  saturated to 200: ", abs(matdet(ellheightmatrix(E, W2)) / matdet(ellheightmatrix(E, W)) - 1) < 1e-20));
}
quit;
