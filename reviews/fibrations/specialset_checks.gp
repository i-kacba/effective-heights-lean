\\ Referee's independent checks for exotic/generic/SPECIAL-SET.md (written from the definitions).
\\ Run from the repository root: nice -n 19 gp -fq reviews/fibrations/specialset_checks.gp < /dev/null
default(nbthreads,1);
chk(c,msg)=if(!c,error(msg));
\\ value parameters (P1,P2,P3,Q1,Q2,Q3); cell form M_ij = P_i - Q_j as a row vector
cell(i,j)=vector(6,k,(k==i)-(k==3+j));
CELLS=concat(vector(3,i,vector(3,j,[i,j])));
FORMS=apply(c->cell(c[1],c[2]),CELLS);
\\ relation space among the nine cell forms (flows on K_{3,3}): 4-dimensional
REL=matker(Mat(apply(v->v~,FORMS)));
chk(#REL==4, "relation space");

\\ ---------------------------------------------------------------- A. singular locus and flats
\\ all set partitions of the six vertices (restricted growth strings)
setparts(n)={my(out=List()); forvec(v=vector(n,i,[0,i-1]), my(ok=1); for(i=2,n, if(v[i]>vecmax(v[1..i-1])+1, ok=0)); if(ok && v[1]==0, listput(out,v))); Vec(out)};
{
  my(parts=setparts(6), flats=Map(), cnt=0, mism=0);
  foreach(parts,b,
    if(vecmax(b)==0, next);                                   \\ all equal: the zero vector
    my(Z=select(k->b[CELLS[k][1]]==b[3+CELLS[k][2]],[1..9]));
    if(!#Z, next);
    \\ Jacobian criterion: a nonzero relation supported on the zero cells
    my(off=setminus([1..9],Z), jac=if(#off, matrank(vecextract(REL,off,[1..4]))<4, 1));
    my(rect=0); forvec(v=[[1,3],[1,3],[1,3],[1,3]], if(v[1]<v[2] && v[3]<v[4],
      if(#setintersect(Set(Z),Set([3*(v[1]-1)+v[3],3*(v[1]-1)+v[4],3*(v[2]-1)+v[3],3*(v[2]-1)+v[4]]))==4, rect=1)));
    mism+=(jac!=rect);
    my(r=matrank(Mat(apply(k->FORMS[k]~,Z))));
    if(!mapisdefined(flats,Z), mapput(flats,Z,[r,#Z,rect])));
  chk(mism==0, "Jacobian criterion differs from the rectangle criterion");
  my(L=Mat(flats)[,2], tab=Map());
  foreach(L,x, my(key=[x[1],x[2],x[3]]); mapput(tab,key,if(mapisdefined(tab,key),mapget(tab,key),0)+1));
  print("A. flats of the K_{3,3} arrangement by [codim r, cells m, contains a zero rectangle]: ",Mat(tab));
  \\ singular strata: rectangle lines (r=3,m=4) and K_{2,3} points (r=4,m=6)
  chk(mapget(tab,[3,4,1])==9 && mapget(tab,[4,6,1])==6, "nine rectangle lines and six block points");
  \\ discrepancies 3r - 2m - 1 over the blown-up flats (r >= 2)
  my(disc=vecsort(Set(apply(x->[3*x[1]-2*x[2]-1,x[1],x[2]],select(x->x[1]>=2,L)))));
  print("A. discrepancies [3r-2m-1, r, m]: ",disc);
  chk(#select(x->x[1]<0,disc)==1 && select(x->x[1]<0,disc)[1]==[-1,4,6], "negative discrepancy only at (4,6)");
  print("A. Jacobian rank deficiency <=> zero rectangle: checked on all ",#parts-1," equality patterns");
}

\\ ---------------------------------------------------------------- B. opposite- and adjacent-equality hyperplanes
\\ restricted arrangement on a hyperplane of value space; returns flats [r, m] in its P^3
arrangement(h)={
  my(B=matker(Mat(h)), F=apply(v->v*B,FORMS), dist=List());
  foreach(F,v, if(!#select(w->matrank(Mat([v~,w~]))<2,Vec(dist)), listput(dist,v)));
  my(D=Vec(dist), n=#D, flats=Map());
  forsubset(n,S, if(#S, my(M=Mat(apply(k->D[k]~,Vec(S))), r=matrank(M));
    my(cl=select(k->matrank(matconcat([M,D[k]~]))==r,[1..n]));
    if(r<=3, mapput(flats,cl,[r,#cl]))));
  [n, Mat(flats)[,2]];
};
{
  my(h=cell(1,1)-cell(2,2), A=arrangement(h), n=A[1], fl=A[2]);
  chk(n==8, "eight distinct branch planes");
  my(lines=select(x->x[1]==2,fl), pts=select(x->x[1]==3,fl));
  print("B. M11 = M22: ",n," distinct planes; max cells on a line ",vecmax(apply(x->x[2],lines)),", at a point ",vecmax(apply(x->x[2],pts)));
  chk(vecmax(apply(x->x[2],lines))<=3 && vecmax(apply(x->x[2],pts))<=5, "multiplicities");
  my(c=2/15); chk(vecmin(apply(x->c*x[2]+x[1]-(2*x[2]+1)/3, select(x->x[1]>=2,fl)))>=0, "c = 2/15 admissible");
  print("B. residual hyperplane coefficient 2n/3 - d - 1 - c n = ",2*n/3-3-1-c*n);
  chk(2*n/3-4-c*n==4/15, "residual 4/15");
  \\ adjacent equality P1 = P2: six distinct planes (the 2x3 root threefold)
  my(A2=arrangement([1,-1,0,0,0,0]));
  print("B. P1 = P2: ",A2[1]," distinct planes; flats [r,m]: ",Set(A2[2]));
  chk(A2[1]==6, "six planes");
}

\\ ---------------------------------------------------------------- C. the residual single-centre type
{
  my(A1='A1,B1='B1,C1='C1,D1='D1, v=[A1,B1,C1,D1], R=[[A1,B1,C1],[9*A1-B1,8*A1,C1+8*A1-B1],[D1,D1+B1-A1,C1+D1-A1]]);
  \\ additive structure: row differences constant along each row
  my(d2=R[2]-R[1], d3=R[3]-R[1]); chk(d2[1]==d2[2] && d2[2]==d2[3] && d3[1]==d3[2] && d3[2]==d3[3], "not additive");
  chk(R[2][2]==8*R[1][1], "coincidence M22 = 8 M11");
  my(F=concat(R), co=apply(f->vector(4,k,polcoef(f,1,v[k])),F), dist=List());
  foreach(co,w, if(!#select(u->matrank(Mat([w~,u~]))<2,Vec(dist)), listput(dist,w)));
  my(D=Vec(dist), trip=List(), quad=0);
  forsubset([#D,3],S, if(matrank(Mat(apply(k->D[k]~,Vec(S))))<3, listput(trip,Vec(S))));
  forsubset([#D,4],S, if(matrank(Mat(apply(k->D[k]~,Vec(S))))<3, quad++));
  print("C. distinct forms ",#D,", dependent triples ",#trip," (",apply(t->apply(k->D[k],t),Vec(trip)),"), dependent quadruples ",quad);
  chk(#D==8 && #trip==1 && quad==0, "residual type");
  my(pt=[1,3,15,24], val=apply(f->substvec(f,v,pt),F));
  chk(vecmin(val)>0 && #Set(val)==9, "physical point"); print("C. values at (1,3,15,24): ",val);
  \\ random rational planes through that point inside the hyperplane keep exactly one triple and 8 lines
  my(ok=0); setrand(5);
  for(t=1,30, my(w1=vector(4,k,random(41)-20), w2=vector(4,k,random(41)-20), Bm=Mat([pt~,w1~,w2~]));
    if(matrank(Bm)<3, next);
    my(Fr=apply(w->w*Bm,D), tr=0, q4=0, coinc=0);
    forsubset([8,2],S, if(matrank(Mat([Fr[S[1]]~,Fr[S[2]]~]))<2, coinc++));
    forsubset([8,3],S, if(matrank(Mat(apply(k->Fr[k]~,Vec(S))))<3, tr++));
    forsubset([8,4],S, if(matrank(Mat(apply(k->Fr[k]~,Vec(S))))<3, q4++));
    if(!coinc && tr==1 && !q4, ok++));
  print("C. random rational planes through the point with 8 lines, one triple, no fourfold point: ",ok," of 30");
}

\\ ---------------------------------------------------------------- D. real points of D = 0 in the chamber
Dval(P,Q)={my(z=varlower("zz"), F=prod(j=1,3,z-Q[j])-prod(i=1,3,z-P[i])); poldisc(F,z)};
{
  my(s='s, Dq=Dval([s,s+1,s+3],[0,10,100]));
  print("D. D(s) for Q=(0,10,100), P=(s,s+1,s+3): ",Dq);
  chk(subst(Dq,s,101)>0 && pollead(Dq)==-3 && poldegree(Dq)==4, "D example");
  my(rts=select(r->r>101, real(polroots(Dq)))); print("D. real roots s > 101: ",rts);
  chk(#rts>=1, "no sign change");
  \\ D = e2^2 - 4 J e3 with J = sum P - sum Q, e_k = e_k(P) - e_k(Q); invariant under translation
  my(P=[p1,p2,p3], Q=[q1,q2,q3]);
  my(E2=(p1*p2+p1*p3+p2*p3)-(q1*q2+q1*q3+q2*q3), E3=p1*p2*p3-q1*q2*q3, J=vecsum(P)-vecsum(Q));
  chk(Dval(P,Q)==E2^2-4*J*E3, "discriminant formula");
  chk(Dval(P+[t,t,t],Q+[t,t,t])==Dval(P,Q), "translation invariance");
  print("D. D = e2^2 - 4 J e3 verified symbolically; degree ",poldegree(Dval(P,Q),p1)," in p1");
}

\\ ---------------------------------------------------------------- E. the elliptic example off the chamber
{
  my(T='T, U='U, H='H); my(om=varlower("om"), w=Mod(om,om^2+om+1), b=[T,w*T,U]);
  my(M=vector(9,k,my(i=(k-1)\3, j=(k-1)%3+1); w^i*H+b[j]));
  my(co=apply(f->[polcoef(f,1,T),polcoef(f,1,U),polcoef(f,1,H)],M), dist=List());
  foreach(co,v, if(!#select(u->matrank(Mat([v~,u~]))<2,Vec(dist)), listput(dist,v)));
  chk(matrank(Mat(apply(v->v~,co)))==3, "span");
  print("E. distinct zero lines among the nine forms: ",#dist);
  chk(#dist==6, "six lines");
  \\ each zero line is a flex tangent of T^3+U^3+H^3: the restriction is a constant times a cube
  my(fl=0); foreach(Vec(dist),v, chk(v[3]!=0, "H coefficient");
    my(g=substvec(T^3+U^3+H^3,[H,U],[-(v[1]*T+v[2])/v[3],1]));
    if(poldegree(g,T)==0 || (poldegree(g,T)==3 && poldegree(gcd(g,deriv(deriv(g,T),T)),T)>=1), fl++));
  print("E. lines whose restriction of the Fermat cubic is a constant times a cube (flex tangents): ",fl);
  chk(fl==6, "flex tangents");
  \\ discriminant at H=1, T=0, U=-1: P_i = w^i H, Q_j = -b_j
  my(Pv=vector(3,i,w^(i-1)*1), Qv=-[0,0,-1], dd=Dval(Pv,Qv));
  print("E. value discriminant at (H,T,U)=(1,0,-1): ",lift(dd));
  chk(lift(dd)==4, "discriminant 4");
}
