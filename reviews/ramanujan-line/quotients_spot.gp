\\ Referee spot-check of PART5 section 4 (not needed for the line theorem):
\\ three of the ten elliptic classes (the two of rank one and the one of rank
\\ four), by routes different from the author's certificate where possible:
\\ independence through the canonical height regulator instead of mod-2
\\ characters; reduction orders by repeated addition instead of ellorder.
\\   gp -fq quotients_spot.gp
default(nbthreads,1);
naive_order(E,P)={my(Q=P,n=1);while(Q!=[0],Q=elladd(E,Q,P);n++);n};
cubefree(n)={my(f=factor(abs(n)));prod(i=1,matsize(f)[1],f[i,1]^(f[i,2]%3))};
{
my(V=[-999,0,46657,47385]);
\\ identification of the pair quotient u_a^3 - u_b^3 = n with y^2 = x^3 - 432 n^2
my(X='X,Y='Y,n='n,xx=12*n/(X-Y),yy=36*n*(X+Y)/(X-Y));
if(numerator(yy^2-xx^3+432*n^2)%(X^3-Y^3-n)!=0,error("Fermat identification"));
print("pair quotient: (x,y)=(12n/(X-Y),36n(X+Y)/(X-Y)) maps X^3-Y^3=n to y^2=x^3-432n^2 : ok");
print("cube-free parts of the six differences: ",
      concat(vector(3,i,vector(4-i,j,cubefree(V[i+j]-V[i])))));
my(rows=[[5957,[3108]],[28,[84]],[125615,[21049,26481,301476,703444/25]]]);
foreach(rows,r,
  my(d=r[1],E=ellinit([0,-432*d^2]),pts=apply(x->[x,sqrtint(numerator(x^3-432*d^2))/sqrtint(denominator(x^3-432*d^2))],r[2]));
  if(!vecmin(apply(P->ellisoncurve(E,P),pts)),error("witness not on curve"));
  my(rk=ellrank(E),reg=matdet(ellheightmatrix(E,pts)));
  print("d=",d,": ellrank [lower,upper] = ",rk[1..2],", witnesses ",#pts,
        ", height regulator of the witnesses ",precision(reg,19),", torsion order ",elltors(E)[1]);
  if(rk[2]!=#pts || abs(reg)<1e-9,error("rank spot-check")));
\\ rank-one restrictions at 61 and 211
foreach([[5957,[3108,121212]],[28,[84,504]]],r,
  my(d=r[1],W=r[2]);
  foreach([61,211],p,
    my(Ep=ellinit([0,-432*d^2]*Mod(1,p)),o=naive_order(Ep,W*Mod(1,p)));
    print("d=",d,", p=",p,": #E(F_p)=",ellcard(Ep),", order of the witness = ",o)));
\\ three of the twenty higher factors: recompute irreducibility of Frobenius at
\\ another good prime as well
my(sx(a,b,c)=x^6+2*(a+b-2*c)*x^3+(a-b)^2);
foreach([[-999,0,47385],[0,46657,-999],[46657,47385,0]],t,
  my(f=sx(t[1],t[2],t[3]),good=select(p->poldisc(f)%p && polisirreducible(hyperellcharpoly(Mod(1,p)*f)),primes([5,120])));
  print("sextic z^6+",polcoef(f,3),"z^3+",polcoef(f,0),": primes < 120 with irreducible Frobenius polynomial: ",good));
}
