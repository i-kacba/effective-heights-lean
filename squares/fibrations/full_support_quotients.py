#!/usr/bin/env python3
"""List genera for all subgroups of the rational sign/CM group."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import csv
import gzip

ZERO = (0, 0, 0)
ID = ZERO, 0
CM = ZERO, 1
T_PLUS = 1
T_ZERO = 3


def cm2(t):
    return tuple(((n & 1) << 1) | (n >> 1) for n in t)


def mul(left, right):
    a, e = left
    b, f = right
    if e:
        b = cm2(b)
    return tuple(x ^ y for x, y in zip(a,b)), e ^ f


@lru_cache(maxsize=None)
def group(even):
    elements = []
    odd = tuple(i for i in range(3) if i != even)
    for t in product(range(4),repeat=3):
        if t[odd[0]] == t[odd[1]]:
            elements.extend(((t,0),(t,1)))
    assert len(elements) == 32
    return tuple(elements)


def cm_stabilizer(profile, torsion):
    # E[4] = (Z/4)^2 with i acting by (x,y) -> (-y,x).
    lifts = [[t & 1,t >> 1] for t in torsion]
    odd = next(i for i,n in enumerate(profile) if n % 2)
    for j in range(2):
        error = sum(n*xy[j] for n,xy in zip(profile,lifts)) % 4
        assert error in (0,2)
        lifts[odd][j] = (lifts[odd][j]-error) % 4
    assert all(sum(n*xy[j] for n,xy in zip(profile,lifts)) % 4 == 0 for j in range(2))
    translations = []
    for x,y in lifts:
        a,b = (x+y)%4,(y-x)%4
        assert a % 2 == b % 2 == 0
        translations.append(a//2 + b)
    result = tuple(translations),1
    assert mul(result,result) == (torsion,0)
    return result


def inertia(profile):
    a,b,c = profile
    even = next(i for i,n in enumerate(profile) if n % 2 == 0)
    balanced = 2*max(profile) == sum(profile)
    special = b*b == 2*(a*a+c*c)
    assert not (balanced and special)

    def pole(t):
        return tuple(t if i == even else 0 for i in range(3))

    gen = [CM]*(3 if balanced else 4)
    gen += [(pole(T_PLUS),0)]*2
    gen += [cm_stabilizer(profile,pole(T_ZERO))]*2
    if special:
        # The ±1 branches form one free CM orbit. At zero, i exchanges
        # the two branches fixed by inversion on the signed curve.
        gen.append(((T_ZERO,)*3,0))
    else:
        n = 1 if balanced else 2
        gen += [((T_PLUS,)*3,0)]*n
        gen += [cm_stabilizer(profile,(T_ZERO,)*3)]*n
    assert set(gen) <= set(group(even))
    return gen


def add_generator(subgroup, g):
    generators = (*subgroup,g)
    work = [ID]
    new = {ID}
    for x in work:
        for y in generators:
            z = mul(x,y)
            if z not in new:
                work.append(z)
                new.add(z)
    return frozenset(new)


@lru_cache(maxsize=None)
def subgroups(even):
    elements = group(even)
    root = frozenset([ID])
    work = [root]
    done = {root}
    for h in work:
        for g in elements:
            if g in h:
                continue
            k = add_generator(h,g)
            if k not in done:
                work.append(k)
                done.add(k)
    return tuple(work)


def orbit_count(elements, subgroup, g):
    seen = set()
    count = 0
    for x in elements:
        if x not in seen:
            count += 1
            while x not in seen:
                seen.update(mul(h,x) for h in subgroup)
                x = mul(x,g)
    return count


def direct_subgroups(even):
    """Independent classification by intersection with the translations."""
    D = [t for t,e in group(even) if e == 0]
    subspaces = set()
    for size in range(5):
        for generators in combinations(D,size):
            v = {ZERO}
            for g in generators:
                v |= {tuple(x ^ y for x,y in zip(g,h)) for h in v}
            subspaces.add(frozenset(v))
    result = set()
    for v in subspaces:
        translated = frozenset((t,0) for t in v)
        result.add(translated)
        if frozenset(map(cm2,v)) != v:
            continue
        for t in D:
            candidate = t,1
            if mul(candidate,candidate)[0] in v:
                result.add(translated | frozenset(mul(h,candidate) for h in translated))
    return result


def orbit_count_burnside(elements, subgroup, g):
    powers = [ID]
    k = g
    while k != ID:
        powers.append(k)
        k = mul(k,g)
    inv = {x:next(y for y in elements if mul(x,y) == ID) for x in elements}
    fixed = sum(mul(mul(x,k),inv[x]) in subgroup for x in elements for k in powers)
    result, remainder = divmod(fixed,len(powers)*len(subgroup))
    assert not remainder
    return result


def genera(profile):
    a,b,c = profile
    q = a*a+b*b+c*c
    even = next(i for i,n in enumerate(profile) if n % 2 == 0)
    balanced = 2*max(profile) == sum(profile)
    special = b*b == 2*(a*a+c*c)
    gu = (3*q-(14 if balanced else 18))//4
    gb = (3*q-(10 if balanced else 14 if special else 12))//2
    gr = 24*q-(59 if balanced else 95 if special else 63)
    elements = group(even)
    gen = inertia(profile)
    values = {}
    independent = profile in ((2,3,5),(2,5,3))
    if independent:
        assert set(subgroups(even)) == direct_subgroups(even)
    for h in subgroups(even):
        d = len(elements)//len(h)
        orbit_counts = [orbit_count(elements,h,g) for g in gen]
        if independent:
            assert orbit_counts == [orbit_count_burnside(elements,h,g) for g in gen]
        contribution = sum(d-n for n in orbit_counts)
        assert contribution % 2 == 0
        values[h] = 1+d*(gu-1)+contribution//2
    assert values[frozenset([ID])] == gr
    assert values[frozenset(g for g in elements if g[1] == 0)] == gb
    assert values[frozenset(elements)] == gu == min(values.values())
    return values, gu, gb, gr


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--all-subgroups",action="store_true")
    p.add_argument("--profile",nargs=3,type=int,help="select a profile from the certified list")
    args = p.parse_args()
    source = Path(__file__).resolve().parents[1]/"profiles/residual-74.csv.gz"
    with gzip.open(source,"rt") as file:
        profiles = [tuple(map(int,(r["left"], r["middle"], r["right"])))
                    for r in csv.DictReader(file) if int(r["norm"]) <= 10
                    and all(int(r[k]) for k in ("left","middle","right"))]
    if args.profile:
        profile = tuple(args.profile)
        if profile not in profiles:
            p.error("profile lies outside the certified norm-ten list")
        profiles = [profile]
    print("profile,plane genus,CM genus,root genus,minimum possible genus of an unrelated involution quotient")
    for profile in profiles:
        values, gu, gb, gr = genera(profile)
        involution_bound = (gr-32*gu-31+1)//2
        print(profile,gb,gu,gr,involution_bound)
        if args.all_subgroups:
            for h in sorted(values,key=lambda h:(len(h),sorted(h))):
                print(" ",sorted(h),values[h])


if __name__ == "__main__":
    main()
