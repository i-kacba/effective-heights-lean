\\ Independent referee re-implementation of the packet census (classical/packet-rank2, section 5).
\\ Run: gp -fq scan_check.gp      (env SCAN_H overrides the height box, default 30)
\\ Heights: hhat = ellheight/2 (the (1/2)h(x) normalisation of the Gram estimates and of Voutier-Yabuta).
default(realprecision, 80);
Hbox = if(getenv("SCAN_H"), eval(getenv("SCAN_H")), 30);

Dl(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
marks(a,b,c) = [[4*b*c, 4*(a^3-b^3-c^3)], [4*c*a, 4*(b^3-c^3-a^3)], [4*a*b, 4*(c^3-a^3-b^3)]];

\\ ---- lower bound for the rank of <P1,P2,P3> modulo torsion -------------------------------
\\ For p = 2 mod 3, p > 3, p not dividing D: E(F_p) has p+1 points.  For a prime l >= 5 with
\\ l || p+1 the map E(Q) -> E(F_p)[l] = Z/l, P -> ((p+1)/l) P, kills rational torsion (exponent | 6).
\\ Each such map gives a row of F_l-coordinates; the F_l-rank of the stacked rows bounds the rank.
dlog(F, g, Q, l) = { my(R=[0]); for(j=0, l-1, if(R==Q, return(j)); R=elladd(F,R,g)); error("dlog"); }
lowrank(D, M, want) = {
  forprime(l=5, 23,
    my(Acc=0, nrows=0, used=List());
    forprime(p=5, 6000,
      if(p%3!=2 || (p+1)%l || ((p+1)/l)%l==0 || D%p==0, next);
      my(F=ellinit([0,0,0,0,16*D], p), m=(p+1)/l, im=vector(3,i,ellmul(F, M[i]*Mod(1,p), m)), g=0);
      for(i=1,3, if(im[i]!=[0], g=im[i]; break));
      if(g==0, next);
      my(row=vector(3,i,Mod(dlog(F,g,im[i],l), l)), A);
      A = if(nrows==0, Mat(row), matconcat([Acc; row]));
      if(matrank(A) > nrows, Acc=A; nrows++; listput(used, p));
      if(nrows==want, return([l, Vec(used), lift(Acc)])));
  );
  0;
}

\\ exact check that v.(P1,P2,P3) is torsion; returns the order or 0
relorder(E, M, v) = { my(Q=[0]); for(i=1,3, if(v[i], Q=elladd(E,Q,ellmul(E,M[i],v[i])))); ellorder(E,Q); }


\\ minimum of a positive definite binary form (Lagrange-Gauss reduction)
gaussmin(Q) = {
  my(u=[1,0]~, w=[0,1]~, n=(x)->(x~*Q*x));
  if(n(u)>n(w), [u,w]=[w,u]);
  while(1, my(m=round((u~*Q*w)/n(u))); w=w-m*u; if(n(w)>=n(u), break); [u,w]=[w,u]);
  n(u);
}
\\ signed sixth-power-free part
core6(D) = { my(f=factor(abs(D)), r=sign(D)); for(i=1,#f~, r*=f[i,1]^(f[i,2]%6)); r; }
\\ formal-group part of the common depth at primes p >= 5 (depth of t = x^3/(16D) in units of log p / 6)
Kfg(a,b,c,D) = {
  my(t=[4*b^3*c^3, 4*c^3*a^3, 4*a^3*b^3]/D, f=factor(abs(D))[,1], K=0.);
  for(i=1,#f, my(p=f[i]); if(p<5, next);
    K += vecmin(vector(3,j,max(0,-valuation(t[j],p))))*log(p)/6);
  K;
}

canon(w) = { my(s=vecsort(w), t=vecsort(-w)); if(lex(s,t)<=0, s, t); }

{
  my(seen=Map(), lines=List());
  for(c=1,Hbox, for(b=-Hbox,Hbox, for(a=-Hbox,Hbox,
    if(!a || !b || a==b || b==c || a==c || gcd([a,b,c])!=1, next);
    if(max(max(abs(a),abs(b)),abs(c))>Hbox, next);
    if(Dl(a,b,c)==0, next);
    my(key=canon([a,b,c]));
    if(!mapisdefined(seen,key), mapput(seen,key,1); listput(lines,key)))));
  lines = Vec(lines);
  print("primitive scalene lines with abcD != 0 and H <= ", Hbox, ": ", #lines);

  my(r3=0, r2=0, r1=0, bad=0, words=Map(), pos=0, worst=-100., worstfloor=100., lat=100., trlow=100.);
  for(n=1,#lines,
    my(L=lines[n], a=L[1], b=L[2], c=L[3], D=Dl(a,b,c), M=marks(a,b,c), E=ellinit([0,0,0,0,16*D]),
       G=ellheightmatrix(E,M)/2, H=vecmax(abs(L)), ev=qfjacobi(G)[1], nr=#select(e->e>1e-40, ev));
    \\ upper and lower bounds of the Gram estimates (numerical sanity check on every line)
    worst = max(worst, vecmax(vector(3,i,G[i,i])) - log(H));
    trlow = min(trlow, trace(G) - log(H));
    if(nr==3,
      if(lowrank(D,M,3), r3++, bad++; print("no rank-3 certificate ", L)); next);
    if(nr==2,
      my(x=vector(3,j,G[1,j]+Pi*G[2,j]+exp(1)*G[3,j]), v=lindep(x), o);
      v = v/content(v); o = relorder(E,M,v);
      if(!o, bad++; print("relation not exact ", L, " ", v); next);
      if(!lowrank(D,M,2), bad++; print("no rank-2 certificate ", L); next);
      r2++; if(a*c>0, pos++);
      my(key=[canon(v~), o, a*c>0]); mapput(words,key, if(mapisdefined(words,key), mapget(words,key), 0)+1);
      \\ lattice of the marks modulo torsion: Z^3/(Z v) with the form G
      my(U=mathnf(Mat(v~),1)[2], W=(U~)^(-1), G2, mu, A, lam=v~, h=vecmax(vector(3,i,G[i,i])), kfg, dd, mu0);
      if(W[,3]!=v && W[,3]!=-v, error("basis ", W, v));
      G2 = (W~*G*W)[1..2,1..2];
      mu = gaussmin(G2); A = sqrt(matdet(G2));
      kfg = Kfg(a,b,c,D); dd = core6(D);
      mu0 = max(max(0.074, kfg-0.354), log(abs(dd))/36-0.265);
      if(A < sqrt(3)*mu/2 - 1e-30, error("Hermite"));
      if(norml2(lam) > (trace(G)/(sqrt(3)*mu))^2 + 1e-20, error("l2 bound ", L));
      if(normlp(lam) > 2*h/(sqrt(3)*mu) + 1e-20, error("sup bound ", L));
      if(sqrt(norml2(lam)) > sqrt(3)*(log(H)+0.63445)/mu0, error("mu0 bound ", L));
      lat = min(lat, mu - mu0);
      worstfloor = min(worstfloor, trace(G)/(sqrt(3)*mu) - sqrt(norml2(lam)));
      next
    );
    if(nr==1,
      \\ two independent exact relations needed: test small pairwise words exactly
      my(rels=List());
      for(i=1,3, for(j=i+1,3, my(x=[G[i,i]+Pi*G[i,j], G[i,j]+Pi*G[j,j]], w=lindep(x), v=vector(3)); v[i]=w[1]; v[j]=w[2];
          if(relorder(E,M,v), listput(rels,v))));
      if(#rels>=2 && matrank(matrix(#rels,3,i,j,rels[i][j]))>=2 && lowrank(D,M,1),
         r1++; print("rank one (certified): ", L, " relations ", Vec(rels)); next));
    bad++; print("unresolved numerical rank ", nr, " at ", L);
  );
  print("rank 3: ", r3, "   rank 2: ", r2, " (positive ", pos, ")   numerical rank <= 1: ", r1, "   unresolved: ", bad);
  print("words [canonical word, order of relation value, positive]: ", Mat(words));
  print("rank-two lines: min (mu - mu0) = ", lat, "   min (trG/(sqrt3 mu) - |lambda|_2) = ", worstfloor);
  print("max over all lines of  max_i hhat(P_i) - log H  = ", worst, "   (claimed bound 0.63445)");
  print("min over all lines of  trace(G) - log H         = ", trlow, "   (claimed bound -(log 8)/6 - 3*0.5216 = ", -log(8)/6-3*0.5216, ")");
}
