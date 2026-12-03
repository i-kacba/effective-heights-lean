\\ Read the numerical archive (header followed by seven integers per row).
{
  my(lines=readstr("near_grids.csv"), hist=vector(7), hist400=vector(7));
  for(i=2,#lines,
    my(v=eval(Str("[",lines[i],"]")),a=v[1],b=v[2],c=v[3],d=v[4],e=v[5]);
    my(g=[b-a,c-a,c-b,d-a,e-a,e-d], f=vector(6,j,factor(abs(g[j]))));
    my(pr=Set(concat(vector(6,j,Vec(f[j][,1])))),M=matrix(#pr,6,j,k,Mod(valuation(g[k],pr[j]),3)));
    my(r=matrank(M));hist[r+1]+=v[7];hist400[r+1]+=v[6]);
  print("joint gap-class ranks, columns 0 through 6, primitive ",hist," sample ",hist400);
}
