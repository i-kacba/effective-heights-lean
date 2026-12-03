\\ Referee re-implementation (PARI/GP) of PART4 section 2, flex offsets of the Part 3 lattice.
\\ Marks (packet order): P0=P1=2(U-V)+off, P2=2U+off, P3=(U-V)+off, P4=-2V+off, P5=U, P6=2V+off, P7=-2U+off, P8=V,
\\ offsets [k]T with T=(0,4) a flex of E_0: y^2=x^3+16, Cayley reading w=(y+4)/(y-4).
\\ Translation by T acts on w by S1(w)=1/(1-w) (cyclically O->T->-T: 1->oo->0), doubling by F(w)=(2w-1)^3/(w(2-w)^3),
\\ negation by w -> 1/w.  For every offset tuple the last packet row gives a polynomial in u=w(U); each irreducible
\\ factor is tested in its residue field: a boundary value (0, 1, oo for some reading) or a failing packet product.
\\ Also checks S1 against the group law on an explicit point.  Run: gp -fq part4_flex.gp
S(w,k) = k = k % 3; if(k==0, w, if(k==1, 1/(1-w), 1-1/w));
F(w) = (2*w-1)^3/(w*(2-w)^3);
packets = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9]];
\\ sanity: translation by T and doubling against the group law on a random point over Q(sqrt)
{
  my(E=ellinit([0,16]), nf=nfinit(t^2-(5^3+16)), En=ellinit([0,16],nf), P=[5,Mod(t,nf.pol)], T=[0,4],
     w(Q)=(Q[2]+4)/(Q[2]-4));
  if(w(elladd(En,P,T)) != S(w(P),1), error("S1"));
  if(w(elladd(En,P,[0,-4])) != S(w(P),2), error("S2"));
  if(w(ellmul(En,P,2)) != F(w(P)), error("F"));
  if(w(ellneg(En,P)) != 1/w(P), error("neg"));
  print("translation by T, doubling and negation on the Cayley reading: checked on a point over Q(sqrt 141)");
}
lastpoly(k2,k6,k7) = {
  my(du=F(u), v=1/(u*S(du,k2)));
  numerator(v*S(F(v),k6)*S(1/du,k7) - 1);
}
classify(f, off) = {
  my(k0=off[1],k1=off[2],k2=off[3],k3=off[4],k4=off[5],k6=off[6],k7=off[7], U=Mod(u,f), du, v, dv, c, dc, r);
  iferr(
    du=F(U); v=1/(U*S(du,k2)); dv=F(v); c=S(1/(U*S(1/dv,k4)),-k3); dc=F(c);
    r=[S(dc,k0),S(dc,k1),S(du,k2),S(c,k3),S(1/dv,k4),U,S(dv,k6),S(1/du,k7),v],
    e, return("boundary"));
  for(i=1,9, if(r[i]==0 || r[i]==1, return("boundary")));
  for(j=1,6, my(p=packets[j]); if(r[p[1]]*r[p[2]]*r[p[3]] != 1, return("packets")));
  "residual";
}
{
  my(cache=Map(), nb=0, np=0, nr=0, tests=0);
  forvec(o=vector(7,i,[0,2]),
    my(key=[o[3],o[6],o[7]], fac);
    if(!mapisdefined(cache,key,&fac), fac=factor(lastpoly(o[3],o[6],o[7]))[,1]; mapput(cache,key,fac));
    for(j=1,#fac,
      my(res=classify(fac[j], o)); tests++;
      if(res=="boundary", nb++, if(res=="packets", np++, nr++; print("residual ", o, " ", fac[j])))));
  print("offset tuples 3^7 = 2187; factor tests ", tests, ": boundary ", nb, ", failing a packet ", np, ", residual ", nr);
}
