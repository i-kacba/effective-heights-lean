\\ Run: gp -fq scan.gp. Set PACKET_HEIGHT to change the box.
default(realprecision, 65);
H = if(getenv("PACKET_HEIGHT"), eval(getenv("PACKET_HEIGHT")), 30);
PRIMES = select(p->p%3==2,primes([5,4000]));

packet(a,b,c) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3);
  [D,[[4*b*c,4*(a^3-b^3-c^3)],[4*c*a,4*(b^3-c^3-a^3)],[4*a*b,4*(c^3-a^3-b^3)]]];
};

primitive(v) = {
  my(w=v/content(v));
  for(i=1,#w,if(w[i],return(if(w[i]>0,w,-w))));
};

arith(E,P,v) = {
  my(Q=[0]);
  for(i=1,3, Q=elladd(E,Q,ellmul(E,P[i],v[i])));
  Q;
};

reduction_certificate(D,P,r) = {
  for(j=1,5,
    my(l=[5,7,11,13,17][j], M=matrix(0,3), used=[]);
    for(i=1,#PRIMES,
      my(p=PRIMES[i],n=p+1);
      if(n%l || n%(l*l)==0 || D%p==0,next);
      my(F=ellinit([0,Mod(16*D,p)]), points, g=[0], multiples, row, N);
      points=vector(3,k,ellmul(F,P[k],n/l));
      for(k=1,3,if(points[k]!=[0],g=points[k];break));
      if(g==[0],next);
      multiples=vector(l,k,ellmul(F,g,k-1));
      row=vector(3,k,Mod(select(t->multiples[t]==points[k],[1..l])[1]-1,l));
      N=matconcat([M;Mat(row~)~]);
      if(matrank(N)>#used,
        M=N;used=concat(used,p);
        if(#used==r,return([l,used,lift(M)]))
      )
    )
  );
  0;
};

scan(H) = {
  my(total=0,n2=0,n1=0,unresolved=0,words=Map(),miss3=0,miss2=0);
  for(c=1,H, for(b=-c,c, for(a=-c,b-1,
    if(!a || !b || b==c || gcd([a,b,c])!=1, next);
    \\ Fixed orientation a<b<c with c=H_line after global sign if needed.
    \\ If a=-c, both orientations satisfy c=H_line; keep one.
    if(a==-c && b<0, next);
    my(T=packet(a,b,c),D=T[1],P=T[2],E,G,delta,L,v,Q,key);
    if(!D,next);
    total++;
    E=ellinit([0,D*16]);
    G=ellheightmatrix(E,P);
    delta=matdet(G);
    if(abs(delta)>1e-35, if(!reduction_certificate(D,P,3),miss3++); next);
    L=qflllgram(G+1e-25*matid(3));
    v=primitive(Vec(L[,1]));
    Q=arith(E,P,v);
    if(ellmul(E,Q,6)!=[0],
       unresolved++; print("unresolved ",[a,b,c]," ",v," ",delta); next);
    if(abs(matdet(G[1..2,1..2]))<1e-35 &&
       abs(G[1,1]*G[3,3]-G[1,3]^2)<1e-35 &&
       abs(matdet(G[2..3,2..3]))<1e-35,
       my(w=primitive(Vec(L[,2])));
       if(ellmul(E,arith(E,P,w),6)==[0] && reduction_certificate(D,P,1),
          n1++; print("rank<=1 ",[a,b,c]," ",v," ",w),
          unresolved++; print("unresolved rank1 ",[a,b,c]));next);
    n2++;
    my(cert=reduction_certificate(D,P,2));
    if(!cert,miss2++);
    key=[a>0, vecsort([vecsort(v),vecsort(-v)])[1], ellorder(E,Q)];
    mapput(words,key,if(mapisdefined(words,key),mapget(words,key)+1,1));
    print("rank2 ",[a,b,c]," ",v," ",ellorder(E,Q)," ",
          vector(3,i,precision(G[i,i],10))," ",
          vector(3,i,precision(G[1+(i==1),3-(i==3)],10)), " ",cert);
  )));
  print("summary ",[H,total,n2,n1,unresolved,miss3,miss2]," ",Mat(words));
};
depth_summary(a,b,c,D) = {
  my(t=[4*b^3*c^3,4*c^3*a^3,4*a^3*b^3]/D, M=factor(6*abs(D*a*b*c)));
  my(K=0,X1=[0,0,0],Xw=[0,0,0],co=[a,b,c]);
  for(i=1,matsize(M)[1],
    my(p=M[i,1],w=vector(3,j,max(0,-valuation(t[j],p))),m=vecmin(w),l=log(p)/6);
    K+=m*l;
    for(j=1,3,
      if(w[j]==m,next);
      my(other=setminus([1,2,3],Set([j])));
      if(p<=3 || (co[other[1]]-co[other[2]])%p==0,
        X1[j]+=(w[j]-m)*l,
        Xw[j]+=(w[j]-m)*l);
    );
  );
  my(w=vector(3,j,log(max(1,abs(t[j])))/6), m=vecmin(w));
  [K+m,X1+w-m*[1,1,1],Xw];
};

examples() = {
  my(samples=[
    [[3,6,7],[1,1,-1],1],
    [[392263554060380,19805645,392263554060381],[1,1,-1],1],
    [[1,2,3],[1,1,-2],1],
    [[19109300,1,19109301],[1,1,-2],1],
    [[10,6,7],[-2,0,1],1],
    [[3,5,7],[2,2,-1],1],
    [[2,3,4],[1,2,-2],1],
    [[9,4,7],[-1,0,1],3],
    [[366183614348580,2232736001811420,2384717461277761],[1,1,0],3]]);
  for(i=1,#samples,
    my(co=samples[i][1],v=samples[i][2],n=samples[i][3],
       T=packet(co[1],co[2],co[3]),D=T[1],P=T[2],E=ellinit([0,16*D]),
       Q=arith(E,P,v),cert=reduction_certificate(D,P,2));
    if(ellorder(E,Q)!=n || !cert,error("example certificate failed ",co));
    my(depth=depth_summary(co[1],co[2],co[3],D),K=depth[1],X1=depth[2],Xw=depth[3],
       main=sum(j=1,3, v[j]^2*(K+X1[j]+Xw[j])+
                   v[1+(j==1)]*v[3-(j==3)]*(2*X1[j]-Xw[j])));
    print([co,v,n,cert,precision(depth,9),precision(main,9)]);
  );
  for(i=1,2,
    my(E=ellinit(if(i==1,[1,0,0,1,0],[0,1,1,1,-1])));
    print([E[1..5],ellrank(E),elltors(E)]);
  );
};
if(getenv("PACKET_EXAMPLES"),examples(),scan(H));
