\\ Ordered adjacent positive gaps on each axis in [1,H], with all twists tested.
default(nbthreads,1);
cubefreepart(n)={my(f=factor(n));prod(i=1,matsize(f)[1],f[i,1]^(f[i,2]%3))};
gapbox(H)={
  my(cache=Map(),rho=vector(4*H^2),filters=vector(2,i,vector(3)),uncertain=List(),physical=vector(4),orbits=List());
  for(a=1,2*H,for(b=1,2*H,
    my(n=a*b,d=cubefreepart(n));
    if(!mapisdefined(cache,d),
      my(r=ellrank(ellinit([0,-432*d^2])));
      my(v=if(r[1]>0,2,if(!r[2],0,1)));mapput(cache,d,v);
      if(v==1,listput(uncertain,d)));
    rho[n]=mapget(cache,d)));
  for(a=1,H,for(b=1,H,for(c=1,H,for(d=1,H,
    my(r=[a,b,a+b],s=[c,d,c+d],axis=vecmin(concat(vector(3,i,rho[r[i]]),vector(3,i,rho[s[i]]))));
    my(mix=vecmin(vector(9,i,rho[r[(i-1)\3+1]*s[(i-1)%3+1]])));
    if(!#setintersect(Set(r),Set(s)),
      physical[1]++;
      if(min(axis,mix)==2,physical[2]++;if(a!=b && c!=d,physical[3]++;
        listput(orbits,vecsort([vecsort([a,b]),vecsort([c,d])]));
        if(prod(i=1,3,prod(j=1,3,rho[abs(r[i]-s[j])])),physical[4]++))));
    for(k=1,2,filters[k]+=[axis>=k,mix>=k,min(axis,mix)>=k])))));
  if(H==20 && (filters!=[[1600,1397,81],[1600,1397,81]] || #uncertain),error("unexpected rank filters"));
  print("H, total, [axes, rectangles, both] pass upper then lower ",[H,H^4,filters]);
  if(H==20 && physical!=[112440,56,32,0],error("physical filter"));
  print("disjoint, disjoint passing, axis AP-free, after diagonal tests ",physical," symmetry representatives ",Set(Vec(orbits)));
  if(H==20,foreach(Set(Vec(orbits)),pair,foreach(pair[1],a,foreach(pair[2],c,
    my(r=[0,a,vecsum(pair[1])],s=[0,c,vecsum(pair[2])],cells=Set(concat(vector(3,i,vector(3,j,r[i]+s[j])))),hit=0);
    for(i=1,#cells,for(j=i+1,#cells,if(setsearch(cells,2*cells[j]-cells[i]),hit=1)));
    if(!hit,error("no arithmetic progression on the shape"))))));
  print("unresolved cube classes ",Set(uncertain));
};
gapbox(20);
