\\ Referee's independent checks for exotic/fibrations/PART2.md (PARI/GP 2.17).
\\ Run from this directory: nice -n 19 gp -fq part2_checks.gp
\\ Every check raises an error on failure; printed values are for the report.

default(parisizemax, 2^29); default(nbthreads, 1); default(threadsizemax, 2^28);
chk(c,msg)=if(!c,error(msg));

\\ ------------------------------------------------------------------ A. Ramanujan line
{
  my(t=1/3, r=[1,4,t^2,t+1]*9, h=10/9*9, B=matrix(3,3), s='s);
  \\ roots of (a,d,b,c) = (B00,B20,B21,B22) proportional to (1,4,t^2,t+1); B10 root = 9h
  chk(r==[9,36,1,12] && h==10, "roots at t=1/3");
  chk(1+12^3==9^3+10^3, "taxicab");
  \\ fill the board: B00,B20,B21,B22,B10 fixed; B12 = s, the rest by the common sum
  my(S=36^3+1+12^3, V=[9^3, s+999, 46657-s; 10^3, 47385-s, s; 36^3, 1, 12^3]);
  chk(S==48385, "common sum");
  for(i=1,3, chk(vecsum(V[i,])==S, "row sum"); chk(vecsum(V[,i])==S, "column sum"));
  \\ the four moving cells are linear in s with slopes +1,+1,-1,-1 and zeros
  print("A. board over t=1/3, common sum ", S, "; moving cells s, s+999, 47385-s, 46657-s: ok");
  \\ no affine point modulo 61 and 211 (all four cube conditions, zero allowed)
  my(cube=(a,p)->a%p==0 || ispower(Mod(a,p),3));
  my(aff=p->select(x->cube(x^3+999,p)&&cube(x^3-46657,p)&&cube(x^3-47385,p),[0..p-1]));
  chk(#aff(61)==0 && #aff(211)==0, "61/211");
  my(E=List()); forprime(p=5,5000, if(p%3==1 && !#aff(p), listput(E,p)));
  print("A. primes p<=5000, p=1 mod 3, with no affine point: ", Vec(E));
  \\ the four roots of a rational completion have the same exact denominator:
  \\ (N^3 + c D^3)/D^3 is in lowest terms when gcd(N,D)=1, for every integer c.
  my(bad=0); for(N=1,60,for(D=1,60, if(gcd(N,D)==1, foreach([999,-46657,-47385],c, bad+=denominator((N^3+c*D^3)/D^3)!=D^3))));
  chk(!bad,"denominators");
  \\ genus of the (Z/3)^r Kummer covers: 4 branch points for r=3, 5 for r=4
  chk(27*(-2)+4*(27-9)==2*10-2 && 81*(-2)+5*(81-27)==2*55-2, "genera");
  print("A. genus 10 (three conditions), genus 55 (four conditions): ok");
}

\\ ------------------------------------------------------------------ B. genus-four curve
{
  my(f=x^6+(x+1)^3-1, P=x^8+12*x^7+75*x^6+390*x^5+1651*x^4+5070*x^3+12675*x^2+26364*x+28561);
  chk(f==x*(x+1)*(x^4-x^3+x^2+3), "factorisation");
  print("B. disc f = ", factor(poldisc(f)));
  chk(polisirreducible(P), "P irreducible");
  my(R=polresultant(P, subst(P,x,x*y), x)/(y-1)^8);
  chk(type(R)=="t_POL" && #polcyclofactors(R)==0, "cyclotomic factor");
  \\ second route: a ratio of two Frobenius roots of order n lies in a field of degree <= 56,
  \\ so phi(n) <= 56; for all such n the char. poly of Frob^n must stay irreducible.
  my(cnt=0, nmax=0);
  for(n=1, 2*56^2, if(eulerphi(n)<=56,
     my(Pn=polresultant(subst(P,x,y), x-y^n, y));
     chk(polisirreducible(Pn), Str("Frob^",n," reducible")); cnt++; nmax=n));
  print("B. Frobenius polynomial at 13 irreducible, no root-of-unity ratios; Frob^n irreducible for all ",
        cnt, " n with phi(n)<=56 (largest ", nmax, ")");
  \\ Weil numbers: all roots of absolute value sqrt(13)
  chk(vecmax(apply(r->abs(abs(r)-sqrt(13)), polroots(P)))<1e-30, "Weil");
  my(P7=x^8+12*x^7+72*x^6+294*x^5+895*x^4+2058*x^3+3528*x^2+4116*x+2401);
  print("B. #J(F_7) = ", factor(subst(P7,x,1)), ", #J(F_13) = ", factor(subst(P,x,1)),
        ", gcd ", gcd(subst(P7,x,1), subst(P,x,1)));
  \\ 3-torsion: div(t/(t+1)) = 3(P0 - P_{-1}); on the curve t has three simple poles at infinity
  chk(poldegree(f)%3==0 && polcoef(f,6)==1, "unramified at infinity");
  \\ the four points
  foreach([[0,0],[1,2],[1/3,10/9],[-1/3,-8/9]], P0, chk(subst(f,x,P0[1])==P0[2]^3, "point"));
  print("B. points t = 0, 1, 1/3, -1/3 on the curve: ok");
}

\\ ------------------------------------------------------------------ C. planes
\\ jets: dimension of degree-3j forms vanishing to order j at all points
jetdim(pts,j,{modp=0})={
  my(mons=List(), d=3*j, M);
  for(a=0,d, for(b=0,d-a, listput(mons, x^a*y^b*z^(d-a-b))));
  M=matrix(#pts*j*(j+1)/2, #mons);
  my(row=0);
  for(i=1,#pts,
    my(p=pts[i], e1, e2);
    \\ complete p to a basis by two unit vectors
    e1=[1,0,0]; e2=[0,1,0];
    if(matdet(Mat([p~,e1~,e2~]))==0, e1=[1,0,0]; e2=[0,0,1]);
    if(matdet(Mat([p~,e1~,e2~]))==0, e1=[0,1,0]; e2=[0,0,1]);
    my(sub=[p[1]+U*e1[1]+W*e2[1], p[2]+U*e1[2]+W*e2[2], p[3]+U*e1[3]+W*e2[3]]);
    my(polys=vector(#mons, k, substvec(mons[k],[x,y,z],sub)));
    for(a=0,j-1, for(b=0,j-1-a,
      row++;
      for(k=1,#mons, M[row,k]=polcoef(polcoef(polys[k],a,U),b,W)))));
  if(modp, M=M*Mod(1,modp));
  #matker(M);
}
\\ chord-tangent law on the plane cubic F (projective points as column vectors)
ev(F,P)=substvec(F,[x,y,z],P);
same(P,Q)=cross(P,Q)==[0,0,0];
nrm(P)=P/content(P);
cross(P,Q)=[P[2]*Q[3]-P[3]*Q[2], P[3]*Q[1]-P[1]*Q[3], P[1]*Q[2]-P[2]*Q[1]];
third(F,P,Q)={
  my(G, V);
  if(!same(P,Q),
    G=ev(F,L*P+Q);              \\ = L*(c2 L + c1)
    chk(polcoef(G,3,L)==0 && polcoef(G,0,L)==0, "not on cubic");
    return(nrm(-polcoef(G,1,L)*P + polcoef(G,2,L)*Q)));
  my(g=[ev(deriv(F,x),P), ev(deriv(F,y),P), ev(deriv(F,z),P)]);
  chk(g!=[0,0,0], "singular point");
  foreach([[1,0,0],[0,1,0],[0,0,1],[1,2,3]], w, V=cross(g,w); if(V!=[0,0,0] && !same(V,P), break));
  G=ev(F,L*P+V);                \\ = c1 L + c0 (double root at L = infinity)
  nrm(-polcoef(G,0,L)*P + polcoef(G,1,L)*V);
}
gadd(F,O,P,Q)=third(F,O,third(F,P,Q));
{
  \\ the index-two plane: e1, e2, e3 = A00, A10, A01; u = A20, v = A02; p_ij = p_i0 + p_0j - e1
  my(e1=[1,0,0], e2=[0,1,0], e3=[0,0,1], u=[-4,-1,5], v=[2,-5,1], row=[e1,e2,u], col=[e1,e3,v], pts=List());
  for(i=1,3, for(j=1,3, listput(pts, row[i]+col[j]-e1)));
  pts=Vec(pts);
  my(vals=apply(p->p*[1,2,11]~, pts));
  print("C. values at (1,2,11): ", vals);
  chk(#Set(vals)==9 && vecmin(vals)>0, "physical point");
  my(nz=0); forsubset([9,3],s, nz+=matdet(Mat([pts[s[1]]~,pts[s[2]]~,pts[s[3]]~]))!=0);
  chk(nz==84, "triple determinants");
  my(mons=[x^3,y^3,z^3,x^2*y,x^2*z,y^2*x,y^2*z,z^2*x,z^2*y,x*y*z]);
  my(K=matker(matrix(9,10,i,k,substvec(mons[k],[x,y,z],pts[i]))));
  chk(#K==1, "unique cubic");
  my(F=sum(k=1,10,K[k,1]*mons[k]));
  F=F/content(F);
  my(Ej=ellinit(ellfromeqn(subst(F,z,1))));
  chk(Ej.disc!=0, "cubic singular");
  print("C. cubic ", F, " smooth; Jacobian j = ", Ej.j, ", torsion ", elltors(Ej)[1]);
  my(d=vector(6,j,jetdim(pts,j)));
  print("C. d_j (j=1..6) = ", d, "   [Halphen index 2 predicts 1,2,2,3,3,4]");
  chk(d==[1,2,2,3,3,4], "jet dimensions");
  \\ period by the chord-tangent law, origin O = p_00
  my(O=pts[1], T=third(F,O,O), S=O, eta);
  for(i=2,9, S=gadd(F,O,S,pts[i]));
  my(T3=gadd(F,O,gadd(F,O,T,T),T));
  eta=gadd(F,O,T3, third(F,S,T));   \\ -S = S * T
  chk(!same(eta,O), "period trivial");
  chk(same(gadd(F,O,eta,eta),O), "period not of order two");
  print("C. period of 3H - sum p_i on the cubic: nonzero, order exactly 2 (chord-tangent)");
  \\ control: the empty plane of the first report (infinite period): d_j = 1
  my(r=[[5,1,2],[17,-3,4],[40,2,-1]], s=[[1,0,0],[3,4,1],[8,-2,5]], q=List());
  for(i=1,3, for(j=1,3, listput(q, r[i]+s[j])));
  \\ modulo a prime the kernel can only grow, and d_j >= 1 always, so d_j = 1 mod p proves d_j = 1
  my(dq=vector(8,j,jetdim(Vec(q),j,1000000007)));
  chk(dq==vector(8,j,1), "control plane");
  print("C. control plane of the first report (infinite period): d_j = 1 for j = 1..8 (rank modulo 10^9+7)");
}

\\ ------------------------------------------------------------------ D. genus-ten line, factors
cubeclass(n)={my(F=factor(abs(n))); prod(i=1,#F~, F[i,1]^(F[i,2]%3))};
fermat(d)=ellinit([0,-432*cubeclass(d)^2]);
{
  \\ diagonal cubic alpha X^3 + beta Y^3 + gamma Z^3 has Jacobian X^3+Y^3 = alpha*beta*gamma
  foreach([[3,4,5],[1,2,7],[-1288,1261,27]], c,
    my(J=ellinit(ellfromeqn(c[1]*x^3+c[2]*y^3+c[3])), Fm=fermat(c[1]*c[2]*c[3]));
    chk(ellisisom(ellminimalmodel(J), ellminimalmodel(Fm))!=0, "diagonal cubic Jacobian"));
  \\ twisted Fermat cubic X^3+Y^3=d versus y^2 = x^3 - 432 d^2
  foreach([7,28,91,999], d, chk(ellisisom(ellminimalmodel(ellinit(ellfromeqn(x^3+y^3-d))), ellminimalmodel(fermat(d)))!=0, "Fermat model"));
  print("D. Jacobians of diagonal and Fermat cubics: models confirmed by ellisisom");
  \\ quotient formulas, symbolically
  my(a='a,b='b,c='c, zz='zz);
  my(disc=(a+b+zz^3)^2-4*(a*b+c*zz^3));
  chk(disc==zz^6+2*(a+b-2*c)*zz^3+(a-b)^2, "genus-two quotient");
  my(k='k, X='X, xi=X+1/X, H2=X^6+k*X^3+1);
  chk(H2*(X+1)^2/X^4 == (xi+2)*(xi^3-3*xi+k), "elliptic quotient");
  my(Uu='Uu, w=1/Uu, sp=k-2, quart=w*(w^3-6*w^2+9*w+sp));
  \\ (xi+2)(xi^3-3xi+k) at xi=-2+w equals w^4-6w^3+9w^2+(k-2)w; then x = sp*U, y = sp*V*U^2
  chk(subst((W+2)*(W^3-3*W+k),W,-2+w) == quart, "translation");
  chk(simplify(sp^2*Uu^4*quart) == (sp*Uu)^3+9*(sp*Uu)^2-6*sp*(sp*Uu)+sp^2, "Weierstrass model");
  print("D. quotient identities (genus two, involution, Weierstrass model [0,9,0,-6(k-2),(k-2)^2]): ok");
  \\ rows of the table, all twelve genus-two factors: image of P - I_+ in E(K) has positive height
  my(roots=[-999,0,46657,47385], known=[46656,45657,729,1]);
  for(skip=1,4,
    my(S=vecextract(roots, 15-2^(skip-1)), s0=known[skip], hts=vector(3), ranks);
    foreach(S, r, chk(ispower(s0-r,3), "rational point on C_S"));
    my(diffs=[S[2]-S[1], S[3]-S[1], S[3]-S[2], (S[2]-S[1])*(S[3]-S[1])*(S[3]-S[2])]);
    ranks=vector(4,i, my(R=ellrank(fermat(diffs[i]))); chk(R[1]==R[2],"rank"); R[1]);
    for(kk=1,3,
      my(ab=vecextract(S, 7-2^(kk-1)), A=ab[1], Bb=ab[2], C=S[kk], z0, Y0);
      chk(ispower((s0-A)*(s0-Bb)/(s0-C),3,&z0), "z0");
      Y0=2*s0-A-Bb-z0^3;
      chk(Y0^2==z0^6+2*(A+Bb-2*C)*z0^3+(A-Bb)^2, "point on genus two");
      my(C0=A-Bb, nf=nfinit(t^3-C0), th=Mod(t,t^3-C0), kq=2*(A+Bb-2*C)/C0, sp=kq-2);
      chk(!ispower(C0,3), "cube radicand");
      my(X0=z0/th, H0=Y0/C0, xi0=X0+1/X0, V0=H0*(X0+1)/X0^2);
      chk(H0^2==X0^6+kq*X0^3+1, "point over K");
      my(E=ellinit([0,9,0,-6*sp,sp^2],nf), Pt=[sp/(xi0+2), sp*V0/(xi0+2)^2], Ip=[0,sp]);
      chk(ellisoncurve(E,Pt) && ellisoncurve(E,Ip), "image points");
      hts[kk]=ellheight(E, elladd(E,Pt,ellneg(E,Ip))));
    chk(vecmin(hts)>1e-3, "torsion image");
    print("D. S = ", S, ": Fermat ranks ", ranks, ", heights of the images of P - I_+ in E(K): ", apply(h->Strprintf("%.3f",h), hts),
          " -> lower bound ", vecsum(ranks)+3));
  \\ second row, rational elliptic quotients and cubic fields
  my(w=[-999,46657,47385]);
  for(kk=1,3,
    my(ab=vecextract(w,7-2^(kk-1)), A=ab[1], Bb=ab[2], C=w[kk], sp=2*(A+Bb-2*C)/(A-Bb)-2, E=ellinit([0,9,0,-6*sp,sp^2]), R=ellrank(E));
    chk(R[1]==R[2], "rational rank");
    print("D. c = ", C, ": radicand ", cubeclass(A-Bb), ", rank E(Q) = ", R[1], " (analytic rank ", ellanalyticrank(E)[1], ")"));
}

\\ ------------------------------------------------------------------ E. rectangles
{
  my(a='a,b='b,c='c,e=b+c-a);
  chk(b*c-a*e==(b-a)*(c-a), "determinant identity");
  chk(a*e+b*c==(a+b)*(a+c)-2*a^2, "permanent identity");
  \\ torsion of X^3+Y^3=d (y^2=x^3-432d^2) for cube-free d <= 200
  my(bad=List());
  for(d=1,200, if(cubeclass(d)==d, my(T=elltors(fermat(d))[1]); if(T!=if(d==1,3,if(d==2,2,1)), listput(bad,d))));
  chk(#bad==0, "torsion of Fermat twists");
  my(zero=List());
  for(d=1,20, if(cubeclass(d)==d, my(R=ellrank(fermat(d))); if(R[2]==0, listput(zero,d))));
  print("E. torsion of X^3+Y^3=d: Z/3 (d=1), Z/2 (d=2), trivial otherwise, all cube-free d<=200; proven rank 0 for cube-free d<=20: ", Vec(zero));
}
