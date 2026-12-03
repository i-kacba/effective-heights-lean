"""Small independent checks on the assembled local census and lifted discs."""
from ast import literal_eval
from itertools import combinations, product
from pathlib import Path
import sys

from part4_boundary import inspect
from part4_rectangles import violation
from real_log_screen import cases, get_basis
from torsion_residues import group, residue_trace, PACKETS
from transverse_boundary import orbit_key


def ordinary_local(board,p):
    """Enumerate actual points and projective slopes directly, in Python."""
    slopes=[(a,b) for a,b in product(range(p),repeat=2) if a or b]
    leading=[[sum(v*t for v,t in zip(row,s))%p for row in board] for s in slopes]

    def jet(residue,kind):
        for lead in leading:
            for l in PACKETS:
                z=[i for i in l if residue[i]]
                if not z:
                    ok=sum(lead[i]**3 for i in l)%p==0
                elif len(z)==2:
                    i,j=z
                    ok=(residue[i]+residue[j])%kind==0 and (lead[i]+lead[j])%p==0
                elif len(z)==3 and kind==3:
                    t=[i for i in z if sum(residue[i]==residue[j] for j in z)==1]
                    ok=len(t)==1 and lead[t[0]]==0
                else:
                    ok=False
                if not ok:
                    break
            else:
                return True
        return False

    if jet([0]*9,1):
        return True
    for m in (2,3):
        for a,b in product(range(m),repeat=2):
            if (a or b) and jet([(a*x+b*y)%m for x,y in board],m):
                return True
    ns=next(b for b in range(2,p) if pow(b,(p-1)//2,p)==p-1)
    for B in (1,ns):
        points,add,mul=group(p,B)
        for U,V in product(points,repeat=2):
            if mul(2,U) is None and mul(2,V) is None:
                continue
            three=mul(3,U) is None and mul(3,V) is None
            if B==1 and three:
                continue
            row=[add(mul(a,U),mul(b,V)) for a,b in board]
            if not all(residue_trace([row[i] for i in L],B,p) for L in PACKETS):
                continue
            if not three:
                return True
            T=U if U is not None else V
            residues=[0 if P is None else 1 if P==T else 2 for P in row]
            if any(all(((sum(lead[i] for i in l if residues[i]) if any(residues[i] for i in l)
                         else sum(lead[i]**3 for i in l))%p)==0 for l in PACKETS)
                   for lead in leading):
                return True
    return False


def from_wedge(key):
    pairs=list(combinations(range(9),2))
    D=[[0]*9 for _ in range(9)]
    for (i,j),v in zip(pairs,key):
        D[i][j],D[j][i]=v,-v
    a,b=next((i,j) for (i,j),v in zip(pairs,key) if v)
    sign=1 if D[a][b]>0 else -1
    return tuple(get_basis(tuple((sign*D[i][b],sign*D[a][i]) for i in range(9))))


def ordinary(independent,emitted,lifted):
    expect={}
    for line in Path(independent).read_text().splitlines():
        key=tuple(map(int,line.split()))
        b=from_wedge(key)
        if any((-x,-y) in b for x,y in b) or violation(b):
            continue
        repeats={i for i in range(9) if b.count(b[i])>1}
        if not any(not S.intersection(repeats) for S,_,_,_ in cases(b)):
            continue
        if ordinary_local(b,5):
            expect[key]=b
    actual={orbit_key(b) for b in rows(emitted)}
    assert actual==set(expect),(len(actual),len(expect),len(actual-set(expect)),len(set(expect)-actual))
    actual_lift={orbit_key(b) for b in rows(lifted)}
    # The C++ stage includes the full-flex depth test even on good general
    # images, and tests nonflex order-three images to second residue.
    # Therefore exact equality here is an empirical cross-check of a
    # complete small slice, in addition to the direct first-stage match.
    expected_lift={k for k,b in expect.items() if inspect(b,5,flex=True)[0]}
    assert actual_lift==expected_lift,(len(actual_lift),len(expected_lift),
                                     len(actual_lift-expected_lift),len(expected_lift-actual_lift))
    print("Independent determinant-five, word-two keys:",len(expect),"at first jet,",len(actual_lift),"at lift.")


def rows(path):
    with open(path) as f:
        yield from (literal_eval(l) for l in f if l.startswith("("))


def torsion(m,reference,emitted):
    def nontrivial(board):
        return not any(all((t+a*x+b*y)%m==0 for x,y,t in board)
                       for a,b in product(range(m),repeat=2))
    expected={b for b in rows(reference) if nontrivial(b)}
    actual=set(rows(emitted))
    assert actual==expected,(len(actual),len(expected),len(actual-expected),len(expected-actual))
    print("Independent C",m,"index-two calibration:",len(actual),"arrays with genuine marked torsion.")


def late_check(reference,emitted):
    expected=set()
    for raw in rows(reference):
        board=tuple(get_basis(raw))
        if violation(board):
            continue
        repeats={i for i in range(9) if board.count(board[i])>1}
        if any(not S.intersection(repeats) for S,_,_,_ in cases(board)):
            expected.add(orbit_key(board))
    actual={orbit_key(b) for b in rows(emitted)}
    assert actual==expected,(len(actual),len(expected),len(actual-expected),len(expected-actual))
    print("Full-word determinant-four first-jet comparison:",len(expected),"orbits.")


if __name__=="__main__":
    if sys.argv[1]=="ordinary":
        ordinary(*sys.argv[2:])
    elif sys.argv[1]=="late":
        late_check(*sys.argv[2:])
    else:
        torsion(int(sys.argv[1]),*sys.argv[2:])
