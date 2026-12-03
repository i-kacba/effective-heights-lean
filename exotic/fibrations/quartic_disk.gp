\\ Rank-one covering elliptic Chabauty, on the d=4 cover at z=w=1.
qdbl(P)={
  my(X=P[1],Y=P[2],Z=P[3],M=3*X^2,S=4*X*Y^2,N=M^2-2*S);
  [N,M*(S-N)-8*Y^4,2*Y*Z];
};
qadd(P,Q)={
  \\ Q is affine and P and Q have different reductions except possibly opposite ones.
  my(X=P[1],Y=P[2],Z=P[3],H=Q[1]*Z^2-X,R=Q[2]*Z^3-Y,N=R^2-H^3-2*X*H^2);
  [N,R*(X*H^2-N)-Y*H^3,Z*H];
};
projection(b)={
  my(a=12,v=b-12,B=4*a*v*b);
  [B,[-4*a*v,4*a*v*(a-v)],8*a^2*v];
};
qm(k,P)={
  my(R=concat(P,[P[1]^0]),bits=binary(k));
  for(i=2,#bits,R=qdbl(R);if(bits[i],R=qadd(R,P)));R;
};
inverse49(x)={my(a=x^(7^4-2));a*(2-x*a)};
ramdisk()={
  my(p=7,f=y^4-12*y^3+57*y^2-135*y+162);
  if(!polisirreducible(Mod(1,p)*f),error("not inert"));
  my(v=ffgen(Mod(1,p)*f,'b),red=projection(v),E=ellinit([0,red[1]^2]),Q=red[2],N=ellorder(E,Q));
  my(b=Mod(y,Mod(1,p^2)*f),d=projection(b),P=qm(N,d[2]));
  if(Mod(1,p)*liftall(P[3])!=0 || Mod(1,p)*liftall(P[2])==0,error("formal coordinates"));
  my(L=-liftall(P[1]*P[3]*inverse49(P[2])));
  if(Mod(1,p)*L!=0,error("formal parameter"));
  my(zlog=subst(lift(Mod(1,p)*(L/p)),y,v));
  if(!zlog || N!=793 || ellcard(E)!=3*N,error("order/log"));
  my(tor=[0,red[1]],ts=[0,d[1]],V=[0],nr=0);
  print("inert p, order, log/p ",[p,N,zlog]);
  for(i=0,N-1,for(j=0,2,
    my(U=elladd(E,V,ellmul(E,tor,j)));
    if(#U==1,
      my(s=-1/(red[3]*zlog^3));
      if(s^p==s,error("rational pole tangent")); print("pole leading coefficient ",s," rational? ",s^p==s);next);
    my(z3=(U[2]+red[1])/red[3]);
    if(z3^p!=z3 || (z3!=0 && z3^2!=1),next);
    if(!z3,my(s=4*red[1]^2*zlog^3/red[3]);
      if(s^p==s,error("rational zero tangent")); print("zero leading coefficient ",s," rational? ",s^p==s);next);
    if(!i,error("unexpected torsion residue"));
    my(R=qm(i,d[2]));if(j,R=qadd(R,[0,if(j==1,d[1],-d[1])]));
    my(r=if(z3==1,1,-1),value=liftall((R[2]+R[3]^3*d[1])*inverse49(R[3]^3*d[3]))-r);
    if(Mod(1,p)*value!=0,error("affine reduction mismatch"));
    my(offset=subst(lift(Mod(1,p)*(value/p)),y,v),slope=3*U[1]^2/red[3]*zlog);
    my(allowed=select(k->my(a=offset+k*slope);a^p==a,[0,1,2,3,4,5,6]));
    print("class [i,j], residue, offset, slope, admissible digits ",[[i,j],r,offset,slope,allowed]);
    if(#allowed,if(r!=1 || slope^p==slope,error("nontransverse surviving disk"));nr++));V=elladd(E,V,Q));
  if(nr!=3,error("unexpected residue count"));
  my(K=nfinit(f),be=Mod(y,f));
  if(#nfroots(K,x^3+be/(12-be)) || #nfroots(K,x^3-12/(12-be)),error("unexpected boundary"));
  print("three transverse disks above z^3=1; neither boundary lifts");
};
ramdisk();
