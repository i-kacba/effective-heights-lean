/* Independent exact arithmetic check for the repeated-row section. */
{
  my(E=ellinit([0,0,0,-36,0]), H=[12,36], R=ellmul(E,H,2));
  if(!ellisoncurve(E,H) || ellorder(E,H)!=0,error("base point must have infinite order"));
  forprime(p=3,7,
    my(P=ellmul(E,H,2*p), x=P[1]);
    if(ellmul(E,R,p)!=P,error("incorrect division point"));
    for(j=1,3,
      if(!issquare(x+6*(j-2)),error("square progression check failed"))
    );
    print("ell=",p,"  x([2*ell]H) = ",x)
  )
}
quit;
