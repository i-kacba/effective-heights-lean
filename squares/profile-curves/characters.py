"""Test all character quotients of the (0,5,1) root component for elliptic factors."""

from itertools import product
from math import isqrt
import resource
import sympy as sp

from five import A, B, T
from cypari2 import Pari


def count_traces(coefficients,p):
    def chi(a):
        if not a%p:
            return 0
        return 1 if pow(a%p,(p-1)//2,p)==1 else -1
    n = next(i for i in range(2,p) if chi(i)==-1)
    traces = []
    even = (len(coefficients)-1)%2==0
    for degree in (1,2):
        N = 1 if not even else 2 if degree==2 else 1+chi(coefficients[0])
        for a,b in product(range(p),range(1 if degree==1 else p)):
            u,v = 0,0
            for k in coefficients:
                u,v = (u*a+n*v*b+k)%p,(u*b+v*a)%p
            N += 1+(chi(u) if degree==1 else chi(u*u-n*v*v))
        traces.append(p**degree+1-N)
    return traces


def main():
    x = sp.symbols("x")
    n, b = [v.subs(T,x*x)**2 for v in (A,B)]
    polys = [1-x,1+x]+[sp.cancel(((2+j*x)*b-n)/(1+j*x)) for j in (-1,0,1)]
    gp = Pari()
    gp.allocatemem(128<<20, silent=True)
    gp.default("nbthreads",1)
    polys = [gp.Pol([int(c) for c in sp.Poly(f,x).all_coeffs()]) for f in polys]
    z = gp("x")
    certificates = {}
    genus_sum = 0
    for bits in product((0,1), repeat=5):
        h = gp(1)
        for t, f in zip(bits,polys):
            if t:
                h *= f
        degree = int(gp.poldegree(h))
        g = max(0,(degree-1)//2)
        genus_sum += g
        if not g:
            continue
        mirror = (bits[1],bits[0],bits[4],bits[3],bits[2])
        if mirror in certificates:
            certificates[bits] = certificates[mirror]
            continue
        for p in (3,5,7,11,13,17,19,23,29,31,37,41):
            eq = h*gp.Mod(1,p)
            if gp.poldegree(eq)!=degree or gp.poldegree(gp.gcd(eq,eq.deriv())):
                continue
            chi = gp.hyperellcharpoly(eq)
            if all(chi % (z*z-t*z+p) != 0 for t in range(-isqrt(4*p),isqrt(4*p)+1)):
                # Direct point counts check the first two Newton sums. Factoring
                # checks the trace screen independently, including reducible Weil pairs.
                a1, a2 = (int(gp.polcoef(chi,2*g-j)) for j in (1,2))
                assert count_traces([int(v) for v in h.Vec()],p)==[-a1,a1*a1-2*a2]
                product_relevant = gp(1)
                for fac, mult in zip(*gp.factor(chi)):
                    if gp.poldegree(fac)<=2:
                        product_relevant *= fac**int(mult)
                assert all(product_relevant%(z*z-t*z+p)!=0 for t in range(-2*p,2*p+1))
                certificates[bits] = p
                print("".join(map(str,bits)),g,p,"KiB",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
                break
        else:
            print("uncertified", bits,g,flush=True)
    print("genus sum", genus_sum, "certified characters",len(certificates),flush=True)
    assert genus_sum==569 and len(certificates)==28


if __name__ == "__main__":
    main()

