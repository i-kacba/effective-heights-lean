\\ Referee's independent recomputation of PART4 section 3 (rows 2 and 3: Chabauty at 2, sieve at 11).
\\ Independent of the author's scripts except for the witness abscissae (data, checked on the curve):
\\  * 2-saturation with PARI's ellisdivisible over the number field;
\\  * logarithms of global points by the group law in F (x) Q_2 = K1 x K3 (own arithmetic, multiplier
\\    found by search, formal log with three terms);
\\  * the integral A(v) built from dX/(2H) along the parametrised disk by explicit power series
\\    (no closed form for the differential), reduced mod 2, zeros by Hensel;
\\  * a direct test of the analytic continuation: at many v the group-law logarithm of Q(v) is
\\    compared with the series;
\\  * the coefficients of the extra zero and the sieve at the two degree-one places over 11.
\\ Run from this directory: nice -n 19 gp -fq part4_twoadic.gp < /dev/null
read("part4_lib.gp");
read("../../exotic/fibrations/quartic_points.gp");
K=qfield(); PR=220; J=110;
F2=factorpadic(f,2,PR)[,1]; chk(#F2==2 && poldegree(F2[1])==1 && poldegree(F2[2])==3, "2 splits as 1+3");
F2=apply(h->'y^poldegree(h)+sum(j=0,poldegree(h)-1,polcoef(h,j)*'y^j),F2);   \\ exact monic leading term
L1=LOC(2,F2[1],PR); L3=LOC(2,F2[2],PR); LL=[L1,L3];
chk(polisirreducible(Mod(1,2)*apply(truncate,F2[2])), "cubic factor not unramified");

\\ group-law logarithm of a point given in both completions: returns [log in K1, log in K3]
glog(L,Pv,C6)={
  my(R=Pv, m=1);
  while(#R>1 && lv(L,R[1])>=0, m++; R=eadd(L,R,Pv); chk(m<5000, "no multiple in the formal group"));
  if(#R==1, return(0));
  while(lv(L,-R[1]*inv(L,R[2]))<12, R=eadd(L,R,R); m*=2);
  my(lg=flog(L,R,C6)); chk(lg[2]>=PR/2, "formal log truncation"); lg[1]/m;
};
logvec(P,B)=concat(coords(L1,glog(L1,apply(z->emb(L1,z),P),emb(L1,B^2))), coords(L3,glog(L3,apply(z->emb(L3,z),P),emb(L3,B^2))));
\\ local point Q(v) on the parametrised disk, ctx = [Z, e, k, W, e1, e3]
qpoint(vv,ctx)={
  my(Z=ctx[1],ee=ctx[2],k=ctx[3],W=ctx[4],zz=Z*sqrtn(1-ee*vv^3,3),out=vector(2));
  for(s=1,2, my(L=LL[s], ev=ctx[4+s], w);
    if(s==1, w=Mod(vv/2^k,L[2]),
      my(tw=(ev[3]-ev[1]*zz^3)*inv(L,ev[2])); w=W; for(j=1,12, w=w-(w^3-tw)*inv(L,3*w^2)));
    out[s]=[-4*ev[1]*ev[2]*zz*w*inv(L,ev[4]^2), 4*ev[1]*ev[2]*(ev[1]*zz^3-ev[2]*w^3)*inv(L,ev[4]^3)]);
  out;
};
dlogv(vv,ctx,B)={my(Q=qpoint(vv,ctx)); concat(coords(L1,glog(L1,Q[1],emb(L1,B^2))), coords(L3,glog(L3,Q[2],emb(L3,B^2))))};

\\ power series as coefficient vectors (index n+1 <-> v^n), truncated at degree J
smul(A,B)=vector(J+1,n,sum(k=0,n-1,A[k+1]*B[n-k]));
sinv(A,L)={my(i0=inv(L,A[1]),h=A*i0,g=vector(J+1)); g[1]=1; for(n=1,J, g[n+1]=-sum(k=1,n,h[k+1]*g[n-k+1])); g*i0};
sder(A)=vector(J+1,n,if(n<=J,n*A[n+1],0));
sint(A)=vector(J+1,n,if(n==1,0,A[n-1]/(n-1)));
cuberootseries(c0,e,L)=vector(J+1,n,if((n-1)%3,0,binomial(1/3,(n-1)\3)*(-e)^((n-1)\3)))*c0;
sev(A,v)=sum(n=0,J,A[n+1]*v^n);

row(i)={
  my(r=rowdata(i), a=r[1], b=r[2], c=r[3], u=r[4], B=r[5], E=ellinit([0,B^2],K), P=qbasis(K,i));
  foreach(P,Q, chk(ellisoncurve(E,Q), "witness"));
  chk(!ispower(abs(nfeltnorm(K,B)),3), "B a cube (2-torsion)");
  \\ 2-saturation: no nonempty subset sum is divisible by 2 (replace and repeat if one is)
  my(changed=1, repl=0);
  while(changed, changed=0;
    forsubset(#P,S, if(#S, my(Q=[0],H); for(jj=1,#S,Q=elladd(E,Q,P[S[jj]]));
      if(ellisdivisible(E,Q,2,&H), P[S[#S]]=H; repl++; changed=1; break))));
  print("row ",i,": 2-saturation replacements ",repl);
  \\ local data
  my(e1=[emb(L1,a),emb(L1,b),emb(L1,c),emb(L1,u)], e3=[emb(L3,a),emb(L3,b),emb(L3,c),emb(L3,u)]);
  print("row ",i,": valuations of (a,b,c) at K1 ",vector(3,j,lv(L1,e1[j])),", at K3 ",vector(3,j,lv(L3,e3[j])));
  my(k=(lv(L1,e1[2])-2)/3, c1=coeffs(L1,e1[3])[1], b1=coeffs(L1,e1[2])[1], a2=coeffs(L1,e1[1])[1]);
  chk(type(k)=="t_INT", "k");
  my(Z=sqrtn(c1/a2,3), ee=b1/(2^(3*k)*c1), c3=e3[3], b3=e3[2]);
  my(tW=(c3-c1)*inv(L3,b3), W=Mod(lift(lift(resid(L3,tW)^5))*(1+O(2^PR)),L3[2]));
  for(j=1,12, W=W-(W^3-tW)*inv(L3,3*W^2)); chk(lv(L3,W^3-tW)>=PR-10, "cube root W");
  my(ss=b1*inv(L3,2^(3*k)*(c3-c1)));
  chk(valuation(ee,2)==1 && lv(L3,ss)==2, "valuations of e, s");
  \\ global logarithms and the annihilating functional
  my(M=matconcat(apply(Q->logvec(Q,B),P)));
  my(lam=vector(4,j,(-1)^j*matdet(vecextract(M,setminus([1..4],[j]),[1..3]))), mv=vecmin(apply(x->valuation(x,2),lam)));
  lam=lam/2^mv;
  print("row ",i,": minors divided by 2^",mv,"; lambda mod 4096 ",apply(x->truncate(x)%4096,lam));
  \\ power series of the parametrised disk: v -> (z, w1) in K1 and (z, w3) in K3
  my(zs=cuberootseries(Z,ee,L1));                      \\ z(v) in Q_2
  my(w1=vector(J+1,n,if(n==2,1/2^k,0)));
  my(w3=vector(J+1,n,if((n-1)%3,0,binomial(1/3,(n-1)\3)*ss^((n-1)\3)))*W);
  my(Iv=List());
  for(s=1,2, my(L=LL[s], ev=if(s==1,e1,e3), zz=apply(x->Mod(x,L[2]),zs), ww=if(s==1,apply(x->Mod(x*1,L[2]),w1),w3));
    my(X=smul(zz,ww)*(-4*ev[1]*ev[2]*inv(L,ev[4]^2)));
    my(z3=smul(smul(zz,zz),zz), wcube=smul(smul(ww,ww),ww));
    my(H=(ev[1]*z3-ev[2]*wcube)*(4*ev[1]*ev[2]*inv(L,ev[4]^3)));
    my(om=smul(sder(X),sinv(2*H,L)));
    listput(Iv,sint(om)));
  \\ scalar series  A(v) = lambda(I(v)) - lambda(I(v_*))
  my(vs=2^k, Acoef=vector(J+1,n, lam[1]*coords(L1,Iv[1][n])[1] + lam[2..4]*coords(L3,Iv[2][n])));
  Acoef[1]=-sum(n=1,J,Acoef[n+1]*vs^n);
  my(vmin=vector(J+1,n,my(t=valuation(Acoef[n],2)); if(t==oo,10^6,t)));
  chk(vecmin(vmin)>=0, "non-integral coefficient");
  \\ observed valuations against the a-priori bound floor(n/3) - 1 - floor(log2(n+2)) for degree n
  my(bnd=vector(J+1,n,(n-1)\3-1-logint(n+1,2)));
  print("row ",i,": min over n of (valuation - bound) = ",vecmin(vector(J+1,n,vmin[n]-bnd[n])),"; valuations at degrees 100..110: ",vmin[101..J+1]);
  chk(vecmin(vector(J+1,n,vmin[n]-bnd[n]))>=0, "coefficients below the a-priori bound");
  chk(bnd[J+1]>=24, "truncation too early");
  my(red=Pol(vector(J+1,n,Mod(truncate(Acoef[J+2-n]),2))));
  print("row ",i,": A(v) mod 2 = ",lift(red),"; coefficient valuations of degrees 0..8: ",vmin[1..9]);
  \\ zeros: Hensel in each residue class (derivative is a unit)
  my(dA=vector(J,n,n*Acoef[n+1]), zeros=List());
  foreach([0,1],r0, my(vv=r0+O(2^60));
    chk(valuation(sum(n=0,J-1,dA[n+1]*vv^n),2)==0, "derivative not a unit");
    for(it=1,8, vv=vv-sev(Acoef,vv)/sum(n=0,J-1,dA[n+1]*vv^n));
    chk(valuation(sev(Acoef,vv),2)>=50, "Hensel"); listput(zeros,vv));
  my(zv=Vec(zeros), known=select(x->valuation(x-vs,2)>=40,zv), extra=select(x->valuation(x-vs,2)<40,zv));
  chk(#known==1 && #extra==1, "zero count");
  my(vx=extra[1]); print("row ",i,": zeros of A on Z_2: v_* = ",vs," and v_x = ",truncate(vx)%2^18," mod 2^18");
  my(ctx=[Z,ee,k,W,e1,e3]);
  my(base=dlogv(vs+O(2^PR),ctx,B), worst=oo);
  foreach([0,1,2,3,5,6,7,9,10,13,22,37,101,vx], vv,
    my(direct=dlogv(vv+O(2^PR),ctx,B)-base, ser=concat(coords(L1,sev(Iv[1],vv)-sev(Iv[1],vs)), coords(L3,sev(Iv[2],vv)-sev(Iv[2],vs))));
    worst=min(worst, vecmin(apply(x->valuation(x,2),direct-ser))));
  print("row ",i,": group-law log minus series, minimum valuation over 14 sample parameters: ",worst);
  chk(worst>=20, "analytic continuation test failed");
  \\ coefficients of the extra zero in the saturated basis, and of the known point
  my(lx=dlogv(vx,ctx,B), lk=base, sol=matsolve(M[1..3,],lx[1..3]), solk=matsolve(M[1..3,],lk[1..3]));
  chk(valuation(M[4,]*sol-lx[4],2)>=12, "extra zero not in the span (4th coordinate)");
  my(c4=apply(x->truncate(x)%4,sol~), k4=apply(x->truncate(x)%4,solk~));
  print("row ",i,": coefficients mod 4 of the extra zero ",c4," (precision ",vecmin(apply(x->padicprec(x,2),sol)),"), of the known point ",k4);
  [E,P,c4,k4,a,b,c,u,B];
};

\\ sieve at the degree-one places over 11
sieve11(data)={
  my(E=data[1],P=data[2],a=data[5],b=data[6],c=data[7],u=data[8],B=data[9]);
  my(res=List());
  foreach(polrootsmod(f,11),g0, my(red=x->Mod(subst(lift(x),'y,lift(g0)),11));
    my(Eb=ellinit([0,red(B)^2]), ex=ellgroup(Eb)[1]); chk(ex==12, "exponent at 11");
    my(Pb=apply(Q->apply(red,Q),P));
    my(sets=vector(2,t, my(cf=if(t==1,data[3],data[4]), R=[0], keep=List());
      for(i=1,#Pb, R=elladd(Eb,R,ellmul(Eb,Pb[i],cf[i]))); R=ellmul(Eb,R,3);
      for(z=0,11, my(Q);
        if(z==11, Q=[0],
          my(T=(red(c)-red(a)*z^3)/red(b), w=T^7); \\ unique cube root in F_11 (3*7 = 21 = 1 mod 10)
          chk(w^3==T, "cube root mod 11");
          Q=[-4*red(a)*red(b)*z*w/red(u)^2, 4*red(a)*red(b)*(2*red(a)*z^3-red(c))/red(u)^3]);
        if(ellmul(Eb,Q,3)==R, listput(keep,z))); Vec(keep)));
    listput(res,[lift(g0),sets]));
  res=Vec(res);
  print("sieve at 11 (place g = r: [z allowed for the extra zero, z allowed for the known point], 11 = oo): ",res);
  chk(#setintersect(Set(res[1][2][1]),Set(res[2][2][1]))==0, "sieve does not separate");
  res;
};
{
  my(d2=row(2), s2=sieve11(d2));
  chk(setsearch(Set(s2[1][2][2]),1) && setsearch(Set(s2[2][2][2]),1), "known z=1 lost");
  my(d3=row(3), s3=sieve11(d3));
  chk(setsearch(Set(s3[1][2][2]),10) && setsearch(Set(s3[2][2][2]),10), "known z=-1 lost");
  print("rows 2 and 3: the extra 2-adic zero is excluded by the sieve at 11; the known points survive");
}
