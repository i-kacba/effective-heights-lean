\\ Saturation of the two sampled rank-three bases whose crude index bound (0.074 floor) exceeds 200:
\\ ellsaturation to 400 leaves the basis unchanged, so the index has no prime factor below 400.
default(parisizemax, 400000000);
{
foreach([894, -993], d,
  my(E = ellinit([0,0,0,0,16*d]), R = ellrank(E, 2), B = ellsaturation(E, R[4], 200), C = ellsaturation(E, B, 400));
  print(d, " rank ", R[1..2], "; regulator ratio after saturation to 400: ",
        matdet(ellheightmatrix(E, B)) / matdet(ellheightmatrix(E, C))));
}
quit;
