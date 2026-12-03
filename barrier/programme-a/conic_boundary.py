"""Check excess dimensions on the cell-zero boundary of the three mixed conics."""

from collections import Counter
from functools import reduce
from itertools import combinations

from sympy import Matrix, Poly, gcd, symbols

V = symbols("v0:5")
X, Y = (0,V[1],V[2]), (0,V[3],V[4])
LINEAR = [V[0]+X[(r+c)%3]+Y[(r-c)%3] for r in range(3) for c in range(3)]


def constraints(values):
    equalities = []
    for r in range(3):
        s,t = (r+1)%3,(r+2)%3
        a,b,c = (values[3*s+j]*values[3*t+j] for j in (s,t,r))
        missing = [v==0 for v in (a,b,c)]
        if missing==[True,False,False]:
            equalities.append(c-b)
        elif missing==[False,True,False]:
            equalities.append(c-a)
        elif missing==[False,False,True]:
            equalities.append(a-b)
        elif missing==[False,False,False]:
            equalities.append(((a+b)*c-(a-b)**2)**3-27*a*a*b*b*c*c)
        elif missing in ([True,False,True],[False,True,True]):
            return None
    return equalities


def check(zeros):
    m = Matrix([[p.coeff(v) for v in V] for i,p in enumerate(LINEAR) if i in zeros])
    basis = m.nullspace()
    u = symbols(f"u0:{len(basis)}")
    change = {v:sum(s[j]*a for s,a in zip(basis,u)) for j,v in enumerate(V)}
    cells = [f.subs(change,simultaneous=True) for f in LINEAR]
    if any((v==0)!=(j in zeros) for j,v in enumerate(cells)):
        return "unrealized pattern"
    equalities = constraints(cells)
    if equalities is None:
        return "empty"

    polys = []
    for f in equalities:
        p = Poly(f,*u,domain="QQ")
        if p.is_zero:
            continue
        for g in cells:
            if g == 0:
                continue
            while not p.is_zero:
                div, rem = p.div(Poly(g,*u,domain="QQ"))
                if not rem.is_zero:
                    break
                p = div
        if p.total_degree()==0:
            return "empty"
        polys.append(p)
    if len(zeros)==2 and polys:
        return "dimension at most one"
    if len(zeros)==1 and len(polys)>=2 and reduce(gcd,polys).total_degree()==0:
        return "dimension at most one"
    return "inconclusive"


if __name__ == "__main__":
    for n in (1,2):
        result=Counter(check(S) for S in combinations(range(9),n))
        print("zero cells",n,dict(sorted(result.items())))
        assert not result["inconclusive"]
