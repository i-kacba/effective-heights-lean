\\ Independent arithmetic checks. No input files or factorisation of large steps.
require(b,msg) = if(!b, error(msg));
zpt(P) = if(#P==1, 0, -P[1]/P[2]);
dep(P,p) = if(#P==1, oo, -valuation(P[1],p)/2);
iscell(m,d,h,p) = {for(i=-1,1,for(j=-1,1,if(!issquare(m+i*h+j*d+O(p^100)),return(0)))); 1};
eqmod(a,b,p,k) = {
  my(v=a-b);
  require(padicprec(v,p)>=k && valuation(v,p)>=k,Str("failed congruence at ",p,"^",k))
};
rootpt(x,d,y,p) = {
  my(t=sqrt(x*(x^2-d^2)+O(p^180)),n=valuation(y,p)+if(p==2,2,1));
  if(valuation(t-y,p)<n,t=-t);
  require(valuation(t-y,p)>=n,"no aligned branch"); [x,t]
};

\\ Jets of 2 y0 times the translated elliptic logarithm, in the increment h.
\\ Its derivative is (1+(f(m+h)-f(m))/y0^2)^(-1/2). Here m=1.
\\ Evaluating at h=p^s u gives restricted integral series after normalization.
jets(p,s,d,a,b,C,k) = {
  my(Y=1-d^2, y=sqrt(Y+O(p^190)), E=ellinit([-d^2,0]), n=55, h='x+O('x^(n+1)));
  my(g=intformal((1+((3-d^2)*h+3*h^2+h^3)/Y)^(-1/2)), base=0);
  if(C,
    my(A=ellmul(E,[1,y],C), z=zpt(A));
    require(dep(A,p)>=3,"central multiple too shallow for the jet");
    \\ z + O(z^5) suffices mod p^19 at p=59, and more terms guard the lift.
    base = 2*y*sum(j=0,5,(-1)^j*binomial(2*j,j)*d^(2*j)*z^(4*j+1)/(4*j+1)));
  (base+sum(j=1,n,(a*(-1)^j+b)*polcoef(g,j)*p^(s*j)*'u^j))/p^k
};

henselcase(p,s,d,a,b,C,k,exceptional=0) = {
  my(y=sqrt(1-d^2+O(p^190)), E=ellinit([-d^2,0]), F=jets(p,s,d,a,b,C,k), F1=deriv(F,'u));
  for(j=0,poldegree(F),require(valuation(polcoef(F,j),p)>=0,"nonintegral normalized coefficient"));
  my(U=0);
  for(j=1,p-1,if(valuation(subst(F,'u,j),p)>=1 && valuation(subst(F1,'u,j),p)==0,U=j;break));
  require(U!=0,"no simple unit root");
  my(initial=U);
  for(j=1,14,
    my(h=subst(F,'u,U)/p^j,dh=subst(F1,'u,U));
    require(valuation(h,p)>=0,"lost Hensel digit");
    U+=p^j*lift(Mod(-lift(h+O(p)),p)/Mod(lift(dh+O(p)),p)));
  my(S=p^s*U, P=[1,y],Pm=rootpt(1-S,d,y,p),Pp=rootpt(1+S,d,y,p));
  require(iscell(1,d,S,p),"local board cells");
  for(i=1,2,for(j=-2,2,require(valuation(i*S+j*d,p)<s+15,"distinct lifted cells")));
  my(Tm=ellsub(E,Pm,P),Tp=ellsub(E,Pp,P),V=elladd(E,ellmul(E,Tm,a),ellmul(E,Tp,b)), R=elladd(E,ellmul(E,P,C),V));
  require(dep(R,p)>=k+14,"lifted relation too shallow");
  if(p>2,
    my(delta=b-a,sigma=b+a,H=S/(2*y)*(delta-sigma*(3-d^2)*S/(4*y^2)));
    require(dep(Tm,p)==s && dep(Tp,p)==s,"odd aligned depth");
    eqmod(zpt(V),H,p,3*s+min(s,valuation(delta,p)));
    if(C,eqmod(zpt(ellmul(E,P,C)),-H,p,3*s)),
    require(dep(Tm,p)==s-1 && dep(Tp,p)==s-1 && dep(ellsub(E,Pp,Pm),p)==s,"dyadic edge depths"));
  if(C && d%p==0,require(valuation(C,p)==s+valuation(b-a,p)-(p==2),"shared valuation"));
  if(!C,require(valuation(b-a,p)==if(p==2,s-1,s+valuation(3-d^2,p)),"zero-word valuation"));
  if(exceptional,require(valuation(3-d^2,p)==5 && dep(V,p)==4 && dep(ellmul(E,P,C),p)==4,"quartic counterexample"));
  print("Hensel p=",p," s=",s," Delta=",b-a," C=",C," u mod p=",initial," residual depth >= ",k+14)
};

rationalpairs() = {
  my(d=4896,x=145^2,y=127*145*161,P=[x,y], E=ellinit([-d^2,0]), counts=[0,0,0,0],hP=ellheight(E,P)/2);
  my(low=1000,high=0,ext=0,finite=0, bad=2*d*y);
  forstep(q=3,65,2,
    my(Q=ellmul(E,P,q),S=Q[1]-x,b=sqrtint(denominator(Q[1])),A=abs(S*b^2),U=A,g);
    \\ Strip exactly the excluded support. At every remaining p|A, b is a unit.
    while((g=gcd(U,bad))>1,U/=g);
    my(Np=gcd(U,(Q[2]-y)*b^3),Nm=gcd(U,(Q[2]+y)*b^3));
    require(Np*Nm==U && gcd(Np,Nm)==1,"unit sign split");
    for(i=1,2,
      my(eta=3-2*i,N=if(i==1,Np,Nm),B=sqrtint(denominator(ellmul(E,P,q-eta)[1])));
      require(B%N==0,"unit phase outside denominator");
      my(slack=(q-eta)^2*hP-log(N));
      if(q<=23,low=min(low,slack); high=max(high,slack));
      if(q>23 && slack>25 && !ext,print("outside the sample q=",q," eta=",eta," slack=",precision(slack,9));ext=1));
    forprime(p=2,131,
      my(s=valuation(S,p),l=valuation(y^2,p));
      if(s<=l || (p==2 && s<3) || !iscell(x,d,S,p), next);
      my(eta=if(valuation(Q[2]-y,p)>=l/2+if(p==2,2,1),1,-1),C=q-eta,R=ellmul(E,P,C));
      my(T=ellsub(E,ellmul(E,Q,eta),P),Tminus=ellsub(E,rootpt(x-S,d,y,p),P));
      my(want=if(p==2,s-1,s-l/2));
      require(dep(T,p)==want && dep(Tminus,p)==want,"pair depth");
      if(p==2,
        require(valuation(C,p)==s-1,"dyadic word"); counts[1]++,
        if(l,
          require(valuation(C,p)>=s-l && dep(R,p)==l/2+valuation(C,p),"nonunit word"); counts[2]++,
          my(H=S/(2*y)*(eta-eta*(3*x^2-d^2)*S/(4*y^2)));
          \\ Oriented coefficients (0,-q,eta), central sum eta-q. Negate R.
          eqmod(zpt(R),H,p,3*s);
          if(d%p && !finite,
            my(Sp=S+p^(3*s),newpoint=rootpt(x+Sp,d,y,p), mismatch=ellsub(E,newpoint,ellmul(E,Q,eta)));
            require(iscell(x,d,Sp,p) && dep(mismatch,p)==3*s,"finite precision is not exact");
            print("shift by p^(3s): q=",q," p=",p," s=",s," residual depth=",dep(mismatch,p));finite=1);
          if(d%p==0,require(valuation(C,p)==s,"shared odd word");counts[3]++,counts[4]++)))));
  print("rational pair/place tests [2, nonunit odd, shared odd, good unit odd]: ",counts);
  print("unit-only slack, q=3,5,...,23: ",precision(low,9)," to ",precision(high,9))
};

run() = {
  \\ Zero sum, common unit roots, including nonminimal physical models.
  henselcase(59,1,11,1,1+59^2,0,3);
  henselcase(5,2,25,1,1+5^2,0,4);
  henselcase(3,1,9,1,10,0,3);
  henselcase(2,3,16,1,5,0,5);
  henselcase(3,2,9,1,4,54,3);
  henselcase(5,2,25,1,6,250,3);
  henselcase(2,5,16,1,3,32,6);
  \\ All three unit roots 1,1+d,1-d are squares mod 59 at d=11 mod 59.
  \\ The quartic becomes visible before the putative leading term.
  my(d=153732358,E=ellinit([-d^2,0]),y=sqrt(1-d^2+O(59^150)));
  eqmod(y,23,59,1);
  require(ellorder(ellinit([-d^2,0],59),[1,Mod(23,59)])==15,"reduction order");
  eqmod(zpt(ellmul(E,[1,y],15))/59,43,59,1);
  henselcase(59,1,153732358,1,1+59^4,166356990,4,1);
  henselcase(59,1,153732358,1,1,166356990,4,1);
  rationalpairs();
};
iferr(run(),err,print(err);quit(1));
quit
