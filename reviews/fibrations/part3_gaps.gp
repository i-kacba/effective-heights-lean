\\ Referee's independent replay of the gap enumeration of PART3 section 4 (box [1,20]^4).
\\ Run: nice -n 19 gp -fq part3_gaps.gp < /dev/null
\\ A square of nine distinct positive rational cubes, rows P0<P1<P2, columns ordered so that the
\\ additive values are r_i + s_j with r = (0,a,a+b), s = (0,c,c+d), a,b,c,d > 0.  Tests used:
\\  (1) distinct cells;  (2) positive rank of X^3+Y^3 = u for the six gaps and the nine gap
\\  products;  (3) no three cells in arithmetic progression (Euler-Legendre);  (4) positive
\\  rank for every difference of two cells (each is a difference of two positive cubes).
\\ Every test is invariant under translation of all values and under rescaling by a cube.
default(nbthreads,1);
chk(c,msg)=if(!c,error(msg));
cf(n)={my(F=factor(n)); prod(i=1,#F~,F[i,1]^(F[i,2]%3))};
RK=Map();
\\ 1: proven positive rank, 0: proven rank 0, -1: undecided
rk(n)={
  my(d=cf(abs(n)));
  if(mapisdefined(RK,d), return(mapget(RK,d)));
  my(r=ellrank(ellinit([0,-432*d^2])), v=if(r[1]>0,1,if(r[2]==0,0,-1)));
  mapput(RK,d,v); v;
};
{
  my(H=20, n15=0, ndist=0, ndist15=0, nap=0, ndiff=0, und=0, reps=List());
  for(a=1,H, for(b=1,H, for(c=1,H, for(d=1,H,
    my(R=[a,b,a+b], S=[c,d,c+d]);
    my(t15=vector(6,i,rk(concat(R,S)[i])), m9=vector(9,i,rk(R[(i-1)\3+1]*S[(i-1)%3+1])));
    if(vecmin(concat(t15,m9))<0, und++);
    my(pass=(vecmin(t15)==1 && vecmin(m9)==1));
    n15+=pass;
    my(r=[0,a,a+b], s=[0,c,c+d], cells=vector(9,k,r[(k-1)\3+1]+s[(k-1)%3+1]));
    if(#Set(cells)<9, next);
    ndist++;
    if(!pass, next);
    ndist15++;
    \\ arithmetic progressions among the nine cells
    my(ap=0); for(i=1,9, for(j=1,9, if(i!=j && setsearch(Set(cells), 2*cells[j]-cells[i]) && 2*cells[j]-cells[i]!=cells[j], ap=1)));
    if(ap, next);
    nap++;
    \\ all differences of two cells must have positive rank
    my(ok=1); for(i=1,9, for(j=i+1,9, if(rk(cells[i]-cells[j])==0, ok=0)));
    if(ok, ndiff++; listput(reps,[a,b,c,d]))))));
  print("shapes ",H^4,", passing the fifteen rank tests ",n15,", distinct cells ",ndist,
        ", distinct and passing ",ndist15,", no 3-term progression ",nap,", all cell differences of positive rank ",ndiff);
  chk(und==0, "undecided rank");
  chk(n15==81 && ndist==112440 && ndist15==56 && ndiff==0, "counts differ from PART3");
  \\ the author's weaker filter (a != b, c != d) leaves 32, and |r - s| alone already kills them
  my(n32=0, kill=0);
  for(a=1,H, for(b=1,H, for(c=1,H, for(d=1,H,
    my(R=[a,b,a+b], S=[c,d,c+d]);
    if(#setintersect(Set(R),Set(S)) || a==b || c==d, next);
    if(vecmin(vector(15,i,if(i<=6,rk(concat(R,S)[i]),rk(R[(i-7)\3+1]*S[(i-7)%3+1]))))<1, next);
    n32++;
    if(vecmin(vector(9,i,rk(abs(R[(i-1)\3+1]-S[(i-1)%3+1]))))==0, kill++)))));
  print("disjoint gap sets, a != b, c != d, all fifteen tests: ",n32,"; excluded by some |r - s| of rank 0: ",kill);
  chk(n32==32 && kill==32, "32 shapes");
}
