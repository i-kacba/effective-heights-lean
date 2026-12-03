"""Assign the mixed doubling branches to their packet root factors."""

from pathlib import Path
from runpy import run_path

from reference_sieve import finite_data, reference_points


def evaluation(polynomial,roots,prime):
    a,b,c=roots
    return sum(int(coeff)*pow(a,i,prime)*pow(b,j,prime)*pow(c,k,prime)
               for (i,j,k),coeff in polynomial.terms())%prime


if __name__ == '__main__':
    module=Path(__file__).resolve().parents[1]/'packet-rank2'/'relations.py'
    packet=run_path(str(module))
    x,y=packet['combine']((1,1,-2))
    factors={}
    for order,polynomial in ((1,x.denom),(2,y.numer)):
        factors[order]=[f.clear_denoms(convert=True)[1] for f,_ in packet['pieces'](polynomial)]
    assert sorted(f.total_degree() for f in factors[1]) == [1,4]
    assert sorted(f.total_degree() for f in factors[2]) == [6,12]
    prime=601
    data=finite_data(prime,'two')
    assert data is not None
    for shift in range(4):
        group=factors[2 if shift else 1]
        for phase in range(3):
            for u,v,q in reference_points(prime,'two',shift,f'double+{phase}',data):
                # The doubled mark is U and its reciprocal abscissa is c.
                roots=tuple(pow(point[0],-1,prime) for point in (v,q,u))
                matching=[f.total_degree() for f in group if evaluation(f,roots,prime)==0]
                if len(matching)!=1:
                    continue
                expected=(6 if phase==0 else 12) if shift else (1 if phase==0 else 4)
                assert matching == [expected], (phase,shift,matching)
                print(f'phase {phase}, shift {shift}: root degree {matching[0]}')
                break
            else:
                raise AssertionError((phase,shift))
