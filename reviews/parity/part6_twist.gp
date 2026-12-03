\\ PART5 addition for d = 2887: the Heegner field K = Q(sqrt(-23)) and the twist E^K.
default(nbthreads, 1);
default(parisizemax, 1500000000);
{
  my(d = 2887, k = 16*d, E = ellinit([0,0,0,0,k]), N = ellglobalred(E)[1], Et = ellinit([0,0,0,0,k*(-23)^3]));
  print("conductor of E: ", N, " = ", factor(N));
  print("primes dividing N split in Q(sqrt(-23)): ", [[p, kronecker(-23, p)] | p <- factor(N)[,1]~], "  (2 splits iff -23 = 1 mod 8: ", (-23) % 8 == 1, ")");
  print("twist: conductor ", ellglobalred(Et)[1], ", root number ", ellrootno(Et));
  print("L(E^K, 1) (PARI lfun) = ", lfun(Et, 1));
}
quit;
