"""Supplement bounded local torsion candidates with exact real log tests."""
from ast import literal_eval
from fractions import Fraction
from itertools import combinations
from math import gcd
import sys
from real_log_screen import ADD, AXIS_TEMPLATES, LINES, det, feasible_with_offsets


def possible_cases(board,m):
    v=[(a,b) for a,b,t in board]
    eq=[(i,j) for i,j in combinations(range(9),2) if board[i]==board[j]]
    opp=[(i,j) for i,j in combinations(range(9),2)
         if v[i]==(-v[j][0],-v[j][1]) and (board[i][2]+board[j][2])%m==0]
    shared=[(i,j) for i,j in combinations(range(9),2) if v[i]==v[j] and board[i]!=board[j]]
    axes=[(axis,ADD[i][axis]) for i,j in opp for axis in (0,1)
          if ADD[i][axis]==ADD[j][axis]]
    dsign={1} if m==3 else {1,-1}
    insists={}
    for l in LINES:
        a,b,c=[v[i] for i in l]
        w=(det(b,c),det(c,a),det(a,b))
        g=gcd(*w)
        if not g:
            continue
        w=tuple(x//g for x in w)
        if sum(a*board[i][2] for a,i in zip(w,l))%m:
            continue
        if any(board[i]==board[j] for i,j in combinations(l,2)):
            continue
        shape=min(sorted(w),sorted(-x for x in w))
        if shape==[-1,-1,1]:
            dsign&={-1}
        elif shape==[-2,1,1]:
            dsign&={1}
        else:
            continue
        k=next(i for i in range(3) if w[i]*w[(i+1)%3]<0 and w[i]*w[(i+2)%3]<0)
        for i,j in enumerate(l):
            if j in insists and insists[j]!=(i==k):
                return
            insists[j]=i==k
    for first,S,diffs,sums in AXIS_TEMPLATES:
        if any(first[a]!=s for a,s in axes):
            continue
        if any((i in S)!=val for i,val in insists.items()):
            continue
        if any((i in S)==(j in S) for i,j in opp+shared):
            continue
        if any((i in S) or (j in S) for i,j in eq):
            continue
        for sign in dsign:
            if sign==-1 or len(S)==3:
                yield S,sign,diffs,sums


def check(board,m):
    v=[(a,b) for a,b,t in board]
    shifts=[Fraction(t,m) for a,b,t in board]
    return feasible_with_offsets(v,shifts,possible_cases(board,m))


if __name__=="__main__":
    m=None
    data={}
    for row in sys.stdin:
        if row.startswith("torsion"):
            m=int(row.split()[1])
            data.setdefault(m,[0,0])
        elif row.startswith("("):
            data[m][0]+=1
            if check(literal_eval(row),m):
                data[m][1]+=1
                print(row.strip())
    for m,(read, survive) in sorted(data.items()):
        print("torsion",m,"read",read,"real log survivors",survive)
