\\ Referee replay for Programme B, Part III (PARI/GP 2.17).
\\ Run from the repository root:  nice -n 19 gp -fq reviews/programme-b/part3_checks.gp < /dev/null
\\ Independent of gap_floor.py and gap_sectors.py: own candidate enumeration, own curves and points,
\\ heights from ellheight on non-minimal models. hhat ~ h(x)/2, i.e. half of PARI's ellheight.
default(nbthreads,1); default(realprecision,50);
fails = 0;
chk(name, c) = if(c, print("PASS ", name), fails++; print("FAIL ", name));
hh(E,P) = ellheight(E,P)/2;
hp(E,P,Q) = ellheight(E,P,Q)/2;
cubefree(g) = my(f=factor(g)); prod(i=1,#f~, f[i,1]^(f[i,2]%3));
Mu(u) = max(0.4467, max(u/3-2.080, u/9-0.496));
d2(w) = w/gcd(2,w);

\\ ---------- (A) the two height floors, recomputed from the invariant t ----------
\\ hhat depends only on t = X^3/B; realise each candidate t = a/b on an explicit curve:
\\ positive model (1+t square):  (ab, ab s) on Y^2 = X^3 + a^2 b^4, s^2 = (a+b) b
\\ negative model (-3(1+t) square): (-3ab, 3ab s) on Y^2 = X^3 - 27 a^2 b^4, s^2 = -3 (a+b) b
hfloor(sgn) = {
  my(res = List());
  for(b=1,139, for(a=-139,139,
    if(gcd(a,b)!=1 || a==0 || a==-b || a==8*b || a==-4*b, next);
    my(q = if(sgn>0, (a+b)*b, -3*(a+b)*b), s, E, P);
    if(q<0 || !issquare(q,&s), next);
    if(sgn>0, E=ellinit([0,0,0,0,a^2*b^4]); P=[a*b,a*b*s],
              E=ellinit([0,0,0,0,-27*a^2*b^4]); P=[-3*a*b,3*a*b*s]);
    if(!ellisoncurve(E,P), error("construction"));
    if(ellorder(E,P), listput(res,[a/b,-1]); next);
    listput(res,[a/b,hh(E,P)])));
  Vec(res)
};
ord(v) = vecsort(select(x->x[2]>0, v), 2);
pos = hfloor(1); neg = hfloor(-1); op = ord(pos); on = ord(neg);
{
print("  positive model: ", #pos, " candidates, torsion among them ", #select(x->x[2]<0,pos),
      "; four smallest [t, hhat]: ", vector(4,i,[op[i][1], op[i][2]]));
print("  negative model: ", #neg, " candidates, torsion among them ", #select(x->x[2]<0,neg),
      "; three smallest: ", vector(3,i,[on[i][1], on[i][2]]));
chk("positive model: minimum exactly at t in {-16/25,5/4,80}, value in (0.2965, 0.30), others > 0.30",
    Set(vector(3,i,op[i][1])) == Set([-16/25,5/4,80]) && op[1][2] > 0.2965 && op[3][2] < 0.30 && op[4][2] > 0.30);
chk("negative model: minimum only at t = -28, value in (0.1489, 0.15), others > 0.15",
    on[1][1] == -28 && on[1][2] > 0.1489 && on[1][2] < 0.15 && on[2][2] > 0.15);
}
E20 = ellinit([0,0,0,0,16*20^2]); F7 = ellinit([0,0,0,0,-432*7^2]); E7 = ellinit([0,0,0,0,16*7^2]);
printf("  hhat(20,120) on m=20: %.10f ; hhat(84,756) on F_7: %.10f ; image (-7,-21) on E_7: %.10f\n", hh(E20,[20,120]), hh(F7,[84,756]), hh(E7,[-7,-21]));
chk("reading (1,2): hhat on E_7 equals 3 x hhat on F_7", abs(hh(E7,[-7,-21]) - 3*hh(F7,[84,756])) < 1e-40);

\\ ---------- (B) readings: factor 3, interval (1), floor (2), flex translates ----------
nread = 0; bad = 0; worst1 = [9,9];
{
for(b=2,260, for(a=1,b-1, if(gcd(a,b)!=1, next);
  my(g=b^3-a^3, m=cubefree(g), v=sqrtnint(g/m,3), E=ellinit([0,0,0,0,16*m^2]),
     F=ellinit([0,0,0,0,-432*m^2]), P=[-4*m*a*v/b^2, 4*m*(2*a^3-b^3)/b^3],
     Q=[12*m*v/(b-a), 36*m*(b+a)/(b-a)], T=[0,4*m], h);
  if(m*v^3 != g, error("cube"));
  nread++;
  if(!ellisoncurve(E,P) || !ellisoncurve(F,Q) || ellorder(E,P), bad++; next);
  h = hh(E,P);
  if(abs(h - 3*hh(F,Q)) > 1e-35, bad++);
  if(elladd(E,P,T)[1] != 4*m*v*b/a^2 || ellsub(E,P,T)[1] != 4*a*b/v^2, bad++);
  worst1 = [min(worst1[1], h - (log(b)-0.354)), min(worst1[2], log(b)+0.136 - h)];
  if(h <= Mu(log(m)), bad++)));
print("  ", nread, " primitive readings with b <= 260; min margins in (1): lower ", worst1[1], ", upper ", worst1[2]);
chk("factor 3, flex translates, interval (1) and floor (2) on all readings with b <= 260", bad==0 && worst1[1]>0 && worst1[2]>0);
}

\\ ---------- (C) bound (3) on same-class collections ----------
nset = 0; bad3 = 0; tight = 9; byclass = Map();
{
for(b=2,400, for(a=1,b-1, if(gcd(a,b)!=1, next);
  my(g=b^3-a^3, m=cubefree(g), v=sqrtnint(g/m,3), L);
  if(m > 3000, next);
  L = if(mapisdefined(byclass,m), mapget(byclass,m), []);
  mapput(byclass, m, concat(L, [[a,b,v]]))));
foreach(Mat(byclass)[,1]~, m,
  my(R = mapget(byclass,m), E = ellinit([0,0,0,0,16*m^2]), n = min(#R,3), Ps, G, mu = 10^9, U = 0, W, bound);
  if(n < 2, next);
  R = R[1..n]; nset++;
  Ps = vector(n,i, my(a=R[i][1],b=R[i][2],v=R[i][3]); [-4*m*a*v/b^2, 4*m*(2*a^3-b^3)/b^3]);
  G = matrix(n,n,i,j, hp(E,Ps[i],Ps[j]));
  forvec(c=vector(n,i,[-8,8]), my(q=c*G*c~); if(q>1e-30, mu=min(mu,q)));
  forvec(s=vector(n,i,[1,3]), U = max(U, gcd(vector(n,i, d2(R[i][s[i]])))));
  W = gcd(vector(n,i, d2(R[i][1]*R[i][2]*R[i][3])));
  bound = max(Mu(log(m)), max(log(U)-0.354, (log(W)-0.354)/3));
  tight = min(tight, mu - bound);
  if(mu <= bound, bad3++));
print("  ", nset, " same-class collections (2 or 3 readings, m <= 3000, b <= 400); min margin mu - bound(3): ", tight);
chk("lower bound (3) on every tested same-class collection", bad3==0 && nset>0);
}

\\ ---------- (D) rank bound R(m) <= 6 + 4 omega(m) against ellrank, and m = 2 ----------
badr = 0; nr = 0;
{
for(m=1,150, if(cubefree(m)!=m, next);
  my(E = ellinit([0,0,0,0,16*m^2]), r = ellrank(E));
  nr++; if(r[2] > 6 + 4*omega(m), badr++));
chk(Str("ellrank upper bound <= 6 + 4 omega(m) for all ", nr, " cubefree m <= 150"), badr==0);
}
chk("m = 2: E_2 has rank 0 (no positive readings)", ellrank(ellinit([0,0,0,0,64]))[2] == 0);

\\ ---------- (E) section 3 example and section 5 example ----------
E9 = ellinit([0,0,0,0,-432*81]); P9 = [36,108];
chk("x^3+y^3 = 9z^3 example: on curve, x(2P) = 252, x(4P) = 87948/1369, nontorsion", ellisoncurve(E9,P9) && ellmul(E9,P9,2)[1]==252 && ellmul(E9,P9,4)[1]==87948/1369 && ellorder(E9,P9)==0);
chk("F_7 reading (1,2) is nontorsion", ellorder(F7,[84,756])==0);

print(if(fails, "SOME CHECK FAILED", "ALL PASS"));
quit;
