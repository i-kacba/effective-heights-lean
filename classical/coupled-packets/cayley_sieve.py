"""Eliminate the residual Delta=3, local-word-bound-two candidates.

Input is the orbit list printed by short_boards.py after all geometry cuts.
The prime-field check is enough to exclude any quadratic Cayley parameter.
"""
from ast import literal_eval
import sys
from sympy import Matrix, Poly, ZZ, cancel, ilcm, symbols
from sympy.matrices.normalforms import smith_normal_form
from short_boards import opposite

def check(board):
    labels=sorted({max(v,opposite(v)) for v in board})
    groups=[board[:3],board[3:6],board[6:],board[0::3],board[1::3],board[2::3]]
    M=Matrix([[group.count(v)-group.count(opposite(v)) for v in labels] for group in groups])
    S=smith_normal_form(M,domain=ZZ)
    assert S.diagonal().tolist()[0]==[1,1,1,1,1,0]
    basis,=M.nullspace()
    n=[int(v*ilcm(*[w.q for w in basis])) for v in basis]
    assert 1 in [abs(v) for v in n]
    exponent=dict(zip(labels,n))
    candidates=[
        (abs(exponent[v]),exponent[(2*v[0],2*v[1])]*(1 if exponent[v]>0 else -1))
        for v in labels if (2*v[0],2*v[1]) in exponent
    ]
    assert (7,-3) in candidates
    return n

def check_polynomial():
    q=symbols('q')
    f=Poly((2*q**7-1)**3-q**4*(2-q**7)**3,q)
    g,r=f.div(Poly(q-1,q))
    assert r.is_zero and g.LC()==1
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        ff=Poly(g,q,modulus=p)
        if ff.gcd(Poly(q**(p*p)-q,q,modulus=p)).degree()==0:
            print("degree 24 residual has no factors of degree 1 or 2 modulo",p)
            return
    raise AssertionError("no finite-field certificate")

def check_doubling():
    y,w=symbols('y w')
    # y(2P) = -y + (3x²/(2y))(3x - 9x⁴/(4y²)).
    # Eliminate x³ via y²=x³+16.
    x3=y*y-16
    y2=-y+9*x3/(2*y)-27*x3*x3/(8*y**3)
    map_w=((y2+4)/(y2-4)).subs(y,4*(w+1)/(w-1))
    assert cancel(map_w-(2*w-1)**3/(w*(2-w)**3)) == 0
    print("Cayley doubling map verified by the chord–tangent law")

if __name__=="__main__":
    boards=[literal_eval(line) for line in sys.stdin if line.startswith("(")]
    assert len(boards)==6
    for board in boards:
        print(check(board))
    check_doubling()
    check_polynomial()
