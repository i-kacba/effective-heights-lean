\\ Referee's group-law-free check of two rows of the author's 3-adic logarithm matrix.
\\ (1,64) and (4,-23183) lie in one residue disc mod 3, and 2[(1,64)-(4,-23183)] = D_1 + D_4
\\ in J(Q) (P + iota P is the hyperelliptic class), so
\\        n*log(D_1) + n*log(D_4) = 2n * (tiny integral from (4,-23183) to (1,64)),
\\ with n = #J(F_3) counted here from scratch.  Run: gp -q part2_tinycheck.gp < /dev/null
default(nbthreads,1);
check(b,msg)=if(!b,error(msg));
A=(5*x^2-2*x+1)*(x^4-12*x^3-26*x^2+52*x+1); B=(x^2-2*x+5)*(x^4+52*x^3-26*x^2-12*x+1);
f=2*B^2-A^2;
check(subst(f,x,1)==64^2 && subst(f,x,4)==23183^2 && subst(f,x,0)==49 && subst(f,x,-1)==512^2,"points");
\\ good reduction at 3: discriminant prime to 3 and leading coefficient a unit
check(poldisc(f)%3!=0 && pollead(f)%3!=0,"good reduction at 3");

\\ ---------- #J(F_3) from point counts over F_{3^k}, k=1..5 (own loop over field elements) ----------
cnt(k)={my(q=3^k,a=ffgen(3^k,'a),N=0,lc=pollead(f)*a^0);
  \\ affine points
  forvec(c=vector(k,i,[0,2]), my(z=sum(i=1,k,c[i]*a^(i-1))+0*a, v=subst(f,x,z));
     N+=if(v==0,1,if(issquare(v),2,0)));
  \\ two points at infinity iff leading coefficient is a square (even degree)
  N+if(issquare(lc),2,0)};
Nk=vector(5,k,cnt(k));
ak=vector(5,k,3^k+1-Nk[k]);
\\ L-polynomial 1 + c1 u + ... from power sums ak via Newton, then functional equation
c=vector(6); c[1]=1;
for(k=1,5, c[k+1]=-sum(i=1,k,c[k+1-i]*ak[i])/k);
Lp=sum(i=0,5,c[i+1]*u^i)+sum(j=1,5,3^j*c[6-j]*u^(5+j));
n=subst(Lp,u,1);
print("point counts N_k = ",Nk,";  #J(F_3) = L(1) = ",n);
check(n==1564,"#J(F_3)");
check(Lp==polrecip(hyperellcharpoly(f*Mod(1,3)))||subst(polrecip(Lp),u,x)==hyperellcharpoly(f*Mod(1,3)),"agrees with PARI");

\\ ---------- tiny integral on the disc T = 1 mod 3, Y = 1 mod 3 ----------
\\ Y(1+tau) = 64*sqrt(f(1+tau)/64^2) with the branch Y = 64 at tau = 0.
prec=40; default(seriesprecision,prec);
ft=subst(f,x,1+t)/64^2;                      \\ 1 + O(t), 3-integral coefficients? checked below
check(polcoef(ft,0)==1,"normalised");
invY=(ft+O(t^prec))^(-1/2)/64;
\\ coefficients are 3-integral
check(vecmin(apply(z->valuation(z,3),Vec(invY)))>=0,"3-integral expansion");
\\ the branch passes through (4,-23183): evaluate Y at tau = 3
Yat3=64*((ft+O(t^prec))^(1/2));
Y3=subst(truncate(Yat3),t,3+O(3^30));
check(Y3==-23183+O(3^25),"same residue disc, Y(4) = -23183 on this branch");
\\ log of c1 = (1,64) - (4,-23183): integral from T=4 to T=1 of T^j dT / Y
logc=vector(5,j,my(g=intformal((1+t)^(j-1)*invY,t)); -subst(truncate(g),t,3+O(3^30)));
print("valuations of the tiny integrals: ",apply(z->valuation(z,3),logc));
row=apply(z->(2*n*z/3),logc);
print("2n*log(c1)/3 mod 27 = ",apply(z->lift(Mod(z,27)),row));
\\ author's matrix rows for D_1 and D_4 (logs of n*D_t divided by 3, mod 9)
r1=[7,3,8,2,2]; r4=[0,1,5,5,2];
print("author's row(D_1)+row(D_4) mod 9 = ",(r1+r4)%9);
check(apply(z->lift(Mod(z,9)),row)==(r1+r4)%9,"tiny-integral check of the author's rows FAILS");
print("tiny-integral check of rows D_1 + D_4 of the author's matrix: agrees mod 9");
print("2n*log(c1) mod 3^10 = ",apply(z->lift(Mod(2*n*z,3^10)),logc));
