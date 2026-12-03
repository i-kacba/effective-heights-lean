"""Complete Cramer-chart tests for small rank-two determinant bounds.

Unoriented labels represent {v,-v}. Labels with the same slope but
different length remain distinct. The two pivot labels are required.
"""
from itertools import product
from math import gcd
import sys

def det(v,w):
    return v[0]*w[1]-v[1]*w[0]

def hnf_lattices(d):
    for h in range(1,d+1):
        if d%h==0:
            k=d//h
            for b in range(h):
                yield h,b,k

def chart_points(d,h,b,k):
    return [(x,y) for x in range(d+1) for y in range(-d,d+1)
            if (x>0 or y>0) and y%k==0 and (x-b*(y//k))%h==0]

def largest_sets(d):
    maximum=0
    witnesses=[]
    for h,b,k in hnf_lattices(d):
        mandatory=[(d,0),(0,d)]
        points=[p for p in chart_points(d,h,b,k) if p not in mandatory]
        def extend(selected,options):
            nonlocal maximum,witnesses
            if len(selected)+len(options)<maximum:
                return
            if not options:
                # The columns generate the lattice iff the gcd of their
                # actual minors, which are scaled by d, is one.
                g = gcd(*(det(x,y)//d for i,x in enumerate(selected) for y in selected[i+1:]))
                if g!=1:
                    return
                if len(selected)>maximum:
                    maximum=len(selected)
                    witnesses=[]
                if len(selected)==maximum:
                    witnesses.append(((h,b,k),tuple(selected)))
                return
            p,*rest=options
            extend(selected+[p],[q for q in rest if abs(det(p,q))<=d*d])
            extend(selected,rest)
        extend(mandatory,points)
    return maximum,witnesses

def four_cycle_certificate(bound):
    from fractions import Fraction
    ratios={Fraction(n,m) for n,m in product(range(-bound,bound+1),repeat=2)
            if n and m and gcd(n,m)==1}
    configurations=[rs for rs in product(sorted(ratios),repeat=4)
                    if rs[0]*rs[1]*rs[2]*rs[3]==1]
    # For exact positive packet relations of support two and bound 2,
    # only positive ratios 1/2,1,2 can occur. One equality pair in a
    # whole board is allowed, and opposite edges in this 4-cycle are
    # off-axis in the packet array, so have different ordinates.
    admissible=[]
    for rs in configurations:
        if min(rs)<=0:
            continue
        x=[Fraction(1)]
        for r in rs[:3]:
            x.append(x[-1]*r)
        repeats=[(i,j) for i in range(4) for j in range(i+1,4) if x[i]==x[j]]
        if len(repeats)<=1 and all((j-i)%2 for i,j in repeats):
            admissible.append(rs)
    print("4-cycle words",bound,len(configurations),"passing the equality cut",len(admissible))
    return configurations,admissible

if __name__=="__main__":
    bound=int(sys.argv[1]) if len(sys.argv)>1 else 8
    for d in range(1,bound+1):
        m,examples=largest_sets(d)
        # At most two exact opposite pairs, and one repeated point.
        # With torsion this bound applies only if the MARKS generate a
        # torsion-free subgroup.
        print(d,"max labels",m,"charted maximizers",len(examples),
              "upper size of torsion-free board",m+min(m,2)+1)
    four_cycle_certificate(1)
    four_cycle_certificate(2)
