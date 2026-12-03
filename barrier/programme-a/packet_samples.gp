\\ One independent rank witness per positive packet family.
sample(a, b, c, word, order) = {
  my(A=a^3, B=b^3, C=c^3, D=(A-B-C)^2-4*B*C);
  my(P=[[4*b*c,4*(A-B-C)],[4*a*c,4*(B-A-C)],[4*a*b,4*(C-A-B)]]);
  my(E=ellinit([0,0,0,0,16*D]), total=[0]);
  for(i=1,3,total=elladd(E,total,ellmul(E,P[i],word[i])));
  if(ellmul(E,total,order)!=[0] || (order==3 && (total==[0] || total[1]!=0)), error("wrong target"));
  for(i=1,3,if(ellmul(E,P[i],6)==[0],error("unexpected torsion mark")));
  my(rows=List(), primes=List());
  forprime(p=11,4000,
    if(p%3!=2 || (p+1)%5 || D%p==0, next);
    my(F=ellinit([0,0,0,0,Mod(16*D,p)]));
    my(V=apply(Q->ellmul(F,Q,(p+1)/5),P));
    my(first=select(i->V[i]!=[0],[1,2,3]));
    if(!#first,next);
    my(gen=V[first[1]], tab=vector(5,i,ellmul(F,gen,i-1)));
    my(row=vector(3,i,select(j->V[i]==tab[j],[1..5])[1]-1));
    my(trial=concat(Vec(rows),[row]));
    if(matrank(matrix(#trial,3,i,j,Mod(trial[i][j],5)))>#rows,
      listput(rows,row); listput(primes,p));
    if(#rows==2,break);
  );
  if(#rows!=2,error("missing second rank witness"));
  \\ A good p = 2 mod 3 and p+1 prime to 5 excludes 5-torsion.
  my(p0=0);
  forprime(p=5,1000,if(p%3==2 && (p+1)%5 && D%p,p0=p;break));
  if(!p0,error("missing torsion certificate"));
  print([a,b,c]," ",word," ",order," ",p0," ",Vec(primes)," ",Vec(rows));
};

sample(3,6,7,[1,1,-1],1);
sample(10,6,7,[2,0,-1],1);
sample(3,1,2,[-2,1,1],1);
sample(3,5,7,[2,2,-1],1);
sample(9,4,7,[1,0,-1],3);
sample(366183614348580,2232736001811420,2384717461277761,[1,1,0],3);
quit;
