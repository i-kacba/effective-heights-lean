\\ Independent referee checks (PARI/GP).  Run from the repository root:
\\   nice -n 19 gp -q reviews/reciprocity/indep.gp
\\ Phases are decided here from the group law (contacts of Z_i + s[zeta]Z_j),
\\ not from the arm-product congruence used by the reports' own scripts.

K  = nfinit(y^2+y+1);
w  = Mod(y, y^2+y+1);
ok(b, msg) = if(!b, error(msg));
pos(n) = [(n-1)\3+1, (n-1)%3+1];
rook(i,j) = my(a=pos(i), b=pos(j)); i!=j && (a[1]==b[1] || a[2]==b[2]);
nrm(z) = if(type(z)=="t_POLMOD", norm(z), z);
val(z, pr) = if(z==0, +oo, idealval(K, z, pr));

\\ D from the elementary symmetric functions of the potentials (SPEC section 1).
discr(M) = {
  my(P=vector(3,i,M[i,1]), Q=vector(3,j,M[1,1]-M[1,j]));
  for(i=1,3, for(j=1,3, ok(M[i,j]==P[i]-Q[j], "additivity")));
  my(e1=v->vecsum(v), e2=v->v[1]*v[2]+v[1]*v[3]+v[2]*v[3], e3=v->v[1]*v[2]*v[3]);
  my(s1=e1(P)-e1(Q), s2=e2(P)-e2(Q), s3=e3(P)-e3(Q));
  s2^2-4*s1*s3;
};

\\ Marks Z_k = (4u_k, 4L_k) from the roots C (3x3), SPEC section 1.
marks(C) = {
  my(M=matrix(3,3,i,j,C[i,j]^3), D=discr(M), s1, Z=vector(9));
  s1 = vecsum(vector(3,i,M[i,1])) - vecsum(vector(3,j,M[1,1]-M[1,j]));
  for(n=1,9,
    my(a=pos(n), i=a[1], j=a[2], u=1, Br=1, Bc=1);
    for(k=1,3, if(k!=j, u*=C[i,k]; Br*=M[i,k]));
    for(k=1,3, if(k!=i, u*=C[k,j]; Bc*=M[k,j]));
    Z[n] = [4*u, 4*(Br+Bc-s1*M[i,j])];
    ok(Z[n][2]^2 == Z[n][1]^3+16*D, "mark not on E_D"));
  [D, Z];
};

\\ Affine chord addition on y^2 = x^3 + k (own formula, no ellinit).
add(P, Q) = {
  if(P[1]==Q[1], error("collision: equal abscissae"));
  my(l=(Q[2]-P[2])/(Q[1]-P[1]), x3=l^2-P[1]-Q[1]);
  [x3, -(P[2]+l*(x3-P[1]))];
};
cm(z, P) = [z*P[1], P[2]];
depth(x, D, pr) = max(0, val(16*D, pr) - 3*val(x, pr))/6;
den(z) = my(f=lift(z)); denominator(content(f));

\\ All (place above p>=5, pair) incidences with unequal contacts; returns
\\ [number active, number with nontrivial preferred phase].
phasecount(C) = {
  my(g=marks(C), D=g[1], Z=g[2], act=0, nontriv=0, rec=List());
  for(i=1,9, for(j=i+1,9,
    my(s=if(rook(i,j),-1,1), R=vector(3), ps=Set());
    for(k=0,2, my(Q=cm(w^k, Z[j])); if(s<0, Q=[Q[1],-Q[2]]); R[k+1]=add(Z[i], Q));
    ps = Set(concat(Vec(factor(abs(nrm(D)))[,1]),
                    concat(vector(3,k,Vec(factor(den(R[k][1]))[,1])))));
    foreach(ps, p, if(p>=5, foreach(idealprimedec(K,p), pr,
      my(d=vector(3,k,depth(R[k][1],D,pr)), mx=vecmax(d));
      if(#Set(d)>1,
        my(arg=select(k->d[k]==mx,[1..3]));
        ok(#arg==1, "preferred phase not unique");
        act++; if(arg[1]!=1, nontriv++);
        listput(rec,[p,i,j,arg[1]-1]));
    )));
  ));
  [act, nontriv];
};

quartic(t) = {
  my(Y=vector(3,j,w^(j-1)*t^2-w^(1-j)));
  matrix(3,3,i,j, if(i==1, Y[j]^2+2*t^2, if(i==2, t*(t+Y[j]), t*(t-Y[j]))));
};
rephase(C, n) = my(a=pos(n), B=C); B[a[1],a[2]] = w*B[a[1],a[2]]; B;

\\ ---------- 1. the 20 / 61 / 45 example ----------
{
  my(C=quartic(2), M=matrix(3,3,i,j,C[i,j]^3), base, out=vector(10));
  ok(#Set(vector(9,n,M[pos(n)[1],pos(n)[2]]))==9, "cube values not distinct");
  ok(discr(M)!=0, "D = 0");
  \\ cross-check D against the Heron form of the complementary products
  my(a=M[2,3]*M[3,2], b=M[1,3]*M[3,1], c=M[1,2]*M[2,1]);
  ok(discr(M)==a^2+b^2+c^2-2*(a*b+b*c+c*a), "two forms of D disagree");
  base=phasecount(C); out[1]=base[2];
  for(n=1,9, my(B=rephase(C,n));
    ok(matrix(3,3,i,j,B[i,j]^3)==M, "cube values changed");
    out[n+1]=phasecount(B)[2]);
  print("t=2 active incidences (base): ", base[1]);
  print("t=2 nontrivial phases: base, then root n=1..9 times omega: ", out);
  ok(out[1]==20 && out[2]==61 && out[7]==45, "20/61/45 not reproduced");
  print("  -> 20 (base), 61 (C_00), 45 (C_12): reproduced; residues mod 2: ",
        [out[1]%2,out[2]%2,out[7]%2], " mod 3: ", [out[1]%3,out[2]%3,out[7]%3]);
}

\\ ---------- 2. the p = 19 packets ----------
packet(a,b,c) = {
  my(D=(a^3-b^3-c^3)^2-4*b^3*c^3);
  my(Z=[[4*b*c,4*(a^3-b^3-c^3)],[4*a*c,4*(b^3-a^3-c^3)],[4*a*b,4*(c^3-a^3-b^3)]]);
  foreach(Z,P, ok(P[2]^2==P[1]^3+16*D, "packet mark off curve"));
  [D, Z];
};
{
  foreach([20,7], a,
    my(g=packet(a,1,19), D=g[1], Z=g[2]);
    foreach(idealprimedec(K,19), pr,
      my(dep=vector(3,i,depth(Z[i][1],D,pr)), H=matrix(3,3), Hn=matrix(3,3));
      for(i=1,3, H[i,i]=dep[i]; Hn[i,i]=dep[i]);
      for(i=1,3, for(j=i+1,3,
        my(d=vector(3,k,depth(add(Z[i],cm(w^(k-1),Z[j]))[1],D,pr)));
        H[i,j]=H[j,i]=(2*d[1]-d[2]-d[3])/6;           \\ half of (1/3)(2d1-dw-dw2)
        Hn[i,j]=Hn[j,i]=(d[1]-dep[i]-dep[j])/2));     \\ naive local split
      print("a=",a," place ",pr.gen," depths ",dep," cubic char of a mod 19: ",
            Mod(a,19)^6, "  H_19 = ", H, "  minor12 = ", matdet(H[1..2,1..2]),
            "  naive minor12 = ", matdet(Hn[1..2,1..2]));
    ));
}
