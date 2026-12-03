"""Finite Hensel witnesses against Cayley product identities on the packet curves.

Indices of T2 are coherent across primes via xi, omega*xi and omega**2*xi.
Every retained sample is smooth for the first packet equation on the graph
R=P+Q+tau over Z_p and avoids all reading poles and zeros.
"""

from itertools import combinations_with_replacement


def add(left, right, prime):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u:
        if (y+v) % prime == 0:
            return None
        slope = (3*x*x * pow(2*y, -1, prime)) % prime
    else:
        slope = (v-y) * pow(u-x, -1, prime) % prime
    summed = (slope*slope-x-u) % prime
    return summed, (slope*(x-summed)-y) % prime


def neg(point, prime):
    return None if point is None else (point[0], -point[1] % prime)


def cayley(point, prime):
    if point is None or point[0] == 0:
        return None
    _, y = point
    return (y+4)*pow(y-4, -1, prime) % prime


def read_values(prime, group, tau_id, labels, limit, repeated=None, third_sign=1):
    points = [(x,y) for x in range(prime) for y in range(prime)
              if (y*y-x**3-16) % prime == 0]
    if group == 'flex':
        torsion = [None,(0,4),(0,prime-4)]
    else:
        xi = next((x for x in range(prime) if (x**3+16)%prime == 0), None)
        if xi is None:
            return
        omega = next(x for x in range(prime) if (x*x+x+1)%prime == 0)
        torsion = [None, (xi,0), (omega*xi%prime,0), (omega**2*xi%prime,0)]
    tau = torsion[tau_id]
    safe = [point for point in points if all(cayley(add(p,q,prime),prime) is not None
            for p in (point, neg(point,prime)) for q in torsion)]
    safe_set = set(safe)
    for first in safe:
        for second in safe:
            third = add(add(first,second,prime),tau,prime)
            if third not in safe_set:
                continue
            marked = first, second, third
            if repeated is None:
                r = [cayley(point,prime) for point in marked]
                if r[0]*r[1]*r[2]%prime != 1:
                    continue
                # The two log derivatives are proportional to 1/x1+1/x3
                # and 1/x2+1/x3; all three x values are units.
                if (first[0]+third[0])%prime == (second[0]+third[0])%prime == 0:
                    continue
            else:
                repeated_point = add(first if repeated == 1 else neg(first,prime),tau,prime)
                if repeated_point not in safe_set:
                    continue
                r = [cayley(point,prime) for point in (first,repeated_point,second)]
                if r[0]*r[1]*r[2]%prime != 1:
                    continue
                # The derivative in the singleton V variable is nonzero.
                third = add(first,second if third_sign == 1 else neg(second,prime),prime)
                if third not in safe_set:
                    continue
                marked = first, second, third
            yield [cayley(add(marked[i] if sign == 1 else neg(marked[i],prime),
                              torsion[shift],prime),prime) for i,sign,shift in labels]
            limit -= 1
            if limit == 0:
                return


def sieve(group, tau_id, repeated=None, third_sign=1):
    labels = [(i,sign,shift) for i in range(3) for sign in (-1,1)
              for shift in range(3 if group == 'flex' else 4)]
    if repeated is None:
        expected = {tuple(labels.index((i,sign,0)) for i in range(3)) for sign in (-1,1)}
    else:
        neg_tau = 3-tau_id if group == 'flex' and tau_id else tau_id
        expected = {tuple(sorted(labels.index(label) for label in triple)) for triple in (
            ((0,1,0),(0,repeated,tau_id),(1,1,0)),
            ((0,-1,0),(0,-repeated,neg_tau),(1,-1,0)),
        )}
    survivors = list(combinations_with_replacement(range(len(labels)),3))
    tested = 0
    for p in (31, 37, 43, 61, 67, 73, 79, 97, 103, 109, 127, 139, 151, 163, 181, 193, 199, 211, 223, 229):
        assert p%6 == 1 and all(p%d != 0 for d in range(2, 1 + int(p**.5)))
        for values in read_values(p,group,tau_id,labels,8,repeated,third_sign):
            tested += 1
            survivors = [(i,j,k) for i,j,k in survivors if values[i]*values[j]*values[k]%p == 1]
            if set(survivors) == expected:
                break
        if set(survivors) == expected:
            break
    print(group, tau_id, 'samples', tested, 'survivors:', [[labels[i] for i in t] for t in survivors])
    return set(survivors), expected, labels

if __name__ == '__main__':
    for group, menu in (('flex', range(3)), ('two', range(4))):
        for tau_id in menu:
            actual, baseline, _ = sieve(group,tau_id)
            assert actual == baseline
            for repeated in (-1,1):
                if tau_id == 0 and repeated == -1:
                    continue
                for third_sign in (-1,1):
                    actual, _, labels = sieve(group,tau_id,repeated,third_sign)
                    assert actual and all(labels[i][0] != 2 for t in actual for i in t)
