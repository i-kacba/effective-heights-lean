\\ Inert good-prime elliptic Chabauty for all three branches of each rational disk.
read("quartic_points.gp");
qffpoly(t,v)={
  my(H=matrix(4,4,i,j,trace(v^(i+j-2))));
  Polrev(lift(H^-1*fqcoords(t,v)),y);
};
qroot(w,target,loc)={
  my(p=loc[3],g=loc[2],u=fqsub(qffpoly(w,loc[1]),g));
  for(i=1,logint(loc[4],2)+1,u=(2*u+target*fqinv(u,p,loc[4])^2)/3);u;
};
qarc(m,z,inf,w,N,loc)={
  my(v=loc[1],g=loc[2],p=loc[3],a=3*m[5],b=fqsub(m[7],g),c=fqsub(m[6],g),u=fqsub(m[4],g));
  my(target=if(inf,(c*z^3-a)/b,(c-a*z^3)/b),ww=qroot(w,target,loc));
  if(inf,return(fqsub(liftall(u*ww*z*fqinv(2*a-c*z^3,p,loc[4]))/p,v)));
  my(Q=[-4*a*b*z*ww*fqinv(u^2,p,loc[4]),4*a*b*(2*a*z^3-c)*fqinv(u^3,p,loc[4])]);
  fqdisc(Q,N,loc);
};
gooddisks(K,i,p)={
  my(m=quarticmodel(K,i),basis=qbasis(K,i),loc=fqlocal(K.pol,p,2),v=loc[1],b=fqsub(m[7],v),c=fqsub(m[6],v),u=fqsub(m[4],v),a=3*m[5],E=ellinit([0,fqsub(m[2],v)^2]));
  if(ellcard(E)%p==0,error("reduction order divisible by p"));
  my(M=Mat(apply(P->fqcoords(fqlg(P,m[2],loc),v),basis)));
  if(matrank(M)<#basis,error("MW logarithms deficient"));
  my(A=matker(M~)~,out=List());
  for(t=0,p,my(inf=t==p,z=if(inf,0,t),target=if(inf,-a/b,(c-a*z^3)/b),w);
    if(!ispower(target,3,&w),next);
    if(!w,error("ramified finite w"));
    my(zz=ffprimroot(v)^((p^4-1)/3));
    for(k=0,if(p%3==1,0,2),
      my(w0=w*zz^k,N=if(inf,1,ellorder(E,[-4*a*b*z*w0/u^2,4*a*b*(2*a*z^3-c)/u^3])));
      my(L=qarc(m,z,inf,w0,N,loc),L1=qarc(m,z+p,inf,w0,N,loc));
      my(O=A*fqcoords(L,v),D=A*fqcoords(L1-L,v),hits=select(j->!vecsum(lift(O+j*D)),vector(p,j,j-1)));
      if(#hits,listput(out,[t,k,hits]))));
  print("case, p, residue disks [p means infinity] and first lifting digits ",[i,p,Vec(out)]);
  [Vec(out)];
};
