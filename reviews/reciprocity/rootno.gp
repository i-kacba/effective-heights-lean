\\ Root numbers along the CRT packet construction (tropical report, section 1).
\\ Fixed support S = {7, 13}, fixed type profile, b = 1, c = 91, prime a in the
\\ prescribed classes.  Prints the root number of y^2 = x^3 + 16 D for the
\\ first primes a of each profile.  Run: nice -n 19 gp -q reviews/reciprocity/rootno.gp
dline(a,b,c) = (a^3-b^3-c^3)^2-4*b^3*c^3;
ptype(a,p) = my(r=Mod(a,p)); if(r^3!=1, 0, if(r==1, 1, 2));
{
  my(S=[7,13], c=91);
  forvec(lab=[[1,2],[1,2]],
    my(res=Mod(1,6));
    for(i=1,2, my(p=S[i], r=if(lab[i]==1,1,lift(znprimroot(p)^((p-1)/3))));
      if((r^3-1)%p^2==0, r+=p); res=chinese(res,Mod(r,p^2)));
    my(step=6*c^2, a=lift(res)+step*(1+(c^3\step)), out=List(), n=0);
    while(n<8, if(isprime(a),
        my(D=dline(a,1,c));
        if(ptype(a,7)!=lab[1] || ptype(a,13)!=lab[2], error("type"));
        listput(out, ellrootno(ellinit([0,0,0,0,16*D]))); n++);
      a+=step);
    print("profile ", lab, " (1 = type 1, 2 = type omega): root numbers ", Vec(out)));
}
