\\ Which scalene primitive lines with H <= 30, abcD != 0, lie on the identity components of genus >= 2
\\ (any ordering of a,b,c, any sign)?  Equations from components.sing (own group law).  Run: gp -fq small_points_check.gp
Dl(a,b,c) = (a^3-b^3-c^3)^2 - 4*b^3*c^3;
{
  my(src=readstr("components.sing"), comps=List());
  foreach(src, l, if(#l>7 && Strchr(Vecsmall(l)[1..7])=="report(",
      my(parts=strsplit(l, "\", "), name=strsplit(parts[1],"\"")[2], f=eval(strsplit(parts[2],");")[1]));
      listput(comps, [name, f])));
  my(H=30, hits=vector(#comps,i,List()));
  for(c=1,H, for(b=-H,H, for(a=-H,H,
     if(!a||!b||a==b||b==c||a==c||gcd([a,b,c])!=1||Dl(a,b,c)==0, next);
     for(i=1,#comps, if(substvec(comps[i][2],['a,'b,'c],[a,b,c])==0, listput(hits[i],[a,b,c]))))));
  for(i=1,#comps, print(comps[i][1], ": ", #hits[i], " ordered signed points", if(#hits[i]&&#hits[i]<=12, Str(" ", Vec(hits[i])), "")));
}
