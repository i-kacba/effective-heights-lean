\\ Sanity check (numerical, not a proof) of the uniform floor hhat > 0.074 on rational Mordell curves:
\\ smallest (1/2)h(x)-normalised canonical height over all integral points (x,y), |x| <= 150, 1 <= y <= 2000.
\\ Run: gp -fq floor_sanity.gp
default(realprecision, 38);
{
  my(best=[100.,0,0], n=0);
  for(x=-150,150, for(y=1,2000,
    my(k=y^2-x^3, E, h);
    if(!k, next);
    E=ellinit([0,k]); h=ellheight(E,[x,y])/2;
    if(h<1e-20, next);   \\ torsion
    n++;
    if(h<best[1], best=[h,x,y])));
  print("non-torsion points tested: ", n, "   smallest hhat = ", best[1], " at (x,y) = ", best[2..3],
        "  k = ", best[3]^2-best[2]^3);
}
