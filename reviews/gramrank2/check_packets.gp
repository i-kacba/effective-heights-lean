\\ Exact relations and local depths on the unscaled model.
must(ok, reason) = if(!ok, error(reason));
disc(a,b,c) = (a^3-b^3-c^3)^2-4*b^3*c^3;
marks(a,b,c) = [[4*b*c,4*(a^3-b^3-c^3)], [4*c*a,4*(b^3-c^3-a^3)], [4*a*b,4*(c^3-a^3-b^3)]];
curve(D) = ellinit([0,0,0,0,16*D]);
depth(P,p,v) = if(P==[0], oo, max(0, v/6-valuation(P[1],p)/2));
cuberootmod(value,p,n,root) = {
  for(j=1,n-1,
    for(k=0,p-1,
      my(t=root+k*p^j);
      if((t^3-value)%p^(j+1)==0, root=t; break);
    );
  );
  must((root^3-value)%p^n==0, "cube root lift");
  root
};

relation(a,b,c,m) = {
  my(D=disc(a,b,c), E=curve(D), P=marks(a,b,c));
  must(gcd(gcd(a,b),c)==1 && D!=0, "primitive smooth packet");
  must(vecmin(apply(Q->ellisoncurve(E,Q),P))==1, "marks");
  must(elladd(E,P[1],P[2])==ellmul(E,P[3],m), "group relation");
  D
};

conic(r,s) = {
  my(a=r*(r+s), b=s*(r+s), c=r^2+r*s+s^2, D=relation(a,b,c,1));
  must(D==-(r*s)^3*c^2*(4*r^2+7*r*s+4*s^2), "conic discriminant sign");
  [a,b,c,D]
};

{
for(i=1,2,
  my(rs=[[19805644,1],[31567116,-1]][i], l=conic(rs[1],rs[2]), p=19, v=valuation(l[4],p));
  must(v==6 && sign(l[4])==2*i-3, "conic witnesses");
  must(apply(Q->depth(Q,p,v),marks(l[1],l[2],l[3]))==[1,1,1], "common depth");
  print("conic ",l[1..3],": sign(D)=",sign(l[4]),", v_19(D)=6, relation multiplier 1");
);

for(i=1,24,
  my(a=100+i, b=1, c=a+b, D=relation(a,b,c,2));
  must(D==a^2*b^2*(9*c^2-4*a*b), "sum-line discriminant");
  conic(100+i,1);
);

\\ Fresh positive D>0 witness with a+b=c and common depth 1 at 17.
my(p=17, a=0, v, b=1, c, D);
for(j=1,6,
  for(k=0,p-1,
    my(t=a+k*p^(j-1));
    if((9*t^2+14*t+9)%p^j==0 && t%p!=0 && (t+1)%p!=0, a=t; break);
  );
);
if(valuation(9*a^2+14*a+9,p)>6,a+=p^6);
c=a+b; D=relation(a,b,c,2); v=valuation(D,p);
must(v==6 && apply(Q->depth(Q,p,v),marks(a,b,c))==[1,1,1], "sum-line common depth");
print("sum line ",[a,b,c],": sign(D)=1, v_17(D)=6, relation multiplier 2");

\\ Exact checks of the general chord and doubling formulas on generic-symbolic inputs.
my(A='u, B='v, C=A+B, D=disc(A,B,C), P=marks(A,B,C));
my(L=-2*(A^2+A*B+B^2)/C, M=2*A*B/C);
my(X=L^2-P[1][1]-P[2][1], Y=L*(P[1][1]-X)-P[1][2]);
must(X==M^2-2*P[3][1] && Y==M*(P[3][1]-X)-P[3][2], "sum-line rational-function identity");

\\ New one-pole and mixed rational type-1 inputs. The m=p^2 case
\\ is deliberately beyond the range where the shallow summand wins.
for(i=1,2,
  my(l=[[2+11^3,2,11^2],[cuberootmod((1+7^3)^2+7^9,7,10,1),1,49]][i], p=[11,7][i], a=l[1], b=l[2], c=l[3]);
  my(D=disc(a,b,c), E=curve(D), P=marks(a,b,c), v=valuation(D,p), S=elladd(E,P[1],P[2]));
  my(dep=apply(Q->depth(Q,p,v),P), k=vecmin(dep), x=dep[3]-k);
  must(v%6==0 && x>0 && dep==[k,k,k+x] && (a-b)%p==0, "type-1 input");
  must(depth(S,p,v)>=k+3*x, "deep sum");
  for(j=0,2*x-1, must(depth(elladd(E,S,ellmul(E,P[3],p^j)),p,v)==k+x+j,"exact shallow range"));
  print("type 1 at ",p,": depths ",dep,", sum depth ",depth(S,p,v));
);
my(q=13, aa=cuberootmod((1+q^3)^2+q^9,q,10,3), bb=1, cc=q^2);
my(DD=disc(aa,bb,cc), EE=curve(DD), PP=marks(aa,bb,cc), VV=valuation(DD,q));
my(ww=select(t->valuation(t*aa-1,q)>0,polrootspadic('w^2+'w+1,q,32))[1]);
my(SS=elladd(EE,PP[1],[ww*PP[2][1],PP[2][2]]));
must(VV==12 && depth(SS,q,VV)==4 && depth(PP[3],q,VV)==2, "mixed omega depths");
must(depth(elladd(EE,SS,PP[3]),q,VV)==2, "mixed omega unit coefficient");
print("type omega at ",q,": minimum depth 1, excess 1, sum depth 4");

\\ Same single-pole grid depth with different raw root valuations over Q_31.
for(gap=1,2,
  my(p=31, h=p^3, rows=[1,0,h*(-2+p^(3*gap))], cols=[1+p,0,h]);
  my(grid=matrix(3,3,i,j,h+rows[i]+cols[j]));
  my(cubed=[grid[1,3]*grid[3,1],grid[1,2]*grid[2,1],grid[2,3]*grid[3,2]]);
  my(D=(cubed[1]-cubed[2]-cubed[3])^2-4*cubed[2]*cubed[3]);
  must(#Set(concat(Vec(grid)))==9 && valuation(D,p)==6, "local grid and discriminant");
  my(s=matrix(3,3,i,j,valuation(grid[i,j],p)/3));
  for(i=1,3, for(j=1,3,
    must(denominator(s[i,j])==1 && Mod(grid[i,j]/p^(3*s[i,j]),p)^10==1, "local cube");
    my(arms=sum(k=1,3,if(k==j,0,s[i,k]))+sum(k=1,3,if(k==i,0,s[k,j])));
    must(max(0,1-arms/2)==(i==1 && j==1), "single-pole depth");
  ));
  must(s[3,3]==1+gap, "distinct root valuations");
  print("single-pole grid at 31, raw root valuations ",s);
);

default(realprecision,45);
my(classes=[[68,[-8,24],[16,72],0.39], [181,[12,68],[220/9,3572/27],2.18],+  [199,[249/4,3955/8],[2041/225,211589/3375],4.31]]);
for(i=1,#classes,
  my(l=classes[i], E=curve(l[1]), A=l[2], B=l[3], u=ellheight(E,A)/2, v=ellheight(E,B)/2);
  my(ip=(ellheight(E,elladd(E,A,B))/2-u-v)/2, reg=u*v-ip^2, h0=72^2*l[4]);
  must(elltors(E)[1]==1 && reg>0, "numerical regulator replay and rational torsion");
  print("d=",l[1],", Reg~",precision(reg,12),", log bound at h0~",precision(log(16*h0^2/reg),8));
);
print("PASS");
}
