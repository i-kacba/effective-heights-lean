\\ PARI/GP 2.17. Magnitude range supplied by CUBE_D_LO and CUBE_D_HI.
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
  if(result[2]>=2 && (result[1]!=result[2] || #result[4]<result[1]),
    my(trial=alarm(4,ellrank(state,3,result[4])));
    if(type(trial)!="t_ERROR",result=trial);
  );
  if(result[1]>=2 && result[1]==result[2] && #result[4]==result[1],
    basis=ellsaturation(E,result[4],53);
    primers=good_primes(k);
  );
  print([d,w,result[1..3],fields,tors[1],tors[2],
         apply(v->apply(x->Str(x),v),tors[3]),
         apply(v->apply(x->Str(x),v),basis),
         primers,getwalltime()-start]);
};

{
for(m=val_or("CUBE_D_LO",1),val_or("CUBE_D_HI",300),
  if(m>1 && vecmax(factor(m)[,2])>=6,next);
  forstep(sign=-1,1,2,
    iferr(descent(sign*m),err,print([sign*m,"error",Str(errname(err))]));
  );
);
}
quit;
