default(nbthreads,1);
models=[-343,8,9,36,80,100,108,297,784,1225];
check(B) = {
  my(z=ellrankinit(ellinit([0,B])));
  for(i=1,#z[3],my(w=z[3][i]);
    if(type(w[1])=="t_POL", w=bnfinit(w,1));
    if(bnfcertify(w)!=1,error("class group")));
  my(r=ellrank(z), target=if(B==297,2,1));
  if(r[1]!=target || r[2]!=target || r[3]!=0,error("rank bound"));
  print(B," ",r[1]," ",r[2]," ",r[4]);
};
for(i=1,#models,check(models[i]));
quit
