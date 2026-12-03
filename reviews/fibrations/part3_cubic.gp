\\ Referee's independent recomputation of the global Tamagawa ratio log_3 c(psi) for the three
\\ rational elliptic quotients over the pure cubic fields (PART3 section 2), and of the rank
\\ arithmetic.  E is built from PART2's model y^2 = x^3 + 9x^2 - 6(k-2)x + (k-2)^2, T = (0, k-2);
\\ minimal scalings are recomputed from Ogg's formula and compared with elllocalred.
\\ Run: nice -n 19 gp -fq part3_cubic.gp < /dev/null
default(nbthreads,1);
chk(c,msg)=if(!c,error(msg));
ncomp(kod)=if(kod==1,1, if(kod>4, kod-4, if(kod<-4, -kod-4+5, if(kod==-1,5, if(kod==2,1, if(kod==3,2, if(kod==4,3, if(kod==-4,7, if(kod==-3,8, if(kod==-2,9))))))))));
{
  my(w=[-999,46657,47385], expect=[2,-1,-1], res=List());
  for(j=1,3,
    my(ab=vecextract(w,7-2^(j-1)), a=ab[1], b=ab[2], c=w[j], k=2*(a+b-2*c)/(a-b), s=k-2);
    my(D=[91,28,5957][j], K=nfinit(y^3-D));
    chk(ispower((a-b)/D,3), "radicand");
    my(E=ellinit([0,9,0,-6*s,s^2],K), T=[0,s]);
    chk(ellorder(E,T)==3, "T of order 3");
    my(Ep=ellinit(ellisogeny(E,T,1),K));
    my(ps=Set(concat([3],factor(abs(numerator(E.disc)*denominator(E.disc)*numerator(Ep.disc)*denominator(Ep.disc)))[,1]~)));
    my(lc=-K.r2, detail=List());
    foreach(ps,p, foreach(idealprimedec(K,p),pr,
      my(le=elllocalred(E,pr), lp=elllocalred(Ep,pr));
      my(vu=(idealval(K,E.disc,pr)-(le[1]+ncomp(le[2])-1))/12, vp=(idealval(K,Ep.disc,pr)-(lp[1]+ncomp(lp[2])-1))/12);
      chk(type(vu)=="t_INT" && type(vp)=="t_INT" && vu==idealval(K,le[3][1],pr) && vp==idealval(K,lp[3][1],pr), "Ogg");
      my(cv=le[4]/lp[4]*(pr[1]^pr[4])^(idealval(K,3,pr)+vu-vp));
      chk(cv==3^valuation(cv,3), "ratio");
      if(valuation(cv,3), listput(detail,[p,pr[3],pr[4],valuation(cv,3)]));
      lc+=valuation(cv,3)));
    print("D = ",D,": log3 c(psi) = ",lc," (nonzero local terms [p,e,f,log3]: ",Vec(detail),"; complex places ",-K.r2,")");
    chk(lc==expect[j], "differs from the author");
    listput(res,lc));
  \\ rank arithmetic: genus-ten rank = 6 + sum_c (rank E_c(K_c) - rank E_c(Q))
  my(lo=6+(4-1)+(2-1)+(1-0), hi=6+(4-1)+(3-1)+(5-0), hig=6+(4-1)+(3-1)+(3-0));
  print("genus-ten rank interval [",lo,",",hi,"], under GRH [",lo,",",hig,"]");
  chk([lo,hi,hig]==[11,16,14], "interval");
}
