\\ Run after generating cases.gp. Uses PARI's group law and height as references.
default(realprecision, 65);
default(parisizemax, 256000000);
w = Mod(x, x^2+x+1);
K = nfinit(x^2+x+1);
wc = (-1 + I*sqrt(3.))/2;
coeff = [-2,1,1]/3;
counts = Map();
worst = 0.; fullworst = 0.; archworst = 0.; closest = 1.;
residual = [0.,0.]; unequal = 0; unequal_poles = 0; firstunequal = [];

bump(key) = {
  my(n=0);
  mapisdefined(counts,key,&n);
  mapput(counts,key,n+1);
};

ord(z,p) = if(z,valuation(z,p),10^12);
depth(v) = max(-v,0)/6;
ed(t) = log(max(1,abs(t)))/6;
tcoord(P,D) = if(#P==2,P[1]^3/(16*D),error("unexpected O"));

forward(t) = [t*(t-8)^3,64*(t+1)^3];
finite_xi(t,p,v) = {
  my(r=v(t));
  if(p==2,return(max(0,2-max(0,r))/6));
  if(r,return(0));
  -min(v(t+1),3/2)/6;
};

\\ Verify the exact recurrence in units of log(p). Test t=-1 projectively.
step(t,p,v) = {
  my(f=forward(t), cor=(v(64)+4*min(v(t),0)-min(v(f[1]),v(f[2])))/6);
  my(nextxi=if(f[2],finite_xi(f[1]/f[2],p,v),if(p==2,1/3,0)));
  if(4*finite_xi(t,p,v)!=cor+nextxi,error("finite recurrence ",[p,t]));
};

\\ Use an unnormalized affine orbit away from t=-1, and its homogeneous
\\ continuation at the pole. Bound the omitted tail in the referee report.
arch_xi(t) = {
  my(T=t+0., S=0., z, a=1/4.);
  for(k=1,104,
    if(T=="inf",
      S-=a*log(2),
      z=forward(T);
      S+=a*(log(max(abs(z[1]),abs(z[2]))/64)-4*log(max(1,abs(T))))/6;
      T=if(z[2]==0,"inf",z[1]/z[2]);
    );
    a/=4;
  );
  S;
};

rath(t) = {
  my(res=log(max(abs(numerator(t)),denominator(t)))/6+arch_xi(t));
  forprime(p=2,3,res+=finite_xi(t,p,z->ord(z,p))*log(p));
  res;
};

check_arch(P,Q,D,dt) = {
  my(a=max(P[1],Q[1])/abs(16*D)^(1/3), b=min(P[1],Q[1])/abs(16*D)^(1/3));
  if(b<=0,return());
  my(yl=P[2]/sqrt(abs(16*D)),yr=Q[2]/sqrt(abs(16*D)),b0=0.);
  if(b>=4,
    if(yl*yr>0,
      my(s=sqrt(a),t=sqrt(b));
      b0=log(abs(s-wc^2*t)/abs(s-t));
      bump("real both deep, same sign"),
      bump("real both deep, opposite sign")
    ),
    if(a<=16,
      my(H=a^2+a*b+b^2);
      b0=log(max(1,H^2/(yl-yr)^2)/max(1,(yl+yr)^2/H))/2;
      bump("real central"),
      bump("real mixed")
    )
  );
  my(contrast=ed(dt[1])-ed(subst(lift(dt[2]),x,wc)));
  if(b0< -1e-50 || abs(contrast-b0)>log(33),error("real approximation ",[P,Q,D,contrast,b0]));
  archworst=max(archworst,abs(contrast-b0)*2/3);
};

check_pair(u,v,L,M,D,mode) = {
  my(E=ellinit([0,16*D]),P=[4*u,4*L],Q=[4*v,4*M], g=(L-M)/2);
  if(!D || !g || !u || !v || !ellisoncurve(E,P) || !ellisoncurve(E,Q),error("invalid pair"));
  my(dt=vector(3,i,tcoord(ellsub(E,P,[if(i==1,Q[1],w^(i-1)*Q[1]),Q[2]]),D)));
  if(conj(dt[2])!=dt[3],error("phase conjugation"));
  check_arch(P,Q,D,dt);
  if(mode==2,return());
  my(N(z)=(u^2+z*u*v+z^2*v^2)^2-(u+z*v)*g^2);
  if(vector(3,i,4*N(w^(i-1))^3/(D*g^6))!=dt,error("chord"));
  my(f=factor(abs(6*D*g)), points=[tcoord(P,D),tcoord(Q,D)], lead=0., corr=0.);
  if(prod(i=1,matsize(f)[1],f[i,1]^f[i,2])!=abs(6*D*g),error("factor product"));
  for(i=1,matsize(f)[1],
    my(p=f[i,1],places=idealprimedec(K,p));
    if(!isprime(p),error("composite factor"));
    my(r=ord(u,p),s=ord(v,p),V=ord(D,p),h=depth(3*r-V),j=depth(3*s-V),b=0);
    if(p>=5 && h==j,b=max(0,ord(g,p)+V/2-3*min(r,s)-3*h));
    for(k=1,#places,
      my(pr=places[k], vv=z->if(z,idealval(K,z,pr)/pr.e,10^12));
      my(e=apply(z->depth(vv(z)),dt), contrast=coeff*e~);
      if(p>=5,
        my(ip=0);
        if(h!=j,
          if(e!=[min(h,j),min(h,j),min(h,j)],error("unequal depth ",[p,h,j,e]));
          if(!unequal,firstunequal=[u,v,L,M,D,p,h,j,e]);
          unequal++;
          if(min(h,j)>0, unequal_poles++);
        ,
          if(b,
            if(r!=s || ord(u^3-v^3,p)<=3*r,error("preferred phase impossible"));
            for(l=1,3,
              if(vv(u-w^(l-1)*v)>r,if(ip,error("two phases"));ip=l)
            );
            if(!ip,error("missing phase"));
            bump(Str(if(ip==1,"1","omega"),"; bad=",V%6!=0,"; h>0=",h>0,"; X small=",3*r>V));
          );
          my(base=if(h>0,h,if(ord(g,p)>V/2,max(0,min(r,s)-V/3),0)));
          if(e!=vector(3,z,base+if(z==ip,b,0)),error("preferred depths ",[u,v,p,b,e,base,ip]));
        );
        if(contrast!=if(ip,coeff[ip]*b,0),error("good prime contrast"));
      ,
        foreach(dt,t,step(t,p,vv));
        corr+= (coeff*apply(t->finite_xi(t,p,vv),dt)~)*log(p);
        bump(Str(p,": depths ",[e[1]>0,e[2]>0],"; xi differs=",
          finite_xi(dt[1],p,vv)!=finite_xi(dt[2],p,vv)));
      );
      lead+=pr.e*pr.f/2*contrast*log(p);
    );
  );
  my(real_dt=[dt[1],subst(lift(dt[2]),x,wc),subst(lift(dt[3]),x,wc^2)]);
  lead+=coeff*apply(ed,real_dt)~;
  corr+=coeff*apply(arch_xi,real_dt)~;
  if(corr<=-.695 || corr>=.592,error("uniform remainder",corr));
  residual=[min(residual[1],corr),max(residual[2],corr)];
  my(pari=ellheight(E,P,Q), direct=rath(points[1])+rath(points[2])-rath(dt[1]));
  worst=max(worst,max(abs(pari-lead-corr),abs(pari-direct)));
  if(worst>1e-53,error("PARI mismatch ",[P,Q,D,lead+corr,pari,direct,worst]));
  bump(if(mode==3,"intrinsic pair","grid cross pair"));
};

intrinsic(u,v,g,mode=3) = {
  my(f=(u^3-v^3)/g,L=f+g,M=f-g,D=L^2-4*u^3);
  if(D,check_pair(u,v,L,M,D,mode));
};

cross(roots, third, mode) = {
  my(A=roots[1][1]^3,B=roots[1][2]^3,T=third^3,r=roots[2][1]^3-A,s=roots[3][1]^3-A);
  my(D=(r*s-A*B+T*(B-A))^2-4*B*T*(A+r)*(A+s));
  my(M=matrix(3,3,i,j,[A,B,T][j]+[0,r,s][i]));
  my(U=vector(2,j,third*roots[1][3-j]*prod(i=2,3,roots[i][j])));
  my(L=r*s-A*B+T*(B-A), Lp=r*s-A*B-T*(B-A));
  if(mode==1,
    M=M~;
    my(S=vecsum(concat(Vec(M)))/3);
    my(cord(i)=prod(k=1,3,if(k==1,1,M[i,k]))+prod(k=1,3,if(k==i,1,M[k,1]))-S*M[i,1]);
    if([cord(1),cord(2)]!=[L,Lp],error("transposed ordinates"));
    if(cord(1)-cord(2)!=2*M[3,1]*(M[2,1]-M[1,1]),error("transposed gap"));
    bump("transposed cross");
  );
  if(mode==2,
    my(H=vecmax(apply(abs,concat(Vec(M)))));
    closest=min(closest,abs(D)/H^4);
    bump(Str("near D=0 sign ",sign(D)));
  );
  if(vecmin(concat(Vec(M)))<0,bump("grid cross with negative entry"));
  if(vecmin(concat(Vec(M)))>0,bump("positive grid cross"));
  check_pair(U[1],U[2],L,Lp,D,mode);
};

cubic_height(K3,t) = {
  my(n=denominator(nfalgtobasis(K3,t)), res=0.);
  my(emb=nfeltembed(K3,t));
  for(i=1,#emb,
    res+=(if(i==1,1,2)/3)*(ed(emb[i])+arch_xi(emb[i]));
  );
  forprime(p=2,3,n*=p);
  foreach(Vec(factor(n)[,1]),p,
    foreach(idealprimedec(K3,p),pr,
      my(v=z->if(z,idealval(K3,z,pr)/pr.e,10^12));
      my(xi=if(p<=3,finite_xi(t,p,v),0));
      res+=pr.e*pr.f/3*(depth(v(t))+xi)*log(p);
    );
  );
  res;
};

fullgrid(roots,rad) = {
  my(Ka=nfinit(x^3-rad), Z=Mod(x,x^3-rad), M=matrix(3,3,i,j,if(i*j==9,rad,roots[i][j]^3)));
  my(R=matrix(3,3,i,j,if(i*j==9,Z,roots[i][j])), S=vecsum(concat(Vec(M)))/3);
  my(L=vector(9,n,
    my(i=(n-1)\3+1,j=(n-1)%3+1);
    prod(k=1,3,if(k==j,1,M[i,k]))+prod(k=1,3,if(k==i,1,M[k,j]))-S*M[i,j]
  ));
  my(U=vector(9,n,
    my(i=(n-1)\3+1,j=(n-1)%3+1);
    prod(k=1,3,if(k==j,1,R[i,k]))*prod(k=1,3,if(k==i,1,R[k,j]))
  ));
  my(D=lift(L[1]^2-4*U[1]^3), E=ellinit([0,16*D],Ka));
  my(P=vector(9,n,[4*U[n],4*L[n]]), heights=vector(9,n,cubic_height(Ka,tcoord(P[n],D))));
  print("fresh cubic grid radicand=",rad,", D=",D);
  for(a=1,9,
    if(!ellisoncurve(E,P[a]),error("cubic point"));
    fullworst=max(fullworst,abs(heights[a]-ellheight(E,P[a])/6));
    for(b=a+1,9,
      my(i=(a-1)\3+1,j=(a-1)%3+1,k=(b-1)\3+1,l=(b-1)%3+1, pair=ellheight(E,P[a],P[b])/3);
      if(i!=k && j!=l,
        my(m=6-i-k,n=6-j-l,A=R[k,n]*R[m,l],B=R[i,n]*R[m,j],C=R[i,l]*R[k,j]);
        my(N=(A^2+A*B+B^2)^2-C^3*(A+B), sumP=elladd(E,P[a],P[b]));
        if(sumP[1]!=4*N/C^2,error("cubic transversal chord ",[a,b]));
        my(expected=cubic_height(Ka,tcoord(sumP,D))-heights[a]-heights[b]);
        fullworst=max(fullworst,abs(pair-expected));
        bump("cubic transversal"),
        my(g=(L[a]-L[b])/2, dif=ellsub(E,P[a],P[b]));
        if(g && dif[1]!=4*((U[a]^2+U[a]*U[b]+U[b]^2)^2-(U[a]+U[b])*g^2)/g^2,error("cubic axis chord ",[a,b]));
        fullworst=max(fullworst,abs(pair-heights[a]-heights[b]+cubic_height(Ka,tcoord(dif,D))));
        bump("cubic axis")
      );
    );
  );
  if(fullworst>1e-53,error("cubic Gram mismatch ",fullworst));
};

\\ Exercise arbitrary ramification in the closed 2- and 3-adic formulas.
check_ramification() = {
forprime(p=2,3,
  my(n=12,F=nfinit(x^n-p),u=Mod(x,x^n-p),P=idealprimedec(F,p)[1]);
  my(v=z->if(z,idealval(F,z,P)/P.e,10^12));
  for(k=-2*n,4*n,
    foreach([u^k,-1+u^k,-1+2*u^k],t,step(t,p,v))
  );
  step(-1,p,v);
);
};
main() = {
check_ramification();
read("cases.gp");
if(!unequal_poles || !mapisdefined(counts,"real mixed") || worst==0 || fullworst==0,
    error("missing cases"));
print("counts: ",Mat(counts));
print("unequal-depth place incidences: ",unequal," (both poles: ",unequal_poles,"); first ",firstunequal);
print("nearest |D|/H^4: ",closest+0.);
print("largest rational / cubic discrepancy: ",[worst,fullworst]);
print("sample R interval: ",residual,"; largest real approximation error: ",archworst);
print("PASS");
};
main();
quit
