"""Finish the larger algebraic census and certify its rank-three bases."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as Q
from itertools import combinations
import json
from math import isqrt
from pathlib import Path

from check_table import counts, height_upper, literal_count, rows, signed_slice_count
from higher_ranks import direct_nullity
from search import add, square


def certify_basis(n, basis):
    assert len(basis) == 3
    points = [tuple(map(Q,p)) for p in basis]
    product = Q(1)
    for x, y in points:
        assert y*y == x*x*x - n*n*x and y != 0
        product *= height_upper(n, x)
    # No nonzero binary combination is in 2E(Q)+E(Q)[2]. A putative
    # relation in the torsion-free quotient can be made primitive.
    for count in (1, 2, 3):
        for selected in combinations(points, count):
            point = None
            for other in selected:
                point = add(n, point, other)
            for torsion in (None, (Q(0), Q(0)), (Q(n), Q(0)), (Q(-n), Q(0))):
                translated = add(n, point, torsion)
                assert translated is not None
                assert not all(square(translated[0]+shift) for shift in (-n,0,n))
    mu = Q(2, 3)*(Q(n.bit_length()-1, 8)+Q(5,16))
    upper = 2*product/mu**3  # Hermite gamma_3^3 = 2.
    assert upper < 31**2
    return str(upper)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pari",type=Path,nargs="+")
    parser.add_argument("--gaps",action="store_true")
    parser.add_argument("--derivatives",type=Path)
    parser.add_argument("--table",type=Path)
    parser.add_argument("--bases",type=Path)
    args = parser.parse_args()
    data = sorted(row for path in args.pari for row in rows(path))
    expected = [n for n in range(5001,20001) if all(n%(k*k) for k in range(2,isqrt(n)+1))]
    assert expected == [r[0] for r in data]
    if args.gaps:
        print(*(n for n,_,_,lo,hi,_,_ in data if lo==1 and hi>1))
        return
    root = Path(__file__).parent
    known = list(map(json.loads,(root/"ranks-5000.jsonl").read_text().splitlines()))
    hybrid = [row for row in known if row["rank"]==3]
    for row in hybrid:
        assert certify_basis(row["n"],row["basis"]) == row["index_sq_upper"]
    checks = list(map(json.loads,args.derivatives.read_text().splitlines()))
    analytic = {case["n"]:case for case in checks}
    assert len(analytic)==len(checks)
    needed = {n for n,_,_,lo,hi,_,_ in data if lo==1 and hi>1}
    assert set(analytic)==needed
    ranges = Counter((r["rank"],r["rank"]) for r in known)
    with args.table.open("w") as f:
        out = csv.writer(f,lineterminator="\n")
        out.writerow(["n","rank_lower","rank_upper","pari_lower","pari_upper","monsky","sign","cassels",
                      "tunnell_8","tunnell_32","certificate"])
        for r in known:
            t = r["tunnell"] or ("","")
            out.writerow([r["n"],r["rank"],r["rank"],r["pari_lower"],r["pari_upper"],
                          r["monsky"],r["root_number"],r["cassels"],*t,"part2"])
        for n,nu,sign,lo,hi,correction,basis in data:
            assert direct_nullity(n)==nu and hi==nu-correction
            lower,upper = lo,hi
            t = ("","")
            method = "descent"
            if lo==0<hi:
                t = counts(n,signed_slice_count)
                if n<=5200:
                    assert t==counts(n,literal_count)
                if t[0]!=2*t[1]:
                    upper=0
                    method="tunnell"
            if n in analytic:
                a = analytic[n]
                assert sign==a["root_number"]==-1
                assert a["derivative_lower_times_1e9"]>0 and a["direct_coefficient_count"]==256
                upper=1
                method="derivative"
            if upper>=3:
                assert lower==upper==3,(n,lower,upper)
                hybrid.append(dict(n=n,rank=3,lower=3,upper=3,pari_lower=lo,pari_upper=hi,
                                   monsky=nu,cassels=correction,root_number=sign,tunnell=None,
                                   basis=basis,index_sq_upper=certify_basis(n,basis)))
            assert lower<=upper
            ranges[lower,upper]+=1
            out.writerow([n,lower,upper,lo,hi,nu,sign,correction,*t,method])
    args.bases.write_text("".join(json.dumps(r,separators=(",",":"))+"\n" for r in hybrid))
    print("rank intervals",dict(sorted(ranges.items())))
    print("rank three",*(r["n"] for r in hybrid))


if __name__=="__main__":
    main()
