\\ Exact valuations in units of log(p). Run with gp -fq check.gp.
psmall = [5,7,13,19,31];
orders = [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]];
counts = vector(9);
vp(x,p) = if(x==0, +oo, valuation(x,p));
require(ok, label, data) = if(!ok,error(label," ",data));
depth(w) = max(0,-w)/6;
heron(a,b,c) = a^2+b^2+c^2-2*(a*b+b*c+c*a);
dline(a,b,c) = heron(a^3,b^3,c^3);
primedivs(n) = if(abs(n)>1, Vec(factor(abs(n))[,1]), []);
idx(i,j) = 3*(i-1)+j;
row(n) = (n-1)\3+1;
col(n) = (n-1)%3+1;
rook(a,b) = a!=b && (row(a)==row(b) || col(a)==col(b));
arm = matrix(9,9,i,j,rook(i,j));
third(a,b) = if(row(a)==row(b),idx(row(a),6-col(a)-col(b)), \
  if(col(a)==col(b),idx(6-row(a)-row(b),col(a)), \
  idx(6-row(a)-row(b),6-col(a)-col(b))));
flat(M) = vector(9,n,M[row(n),col(n)]);
armprod(A) = vector(9,n,prod(m=1,9,if(arm[n,m],A[m],1)));

minimum_twice(v) = sum(i=1,#v,v[i]==vecmin(v))>=2;
packet_trop(w,p) = minimum_twice(concat(vector(3,i,vecsum(w)-2*w[i]),vp(4,p)));
packet_points(a,b,c) = [[4*b*c,4*(a^3-b^3-c^3)], \
  [4*a*c,4*(b^3-a^3-c^3)],[4*a*b,4*(c^3-a^3-b^3)]];

grid_trop(M,p)={
  my(w=apply(z->vp(z,p),flat(M)), d=gridD(M));
  my(t=vp(4/d,p)*vector(9,i,1)+Vec(arm*w~));
  my(back=Vec((arm+matid(9))*t~)/2);
  require(back-w==(back[1]-w[1])*vector(9,i,1),"projective inverse",[M,p]);
  for(i=1,3,for(k=i+1,3,for(j=1,3,for(l=j+1,3,
    require(minimum_twice([w[idx(i,j)],w[idx(k,j)],w[idx(k,l)],w[idx(i,l)]]),"4-cycle",p)
  ))));
  foreach(orders,o,
    require(minimum_twice(vector(6,m,w[idx(1+(m-1)\2,o[1+((m\2)%3)])])),"6-cycle",p);
    require(packet_trop(vector(3,m,t[idx(m,o[m])]),p),"packet subspace",p)
  );
  counts[1]++;
};

gridD(M)={
  my(a=M[2,3]*M[3,2],b=M[1,3]*M[3,1],c=M[1,2]*M[2,1]);
  heron(a,b,c);
};

packet_type(a,b,c,p)={
  my(aa=vp(a,p),bb=vp(b,p),cc=vp(c,p));
  if(aa!=bb || cc<=aa,return(0));
  my(r=Mod(a/p^aa,p)/Mod(b/p^bb,p));
  if(r^3!=1,return(0));
  if(r==1,1,2);
};

check_eight(M)={
  my(a=flat(M), roots=vector(9,n,sqrtnint(a[n],3)), holes=select(n->roots[n]^3!=a[n],[1..9]));
  require(#holes==1 && gridD(M)!=0,"eight-cube grid",M);
  for(i=1,3,for(j=1,3,require(M[i,j]==M[i,1]+M[1,j]-M[1,1],"nonadditive",M)));
  my(h=holes[1], i=row(h),j=col(h), rs=setminus([1,2,3],[i]),cs=setminus([1,2,3],[j]));
  my(A=roots[idx(rs[1],cs[1])],B=roots[idx(rs[1],cs[2])]);
  my(C=roots[idx(rs[2],cs[1])],D=roots[idx(rs[2],cs[2])]);
  my(X=roots[idx(rs[1],j)],Y=roots[idx(rs[2],j)],Z=roots[idx(i,cs[1])],W=roots[idx(i,cs[2])]);
  my(ps=Set(concat(psmall,primedivs(A*B*C*D))), odd=0);
  foreach(ps,p,if(p>=5,
    grid_trop(M,p);
    my(t1=packet_type(X*Z,Y*W,B*C,p),t2=packet_type(X*W,Y*Z,A*D,p));
    my(unit=vp(X*Y*Z*W,p)==0,block=vp(gcd([A,B,C,D]),p)>0);
    if(unit,require((t1>0 && t2>0)==block,"paired diagonals",[M,p,t1,t2]));
    if(unit && block,
      my(eta=Mod(X,p)/Mod(Y,p),theta=Mod(Z,p)/Mod(W,p));
      require(eta^3==1 && theta^3==1,"exterior phases",[M,p]);
      require([t1,t2]==[if(eta*theta==1,1,2),if(eta/theta==1,1,2)],"diag phases",[M,p]);
      counts[2]++;
    );
    if(t1==2,counts[3]++; odd++);
    if(t2==2,counts[3]++; odd++);
  ));
  if(odd%2,counts[4]++);
  counts[5]++;
};

rational_packets(n)={
  setrand(20261203);
  for(k=1,n,
    my(a=1+random(15000),b=1+random(15000),c=1+random(15000),D=dline(a,b,c));
    if(D==0,next);
    my(E=ellinit([0,0,0,0,16*D]),P=packet_points(a,b,c));
    my(t=apply(z->z[1]^3/(16*D),P));
    require(t[1]*t[2]/t[3]+t[1]*t[3]/t[2]+t[2]*t[3]/t[1]==2*vecsum(t)+4,"packet equation",[a,b,c]);
    foreach(Set(concat([2,3],concat(psmall,primedivs(a*b*c)))),p,
      my(w=apply(z->vp(z,p),t),h=apply(depth,w));
      require(packet_trop(w,p) && minimum_twice(h),"tropical packet",[a,b,c,p]);
      if(p>=5,
        my(R=elladd(E,P[1],P[2]));
        if(#R>1,
          my(mu=depth(vp(R[1]^3/(16*D),p))-h[1]-h[2]+vp(D,p)/6-vp(c,p));
          my(xc=h[3]-vecmin(h),typ=packet_type(a,b,c,p));
          require(mu==xc*if(typ==1,2,if(typ==2,-1,0)),"transversal formula",[a,b,c,p]);
          my(f=gcd([a,b,c]),aa=a/f,bb=b/f,cc=c/f);
          my(g1=gcd(cc^3,(aa-bb)^2),g2=gcd(cc^3,(aa^2+aa*bb+bb^2)^2));
          require(6*mu==2*vp(g1,p)-vp(g2,p),"split gcd",[a,b,c,p]);
        );
      );
      counts[6]++;
    );
  );
};

check_prescribed(ps,labels)={
  my(ares=Mod(1,6),c=prod(i=1,#ps,ps[i]));
  for(i=1,#ps,
    my(p=ps[i],r=if(labels[i]==1,1,lift(Mod(znprimroot(p),p)^((p-1)/3))));
    if((r^3-1)%p^2==0,r+=p);
    ares=chinese(ares,Mod(r,p^2));
  );
  my(step=6*c^2,a=lift(ares)+step*(1+(c^3\step)));
  while(!isprime(a),a+=step);
  my(D=dline(a,1,c));
  foreach(Set(concat([2,3,a],ps)),p,
    my(h=apply(depth,apply(z->vp(z,p),[4*c^3/D,4*(a*c)^3/D,4*a^3/D])));
    my(i=setsearch(ps,p));
    require(h[3]-vecmin(h)==if(i,1/3,0),"prescribed excess",[a,c,p]);
    if(i,require(packet_type(a,1,c,p)==labels[i],"prescribed type",[a,c,p]));
  );
  require(vp(D,a)==0,"unintended excess",[a,c]);
  my(roots=[c,a*c,a], M=matrix(3,3,i,j,roots[j]^3));
  require(gridD(M)==(a*c)^6*D,"repeated-row packet lift",[a,c]);
  counts[7]++;
};

\\ Full matrix at every good-characteristic prime in the support of D and the
\\ ordinate differences, using exact number-field operations on the group law.
fullcheck(M)={
  my(A=flat(M),U=vector(9,i,sqrtnint(A[i],3)),h=select(i->U[i]^3!=A[i],[1..9]));
  require(#h<=1,"fullcheck requires at most one noncube",M);
  my(D=gridD(M),S=sum(i=1,3,M[i,i]),W,theta,omega);
  if(#h,
    my(out=polcompositum(x^3-A[h[1]],x^2+x+1,1)[1]);
    W=nfinit(out[1]); theta=out[2]; omega=out[3]; U[h[1]]=theta;
  ,
    W=nfinit(x^2+x+1); omega=Mod(x,x^2+x+1);
  );
  my(up=armprod(U), L=vector(9,i,prod(j=1,3,if(j==col(i),1,A[idx(row(i),j)])) \
    + prod(j=1,3,if(j==row(i),1,A[idx(j,col(i))]))-S*A[i]));
  my(E=ellinit([0,0,0,0,16*D],W),P=vector(9,i,[4*up[i],4*L[i]]));
  foreach(P,Q,require(ellisoncurve(E,Q),"grid group point",Q));
  my(t=apply(z->z[1]^3/(16*D),P));
  my(ps=Set(concat(psmall,primedivs(D))));
  for(i=1,9,for(j=i+1,9,ps=Set(concat(ps,primedivs(L[i]-L[j])))));
  foreach(ps,p,if(p>=5,
    grid_trop(M,p);
    foreach(idealprimedec(W,p),pr,
      my(val=z->if(z==0,+oo,idealval(W,z,pr)/pr.e));
      my(dep=apply(z->depth(val(z)),t));
      for(i=1,9,
        require(dep[i]==max(0,(vp(D,p)-val(up[i]^3))/6),"full diagonal",[p,i]);
        counts[8]++;
        for(j=i+1,9,
          my(sign=if(rook(i,j),-1,1));
          my(q=vector(3,k,elladd(E,P[i],[omega^(k-1)*P[j][1],sign*P[j][2]])));
          require(vecmin(apply(length,q))==2,"orbit collision",[p,i,j]);
          my(e=apply(z->depth(val(z[1]^3/(16*D))),q));
          my(difference=e[1]-(e[2]+e[3])/2, r=val(up[i]),s=val(up[j]), emax=vecmax(e));
          my(exact=sign*2*difference/3, expected=0, b=0);
          if(sign==-1,
            if(dep[i]==dep[j],b=max(0,vp((L[i]-L[j])/2,p)+vp(D,p)/2-3*min(r,s)-3*dep[i]));
            if(b,expected=b*if(val(up[i]-up[j])>r,-2,1)/3);
          ,
            my(k=third(i,j),ex=max(0,dep[k]-min(dep[i],dep[j])));
            if(dep[i]==dep[j] && ex,
              expected=ex*if(val(up[i]-up[j])>r,2,-1);
              require(emax-vecmin(e)==3*ex && sum(k=1,3,e[k]==emax)==1,"phase gap",[p,i,j,e]);
            );
          );
          require(exact==expected,"full offdiagonal",[p,i,j,exact,expected]);
          if(i==1,
            my(dij=ellsub(E,P[i],P[j]));
            if(#dij>1,require(depth(val(dij[1]^3/(16*D)))>=min(dep[i],dep[j]),"reduction tree",[p,i,j]));
          );
          counts[9]++;
        );
      );
    );
  ));
};

run()={
  rational_packets(1000);
  for(mask=0,15,check_prescribed([7,13,19,31],vector(4,j,1+bittest(mask,j-1))));
  my(p=19,c=19);
  require(Mod(7,p)^((p-1)/3)==1,"cube character",7);
  foreach([20,7],a,
    my(D=dline(a,1,c),P=packet_points(a,1,c),E=ellinit([0,0,0,0,16*D]));
    my(h=apply(z->depth(vp(z[1]^3/(16*D),p)),P));
    my(q=elladd(E,P[1],P[2]),b=depth(vp(q[1]^3/(16*D),p))-h[1]-h[2]+vp(D,p)/6-vp(c,p));
    require(h==[0,0,1/3] && b==if(a==20,2/3,-1/3),"phase witness",[a,h,b]);
  );
  require(19^3+24^3==10^3+27^3,"repeated-grid control",20683);
  my(z=Mod(7,19),profiles=List());
  for(i=0,2,for(j=0,2,
    my(X=10*z^i,Y=Mod(10,19),Z=27*z^j,W=Mod(27,19));
    my(r=X*Z/(Y*W),s=X*W/(Y*Z));
    require(r^6==1 && s^6==1,"invisible cube character",[i,j]);
    listput(profiles,[r==1,s==1]);
  ));
  require(#Set(Vec(profiles))==4,"all local paired profiles",profiles);
};

summary()={
  print("grid/prime tropical checks: ",counts[1]);
  print("unit-exterior double-active positions: ",counts[2]);
  print("omega incidences over two rational packets: ",counts[3]);
  print("eight-cube controls with odd observed omega count: ",counts[4]," / ",counts[5]);
  print("rational packet/prime checks: ",counts[6]);
  print("exact prescribed phase profiles: ",counts[7]);
  print("full-grid diagonal and offdiagonal prime-place checks: ",counts[8]," and ",counts[9]);
};
