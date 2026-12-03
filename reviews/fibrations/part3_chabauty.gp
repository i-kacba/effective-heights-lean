\\ Referee's independent recomputation of the 7-adic elliptic Chabauty data for the d = 4 cover
\\ (PART3 section 3).  Method differs from the author's: genuine p-adic numbers in
\\ Q_7[b]/(f) (7 is inert), affine chord-tangent formulas, inverses taken exactly in Q[b]/(f)
\\ and converted back with explicit precision, and an explicit enumeration of the 2379
\\ residue classes iQ + jT.
\\ Run: nice -n 19 gp -fq part3_chabauty.gp < /dev/null
default(nbthreads,1);
chk(c,msg)=if(!c,error(msg));
f=y^4-12*y^3+57*y^2-135*y+162;
PREC=14;
b=Mod(y+O(7^PREC),f);
red(x)=Mod(Mod(1,7)*apply(c->truncate(c),lift(x)),Mod(1,7)*f);   \\ residue in F_{7^4}
isF7(r)=(r^7==r);
\\ exact inverse: lift to Q[b]/(f), invert there, return with absolute precision prec - 2v
inv(x)={
  my(co=Vec(lift(x)), v=vecmin(apply(t->valuation(t,7),co)), pr=vecmin(apply(t->padicprec(t,7),co)));
  my(xe=Mod(Pol(apply(truncate,co),'y),f), xi=lift(1/xe));
  Mod(Pol(apply(t->t+O(7^(pr-2*v)),Vec(xi)),'y),f);
};
\\ curve H^2 = X^3 + B^2 coming from 12 z^3 + (b-12) w^3 = b, f = z^3 = (H+B)/M
a=12; bq=b-12; c=b; B=4*a*bq*c; M=8*a^2*bq;
ZERO=[0];
add(P,R)={
  if(#P==1,return(R)); if(#R==1,return(P));
  my(l);
  if(red(P[1])==red(R[1]),
    if(red(P[2])==-red(R[2]) && red(P[2])!=0,
      \\ only allowed for the final step NQ = (N-1)Q + Q, where the two points are distinct
      l=(R[2]-P[2])*inv(R[1]-P[1]),
      chk(P==R,"congruent points"); l=3*P[1]^2*inv(2*P[2])),
    l=(R[2]-P[2])*inv(R[1]-P[1]));
  my(X=l^2-P[1]-R[1]); [X, l*(P[1]-X)-P[2]];
};
{
  \\ basic data
  chk(polisirreducible(Mod(1,7)*f), "7 not inert");
  my(Q=[-4*a*bq, 4*a*bq*(a-bq)], T=[0,B]);
  chk(Q[2]^2==Q[1]^3+B^2 && T[2]^2==T[1]^3+B^2, "points");
  my(Kf=nfinit(f), BB=4*a*(y-12)*y, MM=8*a^2*(y-12));
  chk(idealval(Kf, Mod(-432*16*BB^4, f), idealprimedec(Kf,7)[1])==0, "bad reduction at 7");
  chk(idealval(Kf, Mod(MM,f), idealprimedec(Kf,7)[1])==0, "M not a unit at 7");
  \\ reduction group via PARI over the finite field (independent of the p-adic code below)
  my(g=ffgen(Mod(1,7)*f,'g), Bg=subst(lift(lift(red(B))),y,g), Eg=ellinit([0,Bg^2]), Qg=[subst(lift(lift(red(Q[1]))),y,g), subst(lift(lift(red(Q[2]))),y,g)]);
  my(N=ellorder(Eg,Qg)); chk(N==793 && ellcard(Eg)==2379, "orders");
  print("E(F_7^4) has order ", ellcard(Eg), " = 3*793; Q has order ", N, "; T has order 3");
  \\ multiples iQ for i = 1..N, affine p-adic arithmetic
  my(mult=vector(N), R=Q);
  mult[1]=Q;
  for(i=2,N, R=add(R,Q); mult[i]=R);
  my(NQ=mult[N], tt=-NQ[1]*inv(NQ[2]));
  chk(red(tt)==0, "NQ not in the kernel of reduction");
  my(L=red(tt/7));
  chk(L!=0, "log(NQ)/7 vanishes");
  print("log(NQ)/7 mod 7 = ", lift(lift(L)), "   (author: 6*b^3 + 5*b + 2)");
  \\ the three automorphism images [zeta^k]Q = (zeta^k X, H), zeta in Z_7
  my(z7=polrootspadic(x^2+x+1,7,PREC)[1], Qz=vector(3,k,[z7^(k-1)*Q[1],Q[2]]));
  \\ enumerate the 2379 residue classes and examine those with residue of f in F_7
  my(Tm=[ZERO,T,[0,-B]], surv=List(), cnt=[0,0,0,0]);
  for(i=0,N-1, for(j=0,2,
    my(P=add(if(i,mult[i],ZERO),Tm[j+1]));
    if(#P==1, cnt[1]++; next);
    my(fv=(P[2]+B)*inv(M), r=red(fv));
    if(r==0, cnt[2]++; next);
    if(r!=1 && r!=-1, next);
    cnt[3]++;
    my(o=red((fv-lift(lift(r)))/7), sl=red(3*P[1]^2*inv(M))*L);
    my(ok=select(k->isF7(o+k*sl),[0..6]));
    my(center=0); for(k=1,3, if(red(Qz[k][1])==red(P[1]) && red(Qz[k][2])==red(P[2]), center=k));
    print("disk [i,j] = ",[i,j],": residue ",lift(lift(r)),", admissible digits ",ok,", slope in F_7? ",isF7(sl),
          ", contains [zeta^k]Q? ", if(center,center-1,"no"));
    if(#ok, chk(lift(lift(r))==1 && !isF7(sl) && center, "surviving disk not of the claimed kind"); listput(surv,[i,j]))));
  print("residue counts: [O, -T, f in {+1,-1}] = ", cnt[1..3], "; surviving disks ", Vec(surv));
  chk(#surv==3, "number of surviving disks");
  \\ leading coefficients in the logarithm direction at O and at -T
  my(sO=-1/(red(M)*L^3), sT=4*red(B)^2*L^3/red(M));
  chk(!isF7(sO) && !isF7(sT), "rational leading coefficient");
  print("leading coefficient at O: ", lift(lift(sO)), ", at -T: ", lift(lift(sT)), " (neither in F_7)");
  \\ comparison points: f([zeta^k]Q) = f(Q) = 1 exactly
  chk(Q[2]+B==M, "f(Q) = 1");
  print("f(Q) = 1 and [zeta^k]Q has the same H, so f = 1 at the three comparison points");
}
