\\ Referee's local arithmetic for PART4 (independent of the author's code).
\\ Elements of a completion F_v = Q_p[y]/(h) (h an unramified factor of f over Z_p) are polmods
\\ with t_PADIC coefficients; inverses are computed by factoring out p^v and a Newton iteration
\\ started from the exact inverse in the residue field, so only ring operations are used.
default(nbthreads,1);
chk(c,msg)=if(!c,error(msg));
f=y^4-y^3+y^2+3;
gg=Mod(y,f);
be=3+3/gg;
\\ row data typed from PART4's table: [d, delta]; the scale u is the author's (any unit scale works)
ROWS=[[1,3-be],[2,6-be],[2,-6-be],[4,12-be],[36,-be],[1/9,1/3]];
SCALE=[gg^3-gg^2+gg, 2*gg^3-2*gg^2+2*gg, -2*gg^3+2*gg^2-2*gg-6, 2*gg^3-2*gg^2-4*gg, 6*gg^2-6*gg+6, -(gg^2+gg)/3];
rowdata(i)={my(d=ROWS[i][1],a=3*d,b=-ROWS[i][2],c=be,u=SCALE[i]); [a,b,c,u,4*a*b*c/u^3]};

\\ ---- local fields
LOC(p,h,prec)=[p,h,prec,Mod(1,p)*apply(c->truncate(c),h)];
emb(L,x)=Mod(lift(lift(x))*(1+O(L[1]^L[3])),L[2]);
coeffs(L,x)={my(l=lift(x),h=poldegree(L[2])); if(type(l)!="t_POL", return(concat([l],vector(h-1,j,if(type(l)=="t_PADIC",O(L[1]^L[3]),0))))); vector(h,j,polcoef(l,j-1,'y))};
lv(L,x)=vecmin(apply(c->valuation(c,L[1]),coeffs(L,x)));
lprec(L,x)=vecmin(apply(c->padicprec(c,L[1]),coeffs(L,x)));
resid(L,x)=Mod(Mod(1,L[1])*Polrev(apply(c->truncate(c),coeffs(L,x)),'y), L[4]);
inv(L,x)={
  my(p=L[1],v=lv(L,x),x1=x/p^v,r0=lift(lift(1/resid(L,x1))),r=Mod(r0*(1+O(p^L[3])),L[2]));
  for(i=1,ceil(log(L[3]+2)/log(2))+3, r=r*(2-x1*r));
  chk(lv(L,x1*r-1)>=lprec(L,x1)-2, "inverse precision");
  r/p^v;
};
coords(L,x)=coeffs(L,x)~;
\\ zero to the working precision (used only to recognise T + (-T) at torsion centres)
iszero(L,x)=(lv(L,x)>=lprec(L,x));

\\ ---- group law on H^2 = X^3 + C6 (affine, zero = [0])
eadd(L,P,Q)={
  if(#P==1,return(Q)); if(#Q==1,return(P));
  my(l);
  if(P===Q || iszero(L,Q[1]-P[1]),
    if(iszero(L,Q[2]+P[2]), return([0]));      \\ opposite points (only met at torsion centres)
    l=3*P[1]^2*inv(L,2*P[2]),
    l=(Q[2]-P[2])*inv(L,Q[1]-P[1]));
  my(X=l^2-P[1]-Q[1]); [X,l*(P[1]-X)-P[2]];
};
emul(L,n,P)={my(R=P,b=binary(n)); for(i=2,#b, R=eadd(L,R,R); if(b[i],R=eadd(L,R,P))); R};
\\ formal logarithm of y^2 = x^3 + a6 at a point with v(x) < 0: t + 3/7 a6 t^7 + 15/13 a6^2 t^13 + O(t^19)
flog(L,P,C6)={
  if(#P==1, return([0,oo]));
  my(t=-P[1]*inv(L,P[2]),vt=lv(L,t));
  chk(vt>=1 && lv(L,P[1])==-2*vt && lv(L,P[2])==-3*vt, "not in the formal group");
  [t+3/7*C6*t^7+15/13*C6^2*t^13, 19*vt-valuation(19,L[1])-1];
};
