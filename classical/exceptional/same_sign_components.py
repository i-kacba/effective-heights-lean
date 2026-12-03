"""Identify the order-two branches of the all-same unit packet on the root plane."""

from itertools import permutations

from reference_sieve import finite_data, reference_points


def symmetrised(roots, exponents, prime):
    return sum(pow(roots[0],i,prime)*pow(roots[1],j,prime)*pow(roots[2],k,prime)
               for i,j,k in set(permutations(exponents))) % prime


def root_factors(roots, prime):
    a,b,c=roots
    conic=a*a+b*b+c*c+a*b+a*c+b*c
    cubic=((a+b+c)*conic-a*b*c) % prime
    flex=sum(coefficient*symmetrised(roots,exponents,prime) for coefficient,exponents in (
        (1,(5,1,0)),(2,(4,2,0)),(3,(4,1,1)),(3,(3,3,0)),(5,(3,2,1)),(7,(2,2,2))))
    discriminant=(a**3-b**3-c**3)**2-4*b**3*c**3
    return cubic,(flex+discriminant)%prime


if __name__ == '__main__':
    prime=601
    data=finite_data(prime,'two')
    assert data is not None
    for phase in range(3):
        for shift in range(1,4):
            for points in reference_points(prime,'two',shift,f'same{phase}',data):
                roots=tuple(pow(point[0],-1,prime) for point in points)
                cubic,sextic=root_factors(roots,prime)
                if cubic==sextic==0:
                    continue
                assert (cubic==0) == (phase==0)
                assert (sextic==0) == (phase!=0)
                print(f'phase {phase}, shift {shift}: cubic {cubic}, sextic {sextic}')
                break
            else:
                raise AssertionError((phase,shift))
