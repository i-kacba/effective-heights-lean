\\ Exact comparison of the Neron recurrence with rational doubles on E_34.
{
  my(E=ellinit([-34^2,0]), P=ellmul(E,[-16,120],2), Q=ellmul(E,[-2,48],2));
  my(S=elladd(E,P,Q), minus=ellsub(E,Q,P), xp=P[1]/34);
  my(wp2=1/denominator(xp), prev=1/denominator(Q[1]/34));
  my(current=1/denominator(S[1]/34), delta=abs(xp-Q[1]/34));
  if((current*delta/(wp2*prev))^2 != denominator(minus[1]/34)/denominator(S[1]/34),
     error("finite edge normalization"));
  for(n=1,12,
    my(delta_n=abs(S[1]/34-xp));
    my(next=(current*wp2)^2/(prev*delta_n^2));
    S=elladd(E,Q,ellmul(E,P,n+1));
    if(next!=1/denominator(S[1]/34),error("word recurrence at ",n));
    prev=current;
    current=next
  );
  print("Finite edge and 12 word steps agree with exact rational denominators on E_34")
}
