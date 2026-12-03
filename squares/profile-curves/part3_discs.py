"""Send the physical residue classes at 43 through the sextic quotient map."""
from itertools import product
from part3_sextic import sextic,pari

p=43

def roots(x):
    return [y for y in range(p) if y*y%p==x%p]

def add(P,Q,a):
    if P is None or Q is None: return Q if P is None else P
    x,y=P
    u,v=Q
    if x==u and (y+v)%p==0: return None
    h=((3*x*x+a)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    k=(h*h-x-u)%p
    return k,(h*(x-k)-y)%p

def mul(P,k,a):
    R=None
    for _ in range(abs(k)):
        R=add(R,P,a)
    return R if k>=0 or R is None else (R[0],-R[1]%p)

def check(b,d,s):
    xs=([1-s,1+s,1] if b==-2 else [1-s,1,1+s])
    xs=[x%p for x in xs]
    output=set()
    if not d:
        for i,j,k in product(*[roots(pow(x,-1,p)) for x in xs]):
            if (2*i-5*j+3*k)%p: continue
            q=(i+k-2*j)%p
            assert q and j
            output.add((0,(q*pow(j,-1,p))**2%p))
    else:
        a=-d*d
        for ys in product(*[roots(x*(x*x+a)) for x in xs]):
            S,R,T=zip(xs,ys)
            if add(add(mul(S,2,a),mul(R,-5,a),a),mul(T,3,a),a) is not None: continue
            Q=add(add(S,T,a),mul(R,-2,a),a)
            assert Q and Q[0] and mul(Q,3,a)==add(S,mul(R,-1,a),a)
            output.add(((d*pow(Q[0],-1,p))**2%p,R[0]*pow(Q[0],-1,p)%p))
    F=sextic(b)
    for t,u in output:
        val=lambda f:int(f.subst('t',t).subst('x',u))%p
        assert val(F)==0
        print(b,(d,s),(t,u),"gradient",val(F.deriv('t')),val(F.deriv('x')))
    return output

def direct(b,d,s):
    # Enumerate (R,Q) and regenerate the outer marks in the opposite direction.
    a=pari.Mod(-d*d,p)
    xs=[x%p for x in ([1-s,1+s,1] if b==-2 else [1-s,1,1+s])]
    found=set()
    if not d:
        for r,q in product(range(1,p),repeat=2):
            lambdas=((r+3*q)%p,r,(r-2*q)%p)
            if all(x*z*z%p==1 for x,z in zip(xs,lambdas)):
                found.add((0,(q*pow(r,-1,p))**2%p))
    else:
        E=pari.ellinit([a,0]); unit=pari.Mod(1,p)
        for x in range(1,p):
            for y,ry in product(roots(x*(x*x-d*d)),roots(xs[1]*(xs[1]**2-d*d))):
                Q=[unit*x,unit*y]; R=[unit*xs[1],unit*ry]
                S=E.elladd(R,E.ellmul(Q,3)); T=E.elladd(R,E.ellmul(Q,-2))
                if len(S)==2 and len(T)==2 and S[0]==xs[0] and T[0]==xs[2]:
                    found.add(((d*pow(x,-1,p))**2%p,xs[1]*pow(x,-1,p)%p))
    return found

if __name__=="__main__":
    for b,d,s in ((-2,0,3),(1,20,20),(1,23,20)):
        out=check(b,d,s)
        assert len(out)==1 and out==direct(b,d,s)

