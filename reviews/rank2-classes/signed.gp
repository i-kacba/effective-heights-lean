\\ Referee check: the negative signed classes mentioned in section 1 (rank bounds and torsion).
default(nbthreads, 1);
{
foreach([-68, -181, -199], d,
  my(E = ellinit([0,0,0,0,16*d]), r = ellrank(E), K = bnfinit(x^3 + 16*d, 1));
  printf("d=%d: ellrank bounds [%d, %d], torsion order %d, cubic class group certified %d\n", d, r[1], r[2], elltors(E)[1], bnfcertify(K)));
}
quit;
