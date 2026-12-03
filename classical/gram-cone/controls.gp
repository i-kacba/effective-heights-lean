\\ PARI/GP. Five rational marks on each eight-cube control.
\\ Integral packet coefficients from the same owner's earlier attacks.
default(realprecision, 48);
control(D, lines) = {
  my(E=ellinit([0,0,0,0,16*D]), marks=List(), change);
  my(F=ellminimalmodel(E, &change));
  foreach(lines, l, for(i=1,3,
    my(a=l[i], b=l[i%3+1], c=l[(i+1)%3+1]);
    my(P=[4*b*c,4*(a^3-b^3-c^3)]);
    if(!ellisoncurve(E,P),error("mark off curve"));
    if(!setsearch(Set(Vec(marks)),P),listput(marks,P))
  ));
  if(#marks!=5,error("expected five rational marks"));
  my(Q=apply(P->ellchangepoint(P,change),Vec(marks)));
  my(G=matrix(5,5,i,j,ellheight(F,Q[i],Q[j])/2));
  my(s=vecsort(qfjacobi(G)[1]), t=trace(G));
  print("trace=",precision(t,10),"  increasing eigenvalues / trace=",precision(s/t,10));
  if(s[1]<=0,error("nonpositive numerical eigenvalue"));
};
control(-233349566335403570674885634751, [[419682,417150,18975],[417825,419004,12816]]);
control(-1415956780627671778002587975391, [[169905,148296,63504],[160988,156510,45815]]);
control(110415762531622105738169312624896, [[381262,349650,63504],[379575,351204,45815]]);
quit;

