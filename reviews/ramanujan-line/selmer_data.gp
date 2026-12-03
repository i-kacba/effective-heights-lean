\\ Referee: global data for the 3-isogeny descent of PART5, printed for the
\\ independent Python implementation (local_images.py) and for the record.
\\   gp -fq selmer_data.gp > selmer_data.out
\\ PARI is used here only for: certified class group and S-units of K, and
\\ (for comparison, not as input) its reduction data over Q and over K.
default(nbthreads,1);
{
my(A=111,B=9812992,K=bnfinit(y^3-37,1),g=Mod(y,K.pol));
print("# certified: ",bnfcertify(K),"  class group ",K.cyc,"  torsion units ",K.tu[1],
      "  signature ",K.sign,"  disc ",K.disc,"  regulator ",K.reg);
my(S=Vec(idealfactor(K,2*B)[,1]));
print("# primes above 2B [p,e,f] and class in Cl(K): ",
      vector(#S,i,[S[i].p,S[i].e,S[i].f,bnfisprincipal(K,S[i],0)]));
my(su=bnfunits(K,S)[1]);
my(U=vector(#su-1,i,lift(nfbasistoalg(K,nffactorback(K,su[i])))));
print("# number of S-unit generators modulo torsion: ",#U);
for(i=1,#U,print("SUNIT ",vector(3,j,polcoef(U[i],j-1))));
\\ norms, to see that these are S-units
print("# norms: ",vector(#U,i,factor(abs(norm(Mod(U[i],K.pol))))~));
\\ reduction data, PARI, over Q
my(eq=[0,A^2,0,2*A*B,B^2],EQ=ellinit(eq),T=[0,B]);
my(EpQ=ellinit(ellisogeny(EQ,T,1)));
print("# E' = E/<T> (Velu model) a-invariants: ",EpQ[1..5]);
print("# over Q: conductor(E) ",factor(ellglobalred(EQ)[1])~,"  torsion E, E': ",elltors(EQ)[2],elltors(EpQ)[2]);
foreach([2,3,5,7,13,37],p,
  my(r=elllocalred(EQ,p),rp=elllocalred(EpQ,p));
  print("LOCQ ",p," E: f=",r[1]," kod=",r[2]," c=",r[4]," v(u)=",valuation(r[3][1],p),
        "   E': f=",rp[1]," kod=",rp[2]," c=",rp[4]," v(u)=",valuation(rp[3][1],p)));
\\ reduction data, PARI, over K (this is what the author's certificate uses)
my(E=ellinit(eq,K),Ep=ellinit(ellisogeny(E,T,1),K));
foreach([2,3,5,7,13,37],p,foreach(idealprimedec(K,p),v,
  my(r=elllocalred(E,v),rp=elllocalred(Ep,v));
  print("LOCK ",[p,v.e,v.f]," E: f=",r[1]," kod=",r[2]," c=",r[4]," v(u)=",idealval(K,nfbasistoalg(K,r[3][1]),v),
        "   E': f=",rp[1]," kod=",rp[2]," c=",rp[4]," v(u)=",idealval(K,nfbasistoalg(K,rp[3][1]),v))));
\\ rank over Q and the canonical height pairing of R and P over K
print("# ellrank(E/Q) = ",ellrank(EQ)[1..2],"   ellrank(E'/Q) = ",ellrank(EpQ)[1..2]);
my(q=37,lam=7168/37,X=1/g,H=-92/37,xi=X+1/X,V=H*(X-1)/X^2);
my(P=[q^2*lam/(xi-2),q^3*lam*V/(xi-2)^2],R=[384442663/8649,14054190574564/804357]);
print("# P = ",lift(P));
print("# on curve: ",ellisoncurve(E,P)," ",ellisoncurve(E,R));
my(M=ellheightmatrix(E,[P,R*Mod(1,K.pol)]));
print("# height matrix of [P,R] over K: ",M,"  regulator ",matdet(M));
print("# torsion of E(K): ",elltors(E)[1..2]);
\\ classes of the psi-descent function f = y - A x - B on the known points
print("FPOINT P ",vector(3,j,polcoef(lift(P[2]-A*P[1]-B),j-1)));
print("FPOINT R ",[R[2]-A*R[1]-B,0,0]);
print("FPOINT T ",[1/(-2*B),0,0]);
\\ the trace of P down to Q
print("# P + P' + P'' (trace to Q) is O: checked 61-adically in referee_checks.py (D6)");
}
