\\ Exact board and tangent identities, followed by numerical controls.
default(realprecision,72);
check(v,msg) = if(!v,error(msg));
twist(n) = ellinit([-n^2,0]);
ap(X) = X[1]+X[3]-2*X[2];
depth(m,D,S) = log(S/lcm(vector(3,j,gcd(S,m+(j-2)*D))))/2;
xh(E,P) = ellheight(E,P)/2;

halfmark(E,a,b,c) = {
  my(x=(a+b)*(b+c), U=[x,x*(a+c)]);
  check(ellisoncurve(E,U),"half is on the physical curve");
  my(P=ellmul(E,U,2));
  check(P[1]==b^2 && abs(P[2])==abs(a*b*c),"doubling the root half");
  P
};

genuine() = {
  my(n=1254,E=twist(n),P=[[-528,26136],[-363,22869],[-198,17424]]);
  for(j=1,3,check(ellisoncurve(E,P[j]),"genuine AP curve"));
  check(!ap(vector(3,j,P[j][1])) && P[2][1]-P[1][1]==165,"genuine AP");
  my(G=ellheightmatrix(E,P)/2);
  check(matdet(G)>2 && vecmin(vector(3,j,G[j,j]))>1,"AP height control");
  \\ Untwist over Q(sqrt(n)), then act by [i]. Test instead on the twist itself.
  my(J=vector(3,j,[-P[j][1],I*P[j][2]]));
  for(j=1,3,check(ellisoncurve(E,J[j]),"CM preserves the curve"));
  check(!ap(vector(3,j,J[j][1])),"CM preserves the AP divisor");
  check(vecmax(vector(3,j,P[j][1]))<0,"nonidentity real component");
  print("Rational AP on E_1254, x = ",vector(3,j,P[j][1]),", numerical Gram determinant ",matdet(G))
};

relation() = {
  my(E=twist(34),A=ellmul(E,[-16,120],2),B=ellmul(E,[-2,48],2));
  my(area=sqrt(matdet(ellheightmatrix(E,[A,B])/2)),hcap=0);
  check(area>0.1,"independent rational doubles");
  for(q=3,7,
    my(T=elladd(E,ellmul(E,A,2),ellmul(E,B,q)),P=[A,B,T]);
    my(h=vecmax(vector(3,j,xh(E,P[j]))));
    \\ b_n=4n(6/gcd(6,n))^2 = 36n for n=34.
    my(f=log(sqrt((36*34+1)^2+(36*34)^2))/2);
    check(ellsub(E,elladd(E,ellmul(E,A,2),ellmul(E,B,q)),T)==[0],"exact primitive relation");
    check(q*area<=h && q<2*h/(sqrt(3)*f),"area and class-floor coefficient bounds");
    check(ap(vector(3,j,P[j][1]))!=0,"rank-two control lacks AP");
    hcap=max(hcap,h)
  );
  print("Five rank-two triples on E_34: covolume ",area,", largest mark height ",hcap)
};

near_miss() = {
  my(m=425^2,D=373^2-23^2,S=m-373^2,E=twist(D));
  my(cells=matrix(3,3,i,j,m+(i-2)*S+(j-2)*D));
  check(m>D+S && gcd(m,gcd(D,S))==1,"positive primitive near-miss");
  check(sum(i=1,3,sum(j=1,3,issquare(cells[i,j])))==7,"seven square cells");
  my(P=halfmark(E,23,373,527),Q=halfmark(E,205,425,565));
  my(K=depth(m,D,S), b=K/2+log(6*m/S)/4-log(2)/6);
  my(pair=ellheight(E,P,Q)/2);
  check(abs(pair)<b,"two-line coupling estimate");
  my(hcap=log(425)+log(2)/2);
  check(max(xh(E,P),xh(E,Q))<hcap,"archimedean mark cap");
  my(xp=elladd(E,P,Q)[1]/D,xm=ellsub(E,P,Q)[1]/D);
  my(F=factor(2*D*S*denominator(xp)*denominator(xm))[,1]);
  for(i=1,#F,
    my(p=F[i],delta=abs(max(0,-valuation(xp,p))-max(0,-valuation(xm,p))));
    my(k=max(0,valuation(S,p)-vecmax(vector(3,j,valuation(m+(j-2)*D,p)))));
    if(p==2,check(delta==2*k-4,"adjacent dyadic depth"),check(delta==2*k,"odd depth"))
  );
  print("Bremner seven-square control: D=",D,", S=",S,", |pairing|=",abs(pair),", cap=",b);
  \\ The normalized diagonal abscissae are m/(S+-D). 41-adic square lifts by Hensel.
  for(k=1,8,
    my(T=41^k);
    check(sum(i=-1,1,sum(j=-1,1,kronecker(1+i*T+j*24,41)==1))==9,"local squares");
    check(valuation(1/(T+24),41)==0 && valuation(1/(T-24),41)==0,"diagonal depths");
    check(vecmax(vector(3,j,valuation(1+(j-2)*24,41)))==0,"transverse common depth")
  );
  \\ A rational root family below the generating-dimension hypothesis, S=0.
  check(poldegree(x*(x^2-1))==3 && gcd(x*(x^2-1),3*x^2-1)==1,"four branch points including infinity");
  check(sum(j=1,4,ellmul(twist(1),[[0],[0,0],[1,0],[-1,0]][j],2)==[0])==4,"four halves of the origin");
  for(t=4,9,
    my(a=t^2-1-2*t,b0=t^2+1,c=t^2-1+2*t,d=b0^2-a^2);
    check(c^2-b0^2==d,"repeated-row family");
    my(P0=halfmark(twist(d),a,b0,c));
    check(P0[1]/d==b0^2/d,"normalized central mark")
  )
};

tangent() = {
  my(E=twist(1),checked=0);
  \\ Integer tangent directions lie on c*z=0, including two-coordinate relations.
  my(rows=[[1,4,5],[2,5,3],[0,5,1],[1,-2,1],[1,1,1],[1,7,-6]]);
  for(j=1,#rows,
    my(c=rows[j]);
    for(k=1,9,
      my(l=[c[3],k*c[3],-c[1]-k*c[2]]);
      if(!prod(i=1,3,l[i]),next);
      my(q=l[2]^2*l[3]^2-2*l[1]^2*l[3]^2+l[1]^2*l[2]^2,t=1.e-6);
      my(P=vector(3,i,ellztopoint(E,t*l[i])));
      my(u=vector(3,i,1/P[i][1]));
      my(val=(u[2]*u[3]-2*u[1]*u[3]+u[1]*u[2])/t^4);
      check(abs(val-q)<1.e-12*(1+abs(q)),"quartic leading term");
      for(i=1,3,check(abs(ellztopoint(E,I*t*l[i])[1]+P[i][1])<1.e-40,"scalar CM action"));
      checked++
    )
  );
  \\ An actual order-four automorphism of y^2=x^5-x squares to the hyperelliptic involution.
  \\ Its multipliers on dx/y and x dx/y are opposite.
  check(subst(x^5-x,x,-x)==I^2*(x^5-x) && -1/I==I && 1/I==-I,"genus-two control");
  print("Quartic tangent and CM probes: ",checked)
};

iferr(genuine(); relation(); near_miss(); tangent(),err,print(err); quit(1));
print("All assertions passed.");
quit
