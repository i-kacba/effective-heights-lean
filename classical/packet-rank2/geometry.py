"""Generate exact Singular checks from the factor list printed by relations.py.

Usage: python geometry.py [maximum_degree] < factors.txt > equations.sing
       Singular -q equations.sing
"""
from ast import literal_eval
import re
import sys
from sympy import Poly, symbols

sys.setrecursionlimit(10000)
a,b,c = symbols("a b c")
maximum = int(sys.argv[1]) if len(sys.argv)>1 else None
print('LIB "normal.lib";')
print('ring Q = 0,(a,b,c),dp;')
print("""
proc analyze(poly f)
{
    def absolute = absFactorize(f);
    setring absolute;
    int n = absolute_factors[4];
    print("absolute components: "+string(n));
    setring Q;
    if (n != 1)
    {
        setring absolute;
        print(absolute_factors);
        setring Q;
    }
    kill absolute;
}
ring A = 0,(x,y),dp;
proc singularAt(poly f, ideal condition)
{
    ideal J = std(ideal(f) + jacob(f) + condition);
    if (vdim(J) == 0) { return(0); }
    int total=0;
    list invariants;
    list pts = minAssGTZ(J);
    for (int i=1;i<=size(pts);i++)
    {
        print(std(pts[i]));
        print("delta sum, Tjurina sum, branch-count sum:");
        invariants=deltaLoc(f,pts[i]);
        print(invariants);
        total=total+invariants[1];
    }
    return(total);
}
int total;
""")

for line in sys.stdin:
    if line.startswith("("):
        label, sizes = line.split(" degrees/valuations ")
        degrees = [degree for degree,_ in literal_eval(sizes)]
        index = 0
    elif (match := re.fullmatch(r"\s+\d+ (.*)\n", line)):
        index += 1
        if maximum is not None and degrees[index-1]>maximum:
            continue
        f = Poly(match[1],a,b,c)
        def display(poly):
            return str(poly).replace("**", "^")
        print(f'"{label} factor {index}";')
        print(f'setring Q; analyze({display(f.as_expr())});')
        print('setring A; total=0;')
        for chart, substitute, condition in [
            ('c=1',{a:'x',b:'y',c:1},'0'),
            ('b=1, c=0',{a:'x',b:1,c:'y'},'y'),
            ('a=1, b=c=0',{a:1,b:'x',c:'y'},'x,y'),
        ]:
            print(f'"{chart}";')
            print(f'total=total+singularAt({display(f.as_expr().subs(substitute))},ideal({condition}));')
        d = f.total_degree()
        print(f'print("arithmetic genus minus total delta: "+string({(d-1)*(d-2)//2}-total));')
print("quit;")
