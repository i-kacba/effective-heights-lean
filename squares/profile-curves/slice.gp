\\ The two elliptic quotients on the fixed E_4896 slice, with exact rank intervals.
default(nbthreads,1);
m=145^2; D=4896; aa=(m-D)^2; bb=m^2; cc=(m+D)^2;
makeE(f)=ellminimalmodel(ellinit([0,polcoef(f,2),0,polcoef(f,1),polcoef(f,0)]));
E1=makeE((x+aa)*(x+bb)*(x+cc));
E2=makeE((x-aa*bb)*(x-aa*cc)*(x-bb*cc));
for(i=1,2,E=if(i==1,E1,E2);r=ellrank(E);print(i," model ",E[1..5]," rank ",r[1..2]," generators found ",r[4]," torsion ",elltors(E)));
\\ Independent lower bound modulo 2 on the first minimal model. The first
\\ three columns are rational points; the last two are independent torsion.
rt=[-371297,27744,343553];
xs=[-288065,-17964512/81,1027422897/49,rt[1],rt[2]];
ys=[128850072,105871809160/729,32927635899600/343,0,0];
if(!prod(i=1,5,ellisoncurve(E1,[xs[i],ys[i]])),error("point off curve"));
kval(x,i)=if(x!=rt[i],x-rt[i],prod(j=1,3,if(j==i,1,rt[i]-rt[j])));
for(mask=1,31,if(prod(i=1,2,issquare(prod(j=1,5,if(bittest(mask,j-1),kval(xs[j],i),1)))),error("2-descent dependence")));
if(ellrank(E1)[2]!=3,error("2-descent upper bound"));
print("First quotient: five independent classes mod two, two from torsion; rank exactly three.");


