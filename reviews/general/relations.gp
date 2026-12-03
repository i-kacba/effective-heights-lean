\\ Referee checks for general/gram-formula §3, Theorem 2 (relation coefficients), on real Mordell-Weil data.
\\ Marks are random integer combinations of independent points plus a torsion offset; the script
\\ follows the proof (maximal-volume pivots, Cramer, projection, HNF, lift) and checks the three bounds.
\\ Run: nice -n 19 gp -fq relations.gp < /dev/null
default(realprecision, 60);

hermite(r) = [1, 2/sqrt(3), 2^(1/3), sqrt(2)][r];
rows(A, I) = matrix(#I, #A, k, j, A[I[k], j]);   \\ rows I of A

\\ E, independent points g (rank r), torsion point T0 of order o (or [0]), number of marks n, trials
test(E, g, T0, o, n, trials) = {
  my(r=#g, Gg=matrix(r,r,i,j,ellheight(E,g[i],g[j])/2), worst=[0,0,0], cnt=0);
  for(trial=1,trials,
    my(C=matrix(n,r,i,j,random(7)-3), eps=vector(n,i,if(o>1,random(o),0)), P, s, Lb, M, H, best=0, I, D, Dst,
       Ksat, Kex, J, Tsz, ok);
    if(matrank(C)!=r, next);
    P=vector(n,i, my(Q=[0]); for(j=1,r, Q=elladd(E,Q,ellmul(E,g[j],C[i,j]))); if(o>1, Q=elladd(E,Q,ellmul(E,T0,eps[i]))); Q);
    H=vecmax(vector(n,i,ellheight(E,P[i])/2));
    Lb=mathnf(C~);                                   \\ basis of Lambda in g-coordinates (columns)
    M=qfminim(Lb~*Gg*Lb,,,2)[2];                     \\ squared minimum of Lambda
    Dst=(hermite(r)*H/M)^(r/2);
    forsubset([n,r], S, my(v=abs(matdet(rows(C,Vec(S))))); if(v>best, best=v; I=Vec(S)));
    D=best/abs(matdet(Lb)); if(denominator(D)!=1, error("index"));
    J=setminus([1..n],I); s=#J;
    \\ Cramer coordinates a_ij / D of the nonpivot marks
    my(A=D*matsolve(rows(C,I)~, rows(C,J)~));
    if(denominator(content(A))!=1 || normlp(A,oo)>D, error("Cramer bound"));
    if(D>Dst+1e-30, error("index bound D <= D_*"));
    \\ saturated relation lattice and exact kernel
    Ksat=matkerint(C~);
    my(epsv=Mat(eps)*Ksat, sub);
    if(o>1, sub=mathnf(concat(lift(matkermod(epsv,o)), o*matid(s))), sub=matid(s));
    Kex=Ksat*sub;
    \\ check Kex really consists of exact relations
    for(k=1,s, my(Q=[0]); for(i=1,n, Q=elladd(E,Q,ellmul(E,P[i],Kex[i,k]))); if(Q!=[0], error("not exact")));
    Tsz=abs(matdet(sub));
    \\ proof construction: HNF of projection to nonpivot coordinates, then lift
    for(w=1,2, my(KK=[[Ksat,1],[Kex,Tsz]][w]);
      my(K=KK[1], tz=KK[2], proj=mathnf(rows(K,J)), idx=abs(matdet(proj)), lift);
      if(idx!=D*tz, error("projection index ", idx, " != ", D*tz));
      lift=matrix(n,s); for(k=1,s, my(cJ=proj[,k], cI=-matsolve(rows(C,I)~, rows(C,J)~*cJ));
        for(t=1,s, lift[J[t],k]=cJ[t]); for(t=1,r, lift[I[t],k]=cI[t]));
      if(denominator(content(lift))!=1, error("lift not integral"));
      if(mathnf(lift)!=mathnf(K), error("lift is not a basis"));
      if(normlp(lift,oo)>s*tz*D, error("lift bound"));
      worst[w+1]=max(worst[w+1], normlp(lift,oo)/(s*tz*Dst)));
    worst[1]=max(worst[1], D/Dst); cnt++);
  printf("  %d configurations (n=%d, r=%d): max D/D_* = %.4f, saturated basis/(s D_*) = %.4f, exact basis/(s|T|D_*) = %.4f\n",
         cnt, n, r, worst[1], worst[2], worst[3]);
};

main() = {
  setrand(2026);
  my(E=ellinit([-97,0]), R=ellrank(E), tor=elltors(E));
  print("y^2 = x^3 - 97x: rank ", R[1], ", torsion order ", tor[1]);
  test(E, R[4], tor[3][1], tor[1], 5, 150);
  E=ellinit([0,0,1,-7,6]); R=ellrank(E);
  print("y^2 + y = x^3 - 7x + 6: rank ", R[1], ", torsion order ", elltors(E)[1]);
  test(E, R[4], [0], 1, 6, 150);
  print("PASS")
};
iferr(main(), e, print(e); quit(1));
quit(0);
