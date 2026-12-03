default(factor_proven,1);
K = nfinit(x^2+x+1);
w = Mod(x,x^2+x+1);
lam = 1-w;
wildbasis = [lam,w,-2,1+lam^3];
wildmatrix = [0,0,2,2;0,0,1,0;-2,-1,0,0;-2,0,0,0];
row(i) = (i-1)\3+1;
col(i) = (i-1)%3+1;
idx(i,j) = 3*(i-1)+j;
rook(i,j) = i!=j && (row(i)==row(j) || col(i)==col(j));
third(i,j) = if(row(i)==row(j),idx(row(i),6-col(i)-col(j)), \
  if(col(i)==col(j),idx(6-row(i)-row(j),col(i)),idx(6-row(i)-row(j),6-col(i)-col(j))));
primefactors(a) = if(abs(a)>1, Vec(factor(abs(a))[,1]), []);
normtoQ(a) = if(type(a)=="t_POLMOD",norm(a),a);
check(b,s,t) = if(!b,error(s," ",t));
depth(vd,r) = max(0,(vd-3*r)/6);
gridD(M) = my(a=M[2,3]*M[3,2],b=M[1,3]*M[3,1],c=M[1,2]*M[2,1]); a^2+b^2+c^2-2*(a*b+b*c+c*a);

val(F,a,P) = if(a==0,+oo,idealval(F,a,P));
res(F,a,pmap) = nfmodpr(F,a,pmap);
tame(F,a,b,P,zeta) = {
  my(m=val(F,a,P),n=val(F,b,P));
  if(m%3==0 && n%3==0,return(0));
  my(unif=if(P.e==1,P.p,nfbasistoalg(F,P.gen[2])),pmap=nfmodprinit(F,P));
  check(val(F,unif,P)==1,"local uniformizer",P);
  my(u=res(F,a/unif^m,pmap),v=res(F,b/unif^n,pmap), z=res(F,zeta,pmap));
  my(symbol=(v^(m%3)/u^(n%3))^((P.p^P.f-1)/3));
  if(symbol==1,0,if(symbol==z,1,if(symbol==z^2,2,error("tame symbol"))));
};

res9(a) = {
  my(f=lift(a),u=polcoef(f,0),v=polcoef(f,1));
  check(denominator(u*v)==1 && denominator(u)==1 && denominator(v)==1,"res9",a);
  [lift(Mod(u,9)),lift(Mod(v,9))];
};
wildtable = Map();
{for(a=0,2,for(b=0,2,for(c=0,2,for(d=0,1,
  mapput(wildtable,res9((-1)^d*w^a*(-2)^b*wildbasis[4]^c),[a,b,c])
))));}
check(#wildtable==54,"wild classes",#wildtable);
P3=idealprimedec(K,3)[1];

wildcoords(a) = {
  my(m=val(K,a,P3),u=a/lam^m);
  my(f=lift(u),d=lcm(denominator(polcoef(f,0)),denominator(polcoef(f,1))));
  if(d%3==0,error("wild unit denominator",u));
  my(pair=vector(2,i,lift(Mod(numerator(polcoef(lift(u),i-1)),9) \
                   /Mod(denominator(polcoef(lift(u),i-1)),9))));
  concat(m,mapget(wildtable,pair));
};
wild(a,b) = (wildcoords(a)*wildmatrix*wildcoords(b)~)%3;

count = vector(11);
audit_basis() = {
  for(i=1,4,for(j=i+1,4,
    my(a=wildbasis[i],b=wildbasis[j],t=0);
    foreach([2,7],p,foreach(idealprimedec(K,p),P,t+=tame(K,a,b,P,w)));
    check((t+wild(a,b))%3==0,"wild basis",[i,j,t]);
  ));
};

data(M,R) = {
  my(D=gridD(M),S=sum(i=1,3,M[i,i]));
  my(U=vector(9,i,prod(j=1,9,if(rook(i,j),R[row(j),col(j)],1))));
  my(L=vector(9,i,prod(j=1,3,if(j==col(i),1,M[row(i),j])) \
     +prod(j=1,3,if(j==row(i),1,M[j,col(i)]))-S*M[row(i),col(i)]));
  [D,U,L];
};

unit_chart_census(p) = {
  my(C=Set(vector(p-1,i,lift(Mod(i,p)^3))), good=0,bad=0,smooth=0,ex=[]);
  for(a=1,p-2,for(b=a+1,p-1,
    my(P=[0,a,b], Q=select(q->vecmin(vector(3,i,!!setsearch(C,(P[i]-q)%p))),[0..p-1]));
    for(i=1,#Q,for(j=i+1,#Q,for(k=j+1,#Q,
      my(T=[Q[i],Q[j],Q[k]], M=matrix(3,3,u,v,P[u]-T[v]));
      if(gridD(M)%p,
        good++;
      ,
        bad++;
        my(ok=0);
        for(l=2,6,
          my(N=matrix(3,3,u,v,Mod(M[u,v],p)+x*((u==l)-(v+3==l))));
          if(polcoef(gridD(N),1)!=0,ok=1;break);
        );
        if(ok,smooth++; if(!#ex,ex=[P,T]));
      );
    )));
  ));
  print("UNIT ",[p,12*good,12*bad,12*smooth,ex]);
};

records(F,D,U,L,mprime) = {
  my(Dpr=if(mprime,[mprime],primefactors(normtoQ(D))),res=List());
  for(i=1,9,for(j=i+1,9,
    if(!U[i] || !U[j],next);
    my(k=third(i,j),axis=rook(i,j),G=(L[i]-L[j])/2);
    if(!axis && !U[k] || axis && !G,next);
    my(ps=if(axis && !mprime,Set(concat(Dpr,primefactors(normtoQ(G)))),Dpr));
    foreach(ps,p,if(p>=5,foreach(idealprimedec(F,p),P,
      my(V=val(F,D,P),a=val(F,U[i],P),b=val(F,U[j],P),h=depth(V,a),g=depth(V,b),q);
      if(h!=g,next);
      if(axis,
        q=max(0,val(F,G,P)+V/2-3*min(a,b)-3*h);
      ,
        q=max(0,depth(V,val(F,U[k],P))-h);
      );
      if(!q,next);
      check(a==b,"unequal active U valuations",[p,i,j]);
      listput(res,[p,P,i,j,q,axis]);
    )));
  ));
  Vec(res);
};

types(F,U,zeta,recs) = apply(r->{
  my(P=r[2],i=r[3],j=r[4],a=val(F,U[i],P));
  my(ph=select(k->val(F,U[i]-zeta^k*U[j],P)>a,[0,1,2]));
  check(#ph==1,"unique preferred phase",[r[1],i,j,ph]);
  ph[1];
},recs);

audit(F,zeta,D,U,L,RN,mprime=0) = {
  my(recs=records(F,D,U,L,mprime),ph=types(F,U,zeta,recs),tested=0);
  for(i=1,9,for(j=i+1,9,
    if(!U[i] || !U[j],next);
    my(dsel=select(r->r[3]==i && r[4]==j,recs));
    if(!#dsel,next);
    my(support=Set(apply(r->r[1],dsel)));
    for(k=0,2,
      my(a=U[i]-zeta^k*U[j],b=D);
      if(!a,next);
      my(sa=Set(concat(primefactors(normtoQ(a)),primefactors(normtoQ(b)))),ta=0,to=0);
      foreach(sa,p,if(p!=3,foreach(idealprimedec(F,p),P,
        my(v=tame(F,a,b,P,zeta));
        if(setsearch(support,p) && #select(r->r[1]==p && r[2]==P,dsel),
          ta+=v; if(v,count[4]++);
        ,
          to+=v; if(v,count[5]++);
        );
      )));
      my(t3=wild(RN(a),b));
      check((ta+to+t3)%3==0,"global reciprocity",[i,j,k,ta,to,t3]);
      tested++;
      if(t3,count[6]++);
      if(ta%3,count[7]++);
    );
  ));
  count[1]++;
  count[2]+=#recs;
  count[3]+=tested;
  [recs,ph];
};

eight(M) = {
  my(R=matrix(3,3,i,j,my(r=sqrtnint(M[i,j],3)); if(r^3==M[i,j],r,0)));
  check(sum(i=1,3,sum(j=1,3,R[i,j]==0))==1,"eight-grid",M);
  my(g=data(M,R));
  audit(K,w,g[1],g[2],g[3],a->a);
};

relative_norm(C,a) = {
  if(type(a)!="t_POLMOD",return(a^3));
  my(e=lift(C[3]), k=poldegree(e), f=lift(a));
  my(n=prod(j=0,2,subst(f,x,C[3]+C[4]*C[3]^j*C[2])));
  my(u=lift(n), v=polcoef(u,k)/polcoef(e,k), c=u-v*e);
  check(poldegree(c)<=0,"relative norm in Eisenstein field",c);
  c+v*w;
};

fullcubic(M) = {
  my(R=matrix(3,3,i,j,sqrtnint(M[i,j],3)), rad);
  for(i=1,3,for(j=1,3,if(R[i,j]^3!=M[i,j],rad=M[i,j])));
  my(C=polcompositum(x^3-rad,x^2+x+1,1)[1],F=nfinit(C[1]),theta=C[2],zeta=C[3]);
  for(i=1,3,for(j=1,3,if(R[i,j]^3!=M[i,j],R[i,j]=theta)));
  my(g=data(M,R));
  audit(F,zeta,g[1],g[2],g[3],a->relative_norm(C,a));
};

fan_records(M)={
  my(Z=concat(vector(3,i,M[i,1]),vector(3,j,M[1,1]-M[1,j])),D=gridD(M));
  my(G=Vec(concat(vector(5,i,vector(6-i,j,Z[i]-Z[i+j])))));
  if(!vecmin(abs(G)),return());
  foreach(Set(concat([5,7,13,19,31],primefactors(D))),p,if(p>=5,
    print("FAN ",[p,valuation(D,p),apply(a->valuation(a,p),G)]);
  ));
};

quartic(t) = {
  my(Y=vector(3,k,w^(k-1)*t^2-w^(1-k)));
  matrix(3,3,i,j,if(i==1,Y[j]^2+2*t^2,if(i==2,t*(t+Y[j]),t*(t-Y[j]))));
};

screen(R) = {
  my(M=matrix(3,3,i,j,R[i,j]^3));
  for(i=1,3,for(j=1,3,check(M[i,j]==M[i,1]+M[1,j]-M[1,1],"additivity",M)));
  check(#Set(vector(9,i,M[row(i),col(i)]))==9,"distinct cube values",M);
  my(g=data(M,R));
  check(g[1]!=0,"nonzero discriminant",M);
  g;
};

phasechange(U,n) = vector(9,k,if(rook(k,n),w*U[k],U[k]));

quartic_obstructions()={
  foreach([7,13,19,31,37,43],p,
    my(g=screen(quartic(1+p^3)),D=g[1],U=g[2],L=g[3]);
    my(rr=records(K,D,U,L,p),pr=select(z->z[3]==2 && z[4]==3,rr));
    check(#pr==2,"quartic axis",[p,pr]);
    my(b=types(K,U,w,pr),q=types(K,phasechange(U,2),w,pr));
    check(b!=q && (b[1]==0)!=(q[1]==0),"quartic phase variants",[p,b,q]);
    foreach(pr,r,
      my(P=r[2],G=(L[2]-L[3])/2);
      for(j=0,2,
        my(x=U[2]-w^j*U[3]);
        check(val(K,x,P)%3==0 && val(K,G,P)%3==0,"arc evaluations",[p,x,G]);
        check(tame(K,x,G,P,w)==0 && tame(K,x,D,P,w)==0,"arc tame triviality",[p,j]);
      );
    );
    count[8]++;
  );
};

transversal_obstructions()={
  foreach([307,919],p,
    my(t=p^3, Eps=O(p^80), z, one=sqrtn(1+Eps,3,&z));
    check(one^3==1+Eps && z!=1+Eps,"primitive local phase",p);
    my(M=matrix(3,3,i,j,i+j-2+t^3*(i+2*j-2)));
    my(R=matrix(3,3,i,j,if(i==1 && j==1,t,sqrtn(M[i,j]+Eps,3))));
    my(g=data(M,R),V=valuation(g[1],p),U=g[2]);
    my(i=2,j=4,k=9,vi=valuation(U[i],p),vj=valuation(U[j],p),vk=valuation(U[k],p));
    check(depth(V,vi)==depth(V,vj) && depth(V,vk)>depth(V,vi),"transversal active",p);
    my(phase=select(k->valuation(U[i]-z^k*U[j],p)>vi,[0,1,2]));
    check(#phase==1,"transversal phase",p);
    my(h=U[i]*z^(-phase[1]));
    for(sign=0,1,
      my(cand=h*z^sign);
      check((valuation(cand-U[j],p)>vi)==!sign,"transversal type",p);
      for(k=0,2,
        check(valuation(cand-z^k*U[j],p)%3==0 && V%3==0,
          "transversal tame triviality",[p,k]);
      );
    );
    count[11]++;
  );
};

find_parity()={
  my(Q=[-10,-2+2*w,2-2*w;4-4*w,-7+w,-8+w;-4+4*w,1-8*w,1-7*w]);
  my(R=matrix(3,3,i,j,Q[1+((2*j-i)%3), 1+((i-j-1)%3)]));
  foreach(concat([0],[2..9]),t,
    my(g=screen(if(t,quartic(t),R)),D=g[1],U=g[2],L=g[3]);
    my(recs=records(K,D,U,L,0),ph=types(K,U,w,recs),vals=vector(10));
    vals[1]=sum(i=1,#ph,ph[i]!=0);
    for(n=1,9,
      my(ref=types(K,phasechange(U,n),w,recs));
      vals[n+1]=sum(i=1,#ref,ref[i]!=0);
    );
    print("PARITY t=",t," nontrivial counts ",vals);
    if(!t,
      my(ref=types(K,phasechange(U,1),w,recs));
      check(vals[1..2]==[40,43],"Eisenstein parity counterexample",vals);
      for(i=1,#ph,
        my(r=recs[i], q=r[5], scale=if(r[6],2*q,6*q));
        my(B=scale*if(r[6],if(ph[i],1,-2),if(ph[i],-1,2)));
        my(C=scale*if(r[6],if(ref[i],1,-2),if(ref[i],-1,2)));
        check(denominator(B)==1 && denominator(C)==1 && (B-C)%3==0,
          "phase-blind Gram congruence",[r,B,C]);
      );
    );
    if(#Set(apply(a->a%2,vals))>1,
      count[9]++;
      if(!count[10],
        count[10]=1;
        audit(K,w,D,U,L,a->a);
        audit(K,w,D,phasechange(U,1),L,a->a);
      );
    );
  );
};

summary()={
  print("grid audits, active incidences, symbols: ",[count[1],count[2],count[3]]);
  print("nontrivial active symbols, off-support symbols, wild symbols, nonzero active sum: ", count[4..7]);
  print("axis arc primes, transversal arc primes, parity-changing control grids: ",[count[8],count[11],count[9]]);
};
