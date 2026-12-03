\\ Referee's independent checks at inert primes for PART4 (rows 1, 2, 3, 5, 6).
\\  (1) rank lower bounds at a different inert prime (61) with the referee's arithmetic;
\\  (2) the 43-adic residue-disk test for rows 1, 5, 6, recomputed from scratch, with a
\\      second-order check of the linear formula at z0 + 2*43.
\\ The witness points are taken from the author's quartic_points.gp (data) and checked on the curve.
\\ Run from this directory: nice -n 19 gp -fq part4_inert.gp < /dev/null
read("part4_lib.gp");
read("../../exotic/fibrations/quartic_points.gp");
K=qfield();
pts(i)={
  my(m=quarticmodel(K,i), r=rowdata(i), P=qbasis(K,i));
  chk(m[2]==r[5] && m[4]==r[4], "model differs from the table");
  foreach(P,Q, chk(Q[2]^2==Q[1]^3+r[5]^2, "witness not on the curve"));
  P;
};
\\ normalized log  log(nP)/(l n) mod l  in power-basis coordinates
nlog(L,Q,C6,Eg,gen)={
  my(l=L[1], Qb=apply(z->subst(lift(lift(z)),'y,gen),Q), n=ellorder(Eg,Qb));
  chk(n%l, "order divisible by l");
  my(R=emul(L,n,apply(z->emb(L,z),Q)), lg=flog(L,R,emb(L,C6^2)));
  chk(lg[2]>=3, "formal log accuracy");
  Mod(apply(c->truncate(c/(l*n)),coeffs(L,lg[1])),l)~;
};
{
  my(l=61, Ll=LOC(l,f*(1+O(l^8)),8), gen=ffgen(Mod(1,l)*f,'t));
  chk(polisirreducible(Mod(1,l)*f), "61 not inert");
  foreach([1,2,3,5,6],i,
    my(r=rowdata(i), B=r[5], Eg=ellinit([0,subst(lift(B),'y,gen)^2]), P=pts(i));
    chk(ellcard(Eg)%l, "card divisible by 61");
    my(M=matconcat(apply(Q->nlog(Ll,Q,B,Eg,gen),P)));
    print("row ",i,": rank lower bound at 61 = ",matrank(M)," (",#P," witnesses), #E(F_61^4) = ",ellcard(Eg));
    chk(matrank(M)==#P, "dependent witnesses"));
}

\\ ---------------------------------------------------------------- 43-adic disks
disk43(i)={
  my(l=43, pr=6, L=LOC(l,f*(1+O(l^pr)),pr), gen=ffgen(Mod(1,l)*f,'t), r=rowdata(i), a=r[1], b=r[2], c=r[3], u=r[4], B=r[5]);
  my(Eg=ellinit([0,subst(lift(B),'y,gen)^2]), P=pts(i));
  my(W=matconcat(apply(Q->nlog(L,Q,B,Eg,gen),P)), A=matker(W~)~);   \\ annihilator rows
  chk(matrank(W)==#P, "rank at 43");
  my(aa=emb(L,a), bb=emb(L,b), cc=emb(L,c), uu=emb(L,u), ib=inv(L,bb), out=List());
  for(t=0,l,
    my(inf=(t==l), T0=if(inf, -a/b, (c-a*t^3)/b), T0g=subst(lift(T0),'y,gen), w0);
    if(T0g==0, error("ramified"));
    if(!ispower(T0g,3,&w0), next);
    \\ lift the cube root along the disk and evaluate the log at parameters z0, z0+43, z0+86
    my(vals=vector(3,k,
      my(q=if(inf,(k-1)*l,t+(k-1)*l), Tz=if(inf, (cc*q^3-aa)*ib, (cc-aa*q^3)*ib), w=Mod(subst(w0.pol,'t,'y)*(1+O(l^pr)),L[2]));
      for(j=1,6, w=w-(w^3-Tz)*inv(L,3*w^2));
      chk(lv(L,w^3-Tz)>=pr-1, "cube root");
      if(inf,
        my(tt=uu*w*q*inv(L,2*aa-cc*q^3)); Mod(apply(c->truncate(c/l),coeffs(L,tt)),l)~,
        my(Q=[-4*aa*bb*q*w*inv(L,uu^2), 4*aa*bb*(2*aa*q^3-cc)*inv(L,uu^3)]);
        my(n=ellorder(Eg,apply(z->subst(Polrev(apply(truncate,coeffs(L,z)),'y),'y,gen),Q)));
        my(R=emul(L,n,Q), lg=flog(L,R,emb(L,B^2)));
        if(#R==1, vector(poldegree(f),j,Mod(0,l))~, Mod(apply(c->truncate(c/l),coeffs(L,lg[1])),l)~))));
    \\ second-order check of linearity: L(z0+86) - L(z0) = 2 (L(z0+43) - L(z0))
    chk(vals[3]-vals[1]==2*(vals[2]-vals[1]), "nonlinear first digits");
    my(O=A*vals[1], D=A*(vals[2]-vals[1]), hits=select(j->O+j*D==0,[0..l-1]));
    if(#hits, chk(D!=0, "non-transverse disk"); listput(out,[if(inf,"oo",t),hits])));
  print("row ",i,": surviving 43-adic disks [residue, admissible next digits] = ",Vec(out));
  Vec(out);
};
{
  chk(disk43(1)==[[1,[0]],[6,[33]],[36,[9]]], "row 1 disks");
  chk(disk43(5)==[[0,[0]]], "row 5 disks");
  chk(disk43(6)==[["oo",[0]]], "row 6 disks");
  \\ the three row-1 survivors are the 43-adic cube roots of unity, which lift to w = 1 points
  my(z=polrootspadic(x^3-1,43,4)); print("43-adic cube roots of 1: ", apply(r->truncate(r)%43^2, z), " (first two digits)");
}
