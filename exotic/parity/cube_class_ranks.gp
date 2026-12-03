\\ PARI/GP 2.17. Magnitude range supplied by CUBE_D_LO and CUBE_D_HI.
\\ Set CUBE_MIN_RANK=1 to supply generators also on certified rank-one curves.
default(nbthreads,1);
default(parisizemax,384000000);
default(factor_proven,1);
setrand(1);

val_or(key,n) = {
  my(value=getenv(key));
  if(type(value)=="t_STR",eval(value),n)
};

certify_field(g) = {
  my(deg=poldegree(g.pol));
  if(deg==3 && #g!=10,error("cubic descent must expose the actual BNF"));
  my(certified=if(deg==1,1,if(#g==10,bnfcertify(g),bnfcertify(bnfinit(g,1)))));
  [Str(g.pol),certified]
};

certify_rank_fields(state) = {
  \\ PARI 2.17 stores its descent fields in the third component.
  my(fields=state[3]);
  if(!#fields || vecsum(apply(g->poldegree(g.pol),fields))!=3,
    error("unrecognized PARI elliptic descent field layout"));
  apply(g->certify_field(g),fields)
};

good_primes(k) = {
  my(p=nextprime(2^60), good=List());
  while(#good<3,
    if(kronecker(k,p)==1 && isprime(p),
      listput(good,[p,lift(sqrt(Mod(k,p)))])
    );
    p=nextprime(p+1);
  );
  Vec(good)
};

descent(d) = {
  my(start=getwalltime(), k=16*d, E=ellinit([0,0,0,0,k]));
  my(w=ellrootno(E), tors=elltors(E), state=ellrankinit(E));
  my(fields=certify_rank_fields(state), result=ellrank(state), basis=[], primers=[]);
  my(minrank=val_or("CUBE_MIN_RANK",2));
  if(result[2]>=minrank && (result[1]!=result[2] || #result[4]<result[1]),
    my(trial=alarm(val_or("CUBE_RETRY_SECONDS",4),ellrank(state,val_or("CUBE_RETRY_EFFORT",3),result[4])));
    if(type(trial)!="t_ERROR",result=trial);
  );
  my(heegner_seconds=val_or("CUBE_HEEGNER_SECONDS",0));
  if(heegner_seconds>0 && result[1]==1 && result[2]==1 && !#result[4],
    my(point=alarm(heegner_seconds,ellheegner(E)));
    if(type(point)=="t_VEC" && #point==2 && ellisoncurve(E,point) && !ellorder(E,point),
      result[4]=[point]
    );
  );
  if(result[1]>=minrank && result[1]==result[2] && #result[4]==result[1],
    basis=ellsaturation(E,result[4],53);
    primers=good_primes(k);
  );
  print([d,w,result[1..3],fields,tors[1],tors[2],
         apply(v->apply(x->Str(x),v),tors[3]),
         apply(v->apply(x->Str(x),v),basis),
         primers,getwalltime()-start]);
};

rank_or_error(d) = iferr(descent(d),err,print([d,"error",Str(errname(err))]));

{
my(selected=val_or("CUBE_D_LIST",[]));
if(#selected,
  foreach(selected,d,rank_or_error(d));
,
  for(m=val_or("CUBE_D_LO",1),val_or("CUBE_D_HI",300),
    if(m>1 && vecmax(factor(m)[,2])>=6,next);
    forstep(sign=-1,1,2,rank_or_error(sign*m));
  );
);
}
quit;
