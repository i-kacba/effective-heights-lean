\\ Referee check: exact rank-two certificates on the families persist on parameter congruence classes.
\\ Run: gp -fq family_certs.gp
\\ A certificate at primes p1, p2 (p = 2 mod 3, l = 5 exactly dividing p+1) only depends on the line
\\ modulo p as a projective point (with D != 0 mod p), so it persists for every parameter congruent to
\\ the example modulo p1 and p2.  We test this on random members of each class.
default(realprecision, 60);
setrand(20261203);
Dl(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
marks(a,b,c) = [[4*b*c, 4*(a^3-b^3-c^3)], [4*c*a, 4*(b^3-c^3-a^3)], [4*a*b, 4*(c^3-a^3-b^3)]];
dlog(F, g, Q, l) = { my(R=[0]); for(j=0, l-1, if(R==Q, return(j)); R=elladd(F,R,g)); error("dlog"); }
rows(L, ps, l) = {
  my(a=L[1], b=L[2], c=L[3], D=Dl(a,b,c), M=marks(a,b,c), A=matrix(#ps,3));
  for(k=1,#ps, my(p=ps[k], F, m=(p+1)/l, im, g=0);
    if(D%p==0 || (p+1)%l || p%3!=2, return(0));
    F=ellinit([0,0,0,0,16*D], p); im=vector(3,i,ellmul(F, M[i]*Mod(1,p), m));
    for(i=1,3, if(im[i]!=[0], g=im[i]; break)); if(g==0, return(0));
    for(i=1,3, A[k,i]=dlog(F,g,im[i],l)));
  A*Mod(1,l);
}
relord(L, v) = { my(a=L[1],b=L[2],c=L[3],E=ellinit([0,16*Dl(a,b,c)]),M=marks(a,b,c),Q=[0]);
  for(i=1,3, if(v[i], Q=elladd(E,Q,ellmul(E,M[i],v[i])))); ellorder(E,Q); }
prim(L) = L/content(L);
\\ family: [name, map (n,d) -> line, word, relation order, example (n0,d0), primes, positivity test on t=n/d]
{
fam = [
 ["conic c(a+b)=T", (n,d)->prim([n*(n+d), d*(n+d), n^2+n*d+d^2]), [1,1,-1], 1, [1,2], [29,59], t->t>0],
 ["conic T=c^2",    (n,d)->prim([(2*n-d)*d, d^2-n^2, n^2-n*d+d^2]), [-2,-2,1], 1, [2,3], [29,59], t->t>1/2 && t<1],
 ["cubic P_c=2P_a", (n,d)->prim([n^3+2*d^3, 3*n*d^2, n^3-d^3]), [-2,0,1], 1, [2,1], [29,59], t->t>1],
 ["line a=b+c",     (n,d)->prim([n+d, n, d]), [-2,1,1], 1, [1,2], [29,59], t->t>0],
 ["cubic x(P_c-P_a)=0", (n,d)->prim([n^3+d^3, 2*n*d^2, n^3-d^3]), [-1,0,1], 3, [2,1], [29,179], t->t>1]
];
}
{
  for(f=1,#fam,
    my(F=fam[f], L0=F[2](F[5][1],F[5][2]), R0=rows(L0,F[6],5), ok=0, tried=0);
    if(matrank(R0)!=2 || relord(L0,F[3])!=F[4], error("example ", F[1]));
    print(F[1], ": example ", L0, " rows ", lift(R0), " at ", F[6]);
    \\ random members of the congruence class t = t0 mod p1 and mod p2, in the positive interval
    my(m=F[6][1]*F[6][2], t0=Mod(F[5][1],m)/F[5][2]);
    while(ok<40,
      my(d=random(10^6)+1, n);
      if(gcd(d,m)!=1, next);
      n = lift(t0*d) + m*(random(2*10^6)-10^6);
      if(gcd(n,d)!=1 || !F[7](n/d), next);
      my(L=F[2](n,d));
      if(L[1]==L[2] || L[2]==L[3] || L[1]==L[3] || Dl(L[1],L[2],L[3])==0, next);
      tried++;
      my(R=rows(L,F[6],5));
      if(R==0 || matrank(R)!=2, error("certificate lost at ", L));
      if(relord(L,F[3])!=F[4], error("relation lost at ", L));
      if(vecmin(L)<=0, error("not positive ", L));
      ok++);
    print("   40 random positive scalene members of the class: certificate and relation persist"));
  \\ the genus-one torsion family on Y^2 = X^3 - 48: multiples n*(4,4), n = 6 mod 90
  my(E=ellinit([0,-48]), G=[4,4], lineof(P)=prim([8+2*P[2], 8-2*P[2], P[1]^2]), R6);
  my(L6=lineof(ellmul(E,G,6))); R6=rows(L6,[29,89],5);
  print("quartic T^2=(a+b)c^3: n=6 line rows ", lift(R6), "  relation order ", relord(L6,[1,1,0]));
  foreach([96,186], n,
    my(P=ellmul(E,G,n), L=lineof(P), R=rows(L,[29,89],5));
    print("   n=", n, ": line has ", #Str(L[3]), " digits; mod 29 and 89 equal to n=6 line projectively: ",
          matrank(Mod(matconcat([L;L6]),29))==1 && matrank(Mod(matconcat([L;L6]),89))==1,
          "; F_5-rank ", matrank(R), "; relation order ", relord(L,[1,1,0]), "; |Y|<4: ", abs(P[2])<4));
  \\ density of the progression: first few n = 6 mod 90 with |Y(nG)| < 4 (numerically, real points)
  my(Er=ellinit([0,-48]), z=ellpointtoz(Er,G), cnt=0, list=List());
  forstep(n=6, 90*200, 90, my(Q=ellztopoint(Er, n*z)); if(#Q==2 && abs(real(Q[2]))<4 && real(Q[1])>0, listput(list,n)));
  print("n = 6 mod 90, n < 18000, with |Y(nG)| < 4 (numerical): ", #list, " values, first ", Vec(list)[1..min(5,#list)]);
}
