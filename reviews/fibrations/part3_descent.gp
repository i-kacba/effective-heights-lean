\\ Referee's independent checks of the descent behind PART3 section 3.
\\ Run: nice -n 19 gp -fq part3_descent.gp < /dev/null
\\ A. 3-adic exclusion of the pairs (A,B) (PART2's mod-729 test, now load-bearing).
\\ B. The cube classes delta of 3s - beta, d in {1,2,4,36,1/9}: global S-unit classes and
\\    local solubility at 2 and 3 for z in Q_p, decided with nfislocalpower and a
\\    ball-refinement argument (independent of the author's ideallog code).
\\ C. 3-isogeny Selmer bounds for the six covering curves over the quartic field, with
\\    E' = y^2 = x^3 - 27B^2 from the explicit isogeny, Tamagawa ratios assembled here,
\\    and local images decided by nfislocalpower membership (no ideallog coordinates).
default(nbthreads,1); default(parisizemax, 2^29);
chk(c,msg)=if(!c,error(msg));
\\ nfislocalpower with denominators cleared by a cube (PARI 2.17.4 raises a type error on some
\\ non-integral inputs); the class modulo cubes is unchanged
islp(nf,pr,a,n)={ my(dd=denominator(content(nfalgtobasis(nf,a)))); nfislocalpower(nf,pr,a*dd^n,n); };
f=y^4-12*y^3+57*y^2-135*y+162;

\\ ---------------------------------------------------------------- A
W(u,v)=u^4-u^3*v+u^2*v^2+3*v^4;
\\ cube class of an integer n in Q_3 is determined by n mod 3^(v+2); returns 1 cube, 0 not, -1 undetermined
cube3(n,K)={
  if(n%3^K==0,return(-1));
  my(v=valuation(n,3)); if(v+2>K,return(-1));
  if(v%3,return(0));
  my(u=(n/3^v)%9); (u==1 || u==8);
};
{
  my(K=10, out=List());
  for(A=0,1, my(Aa=[1,9][A+1]); foreach([1,2,4,9,18,36],Bb, if(gcd(Aa,Bb)==1,
    my(ok=0, und=0, reps=concat(vector(3^K,i,[i-1,1]), vector(3^(K-1),i,[1,3*(i-1)])));
    foreach(reps,r,
      my(u=Aa*r[1]^3, w=Bb*r[2]^3);
      if(u%3==0 && w%3==0, next);
      my(c=cube3(Aa*Bb*W(u,w-u),K));
      if(c==1, ok++, if(c==-1, und++)));
    listput(out,[[Aa,Bb],ok,und]))));
  print("A. pairs (A,B): [pair, residue classes with a 3-adic cube, undetermined]: ", Vec(out));
  my(surv=[x[1] | x<-Vec(out), x[2]+x[3]>0]);
  chk(surv==[[1,1],[1,2],[1,4],[1,36],[9,1]], "3-adic survivors");
  print("A. 3-adically possible pairs: ", surv);
}

\\ ---------------------------------------------------------------- B
\\ cube threshold: 1+x is a cube in K_pr when v_pr(x) >= thr(pr)
thr(pr)=if(pr[1]==3, (3*pr[3])\2+1, 1);
\\ recursive ball test: z = p^k (u0 + p^M t), t in Z_p; returns the list of candidate indices
\\ realised (or all candidates when the class cannot be fixed within the depth limit)
ball(nf,p,k,u0,M,d,beta,C,depth)={
  my(V=idealprimedec(nf,p), z=p^k*u0, g=3*d*z^3-beta, okc=1);
  for(i=1,#V, my(pr=V[i]);
    if(idealval(nf,3*d,pr)+3*k*pr[3]+M*pr[3] < idealval(nf,g,pr)+thr(pr), okc=0));
  if(okc, return(select(j->vecprod(vector(#V,i,islp(nf,V[i],g/C[j],3))),[1..#C],1)));
  if(depth==0, return([1..#C]));
  my(res=[]); for(j=0,p-1, res=setunion(res, Set(ball(nf,p,k,u0+j*p^M,M+1,d,beta,C,depth-1)))); res;
};
localtest(nf,p,d,beta,C)={
  my(V=idealprimedec(nf,p), klo=0, khi=0, res);
  \\ tails: for v_p(z) <= klo the class is that of 3d, for v_p(z) >= khi that of -beta
  while(vecmin(vector(#V,i,idealval(nf,beta,V[i])-idealval(nf,3*d,V[i])-3*klo*V[i][3]-thr(V[i])))<0, klo--);
  while(vecmin(vector(#V,i,idealval(nf,3*d,V[i])+3*khi*V[i][3]-idealval(nf,beta,V[i])-thr(V[i])))<0, khi++);
  res=Set(select(j->vecprod(vector(#V,i,islp(nf,V[i],3*d/C[j],3))),[1..#C],1));
  res=setunion(res, Set(select(j->vecprod(vector(#V,i,islp(nf,V[i],-beta/C[j],3))),[1..#C],1)));
  for(k=klo+1,khi-1, for(u=1,p-1, res=setunion(res, Set(ball(nf,p,k,u,1,d,beta,C,9)))));
  res;
};
{
  my(bnf=bnfinit(f,1), nf=bnf.nf, beta=Mod(y,f));
  chk(bnfcertify(bnf)==1 && bnf.no==2 && bnf.tu[1]==2 && bnf.r1==0, "field data");
  my(S=concat(idealprimedec(nf,2),idealprimedec(nf,3)), U=bnfunits(bnf,S)[1]);
  U=vector(#U-1,i,nfbasistoalg(nf,nffactorback(nf,U[i])));
  print("B. primes over 2 and 3: ", apply(pr->[pr[1],pr[3],pr[4]],S), "; S-unit rank ", #U);
  \\ the valuation argument outside 2,3: every prime of degree one above p is unramified or
  \\ (at 761) occurs with a cofactor of degree two; checked on the factorisation
  my(F761=factormod(f,761)); print("B. f mod 761: ", F761);
  my(expected=Map([1,[3-beta]; 2,[6-beta,-6-beta]; 4,[12-beta]; 36,[-beta]; 1/9,[1/3]]));
  foreach([1,2,4,36,1/9],d,
    my(C=List());
    forvec(e=vector(#U,i,[0,2]), my(dl=prod(i=1,#U,U[i]^e[i])); if(ispower(d*norm(dl),3), listput(C,dl)));
    C=Vec(C);
    my(n0=#C, r2=localtest(nf,2,d,beta,C), C2=vecextract(C,r2), r3=localtest(nf,3,d,beta,C2), C3=vecextract(C2,r3));
    my(ex=mapget(expected,d));
    chk(#C3==#ex, Str("class count for d=",d));
    \\ each surviving class equals one of the author's representatives modulo cubes
    foreach(ex,de, chk(#select(c->#nfroots(nf,x^3-c/de),C3)==1, "representative"));
    print("B. d = ",d,": ",n0," norm-compatible classes, ",#C2," after Q_2, ",#C3," after Q_3; representatives ",lift(ex)));
}

\\ ---------------------------------------------------------------- C
\\ Kodaira symbol -> number of components m (Ogg: v(Delta_min) = f + m - 1)
ncomp(kod)={
  if(kod==1,1, if(kod>4, kod-4, if(kod<-4, -kod-4+5, if(kod==-1,5, if(kod==2,1, if(kod==3,2, if(kod==4,3, if(kod==-4,7, if(kod==-3,8, if(kod==-2,9)))))))))) ;
};
\\ local data: log_3 c_v(psi) for psi: E' -> E, E: y^2 = x^3 + B^2, E': y^2 = x^3 - 27 B^2,
\\ psi^* omega_E = 3 omega_E' on these models
logc(nf,B,pr)={
  my(E=ellinit([0,B^2],nf), Ep=ellinit([0,-27*B^2],nf));
  my(le=elllocalred(E,pr), lp=elllocalred(Ep,pr));
  \\ minimal scaling exponents from discriminant valuations and Ogg's formula
  my(vu=(idealval(nf,E.disc,pr)-(le[1]+ncomp(le[2])-1))/12, vp=(idealval(nf,Ep.disc,pr)-(lp[1]+ncomp(lp[2])-1))/12);
  chk(type(vu)=="t_INT" && type(vp)=="t_INT", "Ogg");
  chk(vu==idealval(nf,le[3][1],pr) && vp==idealval(nf,lp[3][1],pr), "minimal scaling");
  my(c=le[4]/lp[4]*(pr[1]^pr[4])^(idealval(nf,3,pr)+vu-vp));
  chk(c==3^valuation(c,3), "ratio not a power of 3");
  valuation(c,3);
};
musub(nf,pr)=if(pr[1]==3, islp(nf,pr,-3,2), (pr[1]^pr[4])%3==1);
\\ membership of g in the span of the local basis Lb modulo local cubes
inspan(nf,pr,g,Lb)={
  forvec(e=vector(#Lb,i,[0,2]), if(islp(nf,pr,g*prod(i=1,#Lb,Lb[i]^(-e[i])),3),return(1)));
  0;
};
\\ local image of E(K_v)/psi E'(K_v): classes of y - B over local points (x,y)
localimage(nf,B,pr,target,pi)={
  my(Lb=List(), gg=2*B);
  if(!islp(nf,pr,gg,3), listput(Lb,gg));
  my(tries=0);
  while(#Lb<target && tries<4000, tries++;
    my(u=nfbasistoalg(nf,vector(poldegree(nf.pol),j,random(19)-9)~), sh=random(13)-6);
    if(!u, next);
    my(yy=B*((-1)^random(2)+u*pi^sh), z=yy^2-B^2);
    if(!z || yy==B || !islp(nf,pr,z,3), next);
    my(g=yy-B); if(!inspan(nf,pr,g,Vec(Lb)), listput(Lb,g)));
  \\ overshoot test: no further independent class should appear
  my(extra=0);
  for(t=1,150, my(u=nfbasistoalg(nf,vector(poldegree(nf.pol),j,random(19)-9)~), sh=random(13)-6);
    if(!u, next); my(yy=B*((-1)^random(2)+u*pi^sh), z=yy^2-B^2);
    if(!z || yy==B || !islp(nf,pr,z,3), next);
    if(!inspan(nf,pr,yy-B,Vec(Lb)), extra++));
  chk(!extra, "local image larger than predicted");
  [Vec(Lb), #Lb==target];
};
selmer(bnf,B,label)={
  my(nf=bnf.nf, places=idealfactor(nf,6*B)[,1]~, Sv=select(pr->idealval(nf,2*B,pr)>0, places));
  chk(bnf.no%3, "class group has 3-torsion: not handled here");
  my(U=bnfunits(bnf,Sv)[1]); U=vector(#U-1,i,nfbasistoalg(nf,nffactorback(nf,U[i])));
  my(lc=-nf.r2, conds=List(), omitted=0);
  foreach(places,pr,
    my(l=logc(nf,B,pr), t=l+musub(nf,pr), pi=nfbasistoalg(nf,idealappr(nf,pr)));
    lc+=l;
    my(img=localimage(nf,B,pr,t,pi));
    if(img[2], listput(conds,[pr,img[1]]), omitted++));
  \\ brute force over K(S,3) = O_S^x / cubes
  my(cnt=0);
  forvec(e=vector(#U,i,[0,2]),
    my(g=prod(i=1,#U,U[i]^e[i]), ok=1);
    for(k=1,#conds, my(pr=conds[k][1]);
      \\ valuation condition is part of membership: local images have valuation 0 mod 3 off 2B
      if(!inspan(nf,pr,g,conds[k][2]), ok=0; break));
    cnt+=ok);
  my(s=valuation(cnt,3)); chk(cnt==3^s, "Selmer count");
  print("C. ",label,": S-unit rank ",#U,", log3 c(psi) = ",lc,", dim Sel^psi <= ",s,
        if(omitted,Str(" (",omitted," local conditions omitted)"),""),", rank <= ",2*s-lc);
  [s,lc,2*s-lc];
};
{
  my(bnf=bnfinit(f,1), b=Mod(y,f));
  chk(bnfcertify(bnf)==1, "certify");
  my(cases=[[1,3-b],[2,6-b],[2,-6-b],[4,12-b],[36,-b],[1/9,1/3]], res=List());
  for(i=1,#cases, setrand(1000+i);
    my(d=cases[i][1], de=cases[i][2], B=4*(3*d)*(-de)*b);
    B*=denominator(content(lift(B)))^3;
    listput(res, selmer(bnf,B,Str("d = ",d,", delta = ",lift(de)))));
  print("C. [Selmer, log3 c, rank bound]: ", Vec(res));
}
