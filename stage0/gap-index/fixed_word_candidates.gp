\\ Load with gp -fq fixed_word_candidates.gp and call boards([a,b,c],[i,j,k]).
\\ The first word orders the columns; its first two slots define the perpendicular gap.
default(nbthreads,1);
variable_gap = 1-t^3;
variable_curve = ellinit([0,-432*variable_gap^2]);
variable_point = [12*variable_gap/(1-t),36*variable_gap*(1+t)/(1-t)];

read_on_gap(Q,g) = [(Q[2]-36*g)/(6*Q[1]),(Q[2]+36*g)/(6*Q[1])];
on_weierstrass(a,b,g) = [12*g/(b-a),36*g*(a+b)/(b-a)];
variable_read(n) = read_on_gap(ellmul(variable_curve,variable_point,n),variable_gap);
ratio_map(n) = {my(Q=variable_read(n)); simplify(Q[1]/Q[2]);};

word_ok(w) = {
  if(#w!=3,return(0));
  my(v=apply(abs,w));
  vecmin(v)>0 && #Set(v)==3 && gcd(v)==1;
};

parameters(first,second) = {
  if(!word_ok(first) || !word_ok(second),error("words must be primitive with distinct nonzero absolute indices"));
  my(a=variable_read(first[1]), b=variable_read(first[2]));
  my(f=simplify(a[1]/b[1]), h=simplify(a[2]/b[2]));
  my(equation=numerator(simplify(subst(ratio_map(second[2]),t,f)-subst(ratio_map(second[1]),t,h))));
  if(equation==0,error("unexpected identity"));
  if(poldegree(equation)==0,return([]));
  nfroots(,equation);
};

division_read(E,Q,n) = {
  if(n<0,return(division_read(E,ellneg(E,Q),-n)));
  if(n==1,return([Q]));
  my(form=ellxn(E,n), roots=nfroots(,form[1]-Q[1]*form[2]), out=List());
  for(j=1,#roots,
    my(x=roots[j], ordinate);
    if(issquare(x^3+E.a6,&ordinate),
      forstep(sign=-1,1,2,
        my(P=[x,sign*ordinate]);
        if(ellmul(E,P,n)==Q,listput(out,P))
      )
    )
  );
  Vec(out);
};

boards(first,second) = {
  my(ts=parameters(first,second), result=List());
  for(j=1,#ts,
    my(s=ts[j], D=1-s^3, E, P, points, rows, g, F, u, v, candidates);
    if(D==0 || s==0,next);
    E=ellinit([0,-432*D^2]);
    P=on_weierstrass(s,1,D);
    points=apply(n->ellmul(E,P,n), first);
    if(sum(n=1,3,#points[n]!=2),next);
    rows=apply(Q->sign(D)*read_on_gap(Q,D),points);
    if(vecmin(concat(rows))<=0 || #Set(concat(rows))!=6,next);
    g=rows[2][1]^3-rows[1][1]^3;
    F=ellinit([0,-432*g^2]);
    u=on_weierstrass(rows[1][1],rows[2][1],g);
    v=on_weierstrass(rows[1][2],rows[2][2],g);
    if(ellmul(F,u,second[2])!=ellmul(F,v,second[1]),next);
    candidates=division_read(F,ellmul(F,u,second[3]),second[1]);
    for(k=1,#candidates,
      my(last=read_on_gap(candidates[k],g), value, cube, data, den);
      if(vecmin(last)<=0,next);
      value=last[1]^3+rows[3][1]^3-rows[1][1]^3;
      if(value<=0 || !ispower(value,3,&cube),next);
      data=concat(concat(rows),concat(last,[cube]));
      if(#Set(data)!=9,next);
      den=lcm(apply(denominator,data));
      data*=den;
      listput(result,data/gcd(data))
    )
  );
  Set(Vec(result));
};
