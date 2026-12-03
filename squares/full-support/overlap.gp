\\ Find simultaneous poles in a torsion chart on each triangle profile.
default(nbthreads,1);
default(factor_proven,1);
sqmod(z,p)= kronecker(lift(z),p) >= 0;
okcell(x,d,p)= sqmod(x,p) && sqmod(x-d,p) && sqmod(x+d,p);
odd_torsion(d,p) = {
  my(psi3=3*x^4-6*d^2*x^2-d^4);
  my(psi5=32*(x^3-d^2*x)^2*(x^6-5*d^2*x^4-5*d^4*x^2+d^6)-psi3^3);
  [polrootsmod(psi3,p),polrootsmod(psi5,p)]
};
ord_coordinates(x,d,p)= {
  my(y=lift(sqrt(Mod(x^3-d^2*x,p))));
  [x,min(y,p-y)]
};
find_triangle(a,b) = {
  my(F=3*x^4-6*x^2-1, G=32*(x^3-x)^2*(x^6-5*x^4-5*x^2+1)-F^3);
  my(A=if(a==3,F,G), B=if(b==3,F,G));
  my(q0=factor(polresultant(A,subst(B,x,2*x)))[,1]);
  my(q1=factor(polresultant(A,subst(B,x,2*x-1)))[,1]);
  my(primes=Set(concat(Vec(q0),Vec(q1))));
  for(iq=1,#primes,
    my(p=primes[iq]);
    if(p<=5,next);
    for(j=0,1,
      my(d=1);
      if(j, while(kronecker(d,p)==1, d++));
      my(L=odd_torsion(d,p), centers=if(a==3,L[1],L[2]), ends=if(b==3,L[1],L[2]));
      for(i=1,#centers,
        my(m=lift(centers[i]));
        if(!okcell(m,d,p), next);
        for(k=1,#ends,
          my(t=lift(ends[k]), w=(2*m-t)%p);
          if(!(w==0 || w==d || w==(p-d)%p), next);
          if(w==m || !okcell(w,d,p) || !okcell(t,d,p), next);
          my(P=[ord_coordinates(w,d,p),ord_coordinates(m,d,p),ord_coordinates(t,d,p)]);
          my(E=ellinit([0,0,0,-d^2,0],p));
          if(ellmul(E,P[1],2)!=[0] || ellmul(E,P[2],a)!=[0] || ellmul(E,P[3],b)!=[0], error("invalid torsion"));
          if((a*P[3][2]+2*b*P[2][2])%p==0, next);
          print([p,d,[2,a,b],P]);
          return;
        );
      );
    );
  );
  print(["none",[2,a,b],primes]);
};
find_triangle(3,5);
find_triangle(5,3);
quit
