"""Exact bounded-height points on each factor, including non-scalene lines.

Usage: python small_points.py [height_bound] < factors.txt
All representatives have gcd one and c>0. Coefficients a and b may be signed.
"""
from ast import literal_eval
from math import gcd
import sys

from sympy import Poly, symbols

a,b,c = symbols("a b c")

def primitive_lines(bound, degree):
    powers = {u: [u**i for i in range(degree+1)] for u in range(-bound,bound+1)}
    nonzero = [u for u in range(-bound,bound+1) if u]
    for w in range(1,bound+1):
        for u in nonzero:
            for v in nonzero:
                if gcd(u,v,w) != 1 or (u**3-v**3-w**3)**2 == 4*v**3*w**3:
                    continue
                yield (u,v,w), (powers[u],powers[v],powers[w])

def main():
    sys.setrecursionlimit(10000)
    bound = int(sys.argv[1]) if len(sys.argv)>1 else 12
    factors = []
    for line in sys.stdin:
        if line.startswith("("):
            label = literal_eval(line.split(" degrees/valuations ")[0])
            index = 0
        elif line.startswith("    "):
            index += 1
            text = line.strip().split(" ",1)[1]
            f = Poly(text,a,b,c).clear_denoms(convert=True)[1]
            terms = [(i,j,k,int(co)) for (i,j,k),co in f.terms()]
            factors.append((label,index,f.total_degree(),terms,[]))
    for point,(u,v,w) in primitive_lines(bound,max(f[2] for f in factors)):
        for _,_,_,terms,points in factors:
            if sum(co*u[i]*v[j]*w[k] for i,j,k,co in terms) == 0:
                points.append(point)
    for label,index,degree,_,points in factors:
        print(label,index,degree,len(points),points)

if __name__ == "__main__":
    main()
