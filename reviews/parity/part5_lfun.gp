\\ Independent check of PART5 section 1: for the 79 classes, root number, conductor,
\\ L(E,1) (should vanish) and L'(E,1) by PARI's lfun (default 38-digit precision), and
\\ ellanalyticrank. Reads the class list from part5_classes.gp (S = [...]).
default(nbthreads, 1);
default(parisizemax, 800000000);
read("part5_classes.gp");
{
  foreach (S, d,
    my(E = ellinit([0,0,0,0,16*d]), ar = ellanalyticrank(E));
    print([d, ellrootno(E), ellglobalred(E)[1], Str(lfun(E, 1)), Str(lfun(E, 1, 1)), ar[1], Str(ar[2])]));
}
quit;
