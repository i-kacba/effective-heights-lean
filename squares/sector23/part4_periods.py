"""Affine addition on the physical curve, and an independent congruence certificate."""
from math import lcm, gcd
from fractions import Fraction
from part4_sieve import primes


class Orbit:
    """Use (1-d²)y²=x³-d²x so that the chosen generator has coordinates (1,1)."""

    def __init__(self, p, d):
        self.p, self.d = p,d
        self.f = (1-d*d) % p
        self.R = (1,1)

    def add(self, P, Q):
        if P is None or Q is None:
            return P if Q is None else Q
        x,y = P
        u,v = Q
        p = self.p
        if x == u:
            if (y+v) % p == 0:
                return None
            slope = (3*x*x-self.d**2)*pow(2*self.f*y % p,-1,p) % p
        else:
            slope = (v-y)*pow((u-x) % p,-1,p) % p
        nx = (self.f*slope*slope-x-u) % p
        return nx, (slope*(x-nx)-y) % p

    def multiple(self,n):
        P = None
        for bit in bin(n)[2:]:
            P = self.add(P,P)
            if bit == '1':
                P = self.add(P,self.R)
        return P

    def order(self):
        P = self.R
        n = 1
        while P is not None:
            P = self.add(P,self.R)
            n += 1
        return n

    def lift(self, P, n):
        d,p = self.d,self.p
        if P is None:
            return (d if n%2 else 1),0
        b = 1 if n%2 else d
        return b*P[0]*pow(d,-1,p) % p,b

    def units(self,q):
        p,d = self.p,self.d
        x = pow(d,-1,p)
        m = q//2
        P = self.multiple(m)
        a,b = self.lift(P,m)
        c,e = self.lift(self.add(P,self.R),m+1)
        B = a*e-b*c
        # Direct equation after square-root saturation from PART3.
        pairs = [(((a-h*b)*(c-h*e)-(3*h*h-1)*b*e)*pow((x-h)%p,-1,p), B)
                 for h in (-1,0,1)]
        return [(u % p,v % p) for u,v in pairs]


def fits(p,sign,pairs,sq,roots):
    return all((2*v*v-u*u)%p in sq and all(
        ((u+t*v)*pow(sign*(1+t)%p,-1,p))%p in sq for t in roots) for u,v in pairs)


def certificate(p):
    sq = {j*j%p for j in range(p)}
    roots = [t for t in range(p) if t*t%p==2]
    # Enumerate independently with the rational conic parametrisation.
    charts = set()
    for t in range(p):
        if (1+t*t)%p:
            d = 4*t*(1-t*t)*pow((1+t*t)**2%p,-1,p)%p
            if d not in (0,1,p-1):
                charts.add(min(d,p-d))
    orbits = [Orbit(p,d) for d in sorted(charts)]
    period = lcm(4,*(2*o.order() for o in orbits))
    good = set()
    for q in range(1,period,2):
        sign = (-1)**(q//2)
        if any(fits(p,sign,o.units(q),sq,roots) for o in orbits):
            good.add(q)
    boundary = {}
    for sign in (-1,1):
        boundary[sign] = {q for q in range(p) if fits(p,sign,[(1,q)],sq,roots) or
                          ((roots or p-1 in sq) and fits(p,1,[(q,1)],sq,roots))}
    return period,good,boundary


def local_rule(q,p,data):
    period,good,boundary = data
    return q%period in good or q%p in boundary[(-1)**(q//2)]


def joint_density(data,base):
    """Count allowed index classes by CRT, conditioning on q modulo base."""
    from functools import cache
    from math import prod
    satellites = {p for p,(m,_,_) in data.items() if base%p and base%m==0}
    groups = {0: []}
    used = []
    for p,(m,G,B) in data.items():
        extra = m//gcd(m,base)
        if extra != 1 and extra not in satellites:
            continue
        if p in satellites and any(n//gcd(n,base)==p for n,_,_ in data.values()):
            groups.setdefault(p,[]).append(p)
        else:
            groups.setdefault(extra if extra!=1 else 0,[]).append(p)
        used.append(p)
    denominator = (base//2)*prod(p for p in used if base%p)
    total = seven_weighted = 0

    def group_score(s, ps):
        core = lcm(4, *(gcd(base, data[p][0]) for p in ps), *(p for p in ps if not base%p))
        @cache
        def count(r):
            score=0
            for q in (r+core*k for k in range(s or 1)):
                weight=1
                for p in ps:
                    m,G,B=data[p]
                    constrained=p==s or base%p==0
                    if q%m in G:
                        size=1 if constrained else p
                    else:
                        b=B[1 if q%4==1 else -1]
                        size=int(q%p in b) if constrained else len(b)
                    weight*=size
                    if not weight:
                        break
                score+=weight
            return score
        return lambda r: count(r%core)
    scores=[group_score(s,ps) for s,ps in groups.items()]
    for r in range(1,base,2):
        count=prod(score(r) for score in scores)
        total += count
        seven_weighted += count*(1 if r%28 in (5,23) else 16)
    return used,Fraction(total,denominator),Fraction(seven_weighted,16*denominator)


def seven_lifts():
    """Direct multiples on the physical curve for every exceptional index modulo 4*343."""
    modulus = 7**3
    squares = {i*i % modulus for i in range(modulus)}

    def missing_middle(q, d):
        P, Q = (1, 0), (1, 1)
        for digit in bin(q)[2:]:
            a, b = P
            c, e = Q
            mixed = ((a*c+d*d*b*e)**2 % modulus, (a*e-b*c)**2 % modulus)
            u, v = P if digit == '0' else Q
            doubled = ((u*u+d*d*v*v)**2 % modulus, 4*u*v*(u*u-d*d*v*v) % modulus)
            P, Q = (doubled, mixed) if digit == '0' else (mixed, doubled)
        a, b = P
        return (2-a*pow(b, -1, modulus)) % modulus

    for q in range(1, 4*modulus, 2):
        if q % 28 not in (5, 23):
            continue
        raw_pass = False
        for d in range(0, modulus, 7):
            z = missing_middle(q, d)
            if all((z+h*d) % modulus in squares for h in (-1, 0, 1)):
                raw_pass = True
                break
        assert raw_pass == ((2*q*q-1) % modulus in squares), q


def verify():
    from part3_discs import entries
    seven_lifts()
    data={p:certificate(p) for p in primes(151)}
    used,raw,deep = joint_density(data,302400)
    assert used==[p for p in primes(151) if p not in (109,149)]
    for p in used:
        m,G,B=data[p]
        square={n*n%p for n in range(p)}
        split=[t for t in range(p) if t*t%p==2]
        ds=[d for d in range(2,(p+1)//2) if (1+d)%p in square and (1-d)%p in square]
        by_word=set()
        for q in range(1,m,2):
            sign=1 if q%4==1 else -1
            for d in ds:
                nums,b=entries(q,d,p)
                if fits(p,sign,[(a,b) for a in nums],square,split):
                    by_word.add(q)
                    break
        assert by_word==G,p
        # Independent boundary computation from all three normalized ratios
        # at d=0,+/-1,infinity in one full simultaneous (p,sign) period.
        for q in range(1,4*p,2):
            sign=(-1)**(q//2)
            candidates=[0]+([1,p-1] if split else [])+([None] if p%4==1 else [])
            ok=False
            for d in candidates:
                nums,b=entries(q,d,p)
                if fits(p,sign,[(a,b) for a in nums],square,split):
                    ok=True
                    break
            assert ok==(q%p in B[sign]),(q,p)
    # Independent CRT check on a smaller menu by enumerating the entire period.
    subset={p:data[p] for p in primes(17)}
    period=lcm(*(p*m for p,(m,_,_) in subset.items()))
    good=sum(all(local_rule(q,p,C) for p,C in subset.items()) for q in range(1,period,2))
    assert joint_density(subset,302400)[1]==Fraction(good,period//2)
    # Absorb one satellite into the base; the full exact counts must agree.
    assert joint_density({p:data[p] for p in used},302400*13)[1:]==(raw,deep)
    print("density among odd q (residue, then full 7-adic):",raw,deep,float(deep))
    print("primes",used)
    for p in primes(31):
        C=data[p]
        print(p,C[0],sorted(C[1]),sorted(C[2][1]),sorted(C[2][-1]))


if __name__ == "__main__":
    verify()
