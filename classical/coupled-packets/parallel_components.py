"""Exact geometric components in parallel pairs among five rational seeds.

For each selected alignment this tests simple unshared divisors of the
three cube radicands. For two square discriminants it separately tests
the two branches of the relative sextic equation.
"""
from itertools import combinations_with_replacement, permutations
from sympy import Poly, factor_list, symbols

r,s = symbols("r s")

def ordinate(P,i):
    return 2*P[i]**3-sum(x**3 for x in P)

def discriminant(P):
    return 2*sum(x**6 for x in P)-sum(x**3 for x in P)**2

def seed(name,t):
    if name=="A":
        return t*(t+1),t+1,t*t+t+1
    if name=="B":
        return t**3+2,3*t,t**3-1
    if name=="C":
        return t+1,t,1
    if name=="D":
        return 2*t-1,1-t*t,t*t-t+1
    if name=="E":
        return t**3+1,2*t,t**3-1
    raise ValueError(name)

def factors(P):
    f=Poly(P,r,s)
    if f.is_zero:
        raise ValueError("unexpected zero radicand")
    return {f.monic():e for f,e in factor_list(f)[1]}

def certify(a,b):
    Da,Db=discriminant(a),discriminant(b)
    Df=set(factors(Da))|set(factors(Db))
    simple=any(e==1 and f not in factors(Db) for f,e in factors(Da).items())
    simple|=any(e==1 and f not in factors(Da) for f,e in factors(Db).items())
    assert simple
    rows=[factors(ordinate(a,i)**2*Db-ordinate(b,i)**2*Da) for i in range(3)]
    simple_factors=[
        {f for f,e in fs.items() if e==1 and f not in Df
         and f not in factors(ordinate(a,i)) and f not in factors(ordinate(b,i))}
        for i,fs in enumerate(rows)]
    active=set(range(3))
    witnesses=[]
    while active:
        chosen=None
        for i in sorted(active):
            shared=set().union(*(set(rows[j]) for j in active-{i}))
            good=simple_factors[i]-shared
            if good:
                chosen=i
                witnesses.append((i,min(f.total_degree() for f in good)))
                break
        assert chosen is not None
        active.remove(chosen)
    return witnesses

def split_certificate(a,b,phase):
    Dr=2*(r**6-1)
    Ds=2*(s**6-1)
    assert Poly(discriminant(a)-Dr**2,r,s).is_zero
    assert Poly(discriminant(b)-Ds**2,r,s).is_zero
    def differences(A,B):
        n,d=factors(A),factors(B)
        return {f:(n.get(f,0)-d.get(f,0))%3 for f in set(n)|set(d)}
    classes=[differences(Dr,Ds)]
    classes.extend(differences(ordinate(a,i)*Ds+phase*ordinate(b,i)*Dr,Ds)
                   for i in range(3))
    support=set().union(*classes)
    rows=[[v.get(f,0) for v in classes] for f in support]
    from pair_certificate import rank
    q=rank(rows,3)
    return 3**(4-q)

if __name__=="__main__":
    for x,y in combinations_with_replacement("ABCDE",2):
        a,b0=seed(x,r),seed(y,s)
        certificate=[]
        for align in permutations(range(3)):
            b=tuple(b0[i] for i in align)
            if x==y=="E":
                certificate.append([split_certificate(a,b,phase) for phase in (-1,1)])
            else:
                certificate.append(certify(a,b))
        if x==y=="E":
            print(x,y,"component counts per sign branch",certificate)
        else:
            assert len(certificate)==6 and all(len(w)==3 for w in certificate)
            print(x,y,"one component in each of the six alignments")
