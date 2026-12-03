"""Certify central derivatives and search the remaining rank-one covers."""

import argparse
import csv
from fractions import Fraction
import json
from math import isqrt, lcm
import subprocess
from time import perf_counter

from flint import arb, ctx, fmpq_poly

from cube_class_search import ceiling, exact_points, saturate
from cube_height_search import height_interval
from cube_part4 import prefilter, scalene_packets


def pari(gp, body, timeout=90):
    source = (
        "default(nbthreads,1);\n"
        "default(parisizemax,384000000);\n"
        "default(factor_proven,1);\n"
        + body + "\nquit;\n"
    )
    run = subprocess.run([gp, "-fq"], input=source, capture_output=True,
                         text=True, check=True, timeout=timeout)
    if not run.stdout.strip() or any(
        line.lstrip().startswith("***") and "Warning:" not in line
        for line in run.stderr.splitlines()
    ):
        raise ValueError(run.stderr.strip())
    return json.loads(run.stdout)


def derivative(gp, d):
    """Rigorous enclosure given modularity and the weight-two functional equation."""
    data = pari(gp, f"""
E=ellinit([0,0,0,0,{16*d}]); N=ellglobalred(E)[1]; w=ellrootno(E);
M=2*(sqrtint(N)+1);
print([N,w,M,ellan(E,M),Str(ellbsd(E))]);
""")
    conductor, sign, terms, coefficients, bsd_factor = data
    if sign != -1 or len(coefficients) != terms or coefficients[0] != 1:
        raise ValueError("unexpected sign or missing coefficients")
    ctx.prec = 96
    alpha = 2 * arb.pi() / arb(conductor).sqrt()
    partial = sum(((an * (alpha*n).expint(1))/n
                   for n, an in enumerate(coefficients, 1) if an), arb(0))
    tail = 4 * (-(terms+1)*alpha).exp() / (alpha*(terms+1)*(1-(-alpha).exp()))
    value = 2*partial + arb(0, tail.upper())
    scale = 10**9
    lower = int((value*scale).lower().floor().unique_fmpz())
    upper = int((value*scale).upper().ceil().unique_fmpz())
    if lower <= 0 <= upper:
        raise ValueError(f"{d}: insufficient derivative precision")
    return {
        "d": d, "conductor": conductor, "root_number": sign, "terms": terms,
        "derivative_lower_times_1e9": lower, "derivative_upper_times_1e9": upper,
        "bsd_regulator_estimate": str((value/arb(bsd_factor)).mid().str(7, radius=False)),
    }


def cover_point(gp, k, bound, timeout, parameter):
    """Look for a point on any of PARI's explicit 2-cover models."""
    search_polynomial, recover = {
        "original": ("q", ""),
        "reciprocal": ("x^4*subst(q,x,1/x)", "Q=[1/Q[1],Q[2]/Q[1]^2];"),
        "shifted_reciprocal": ("x^4*subst(q,x,(x+1)/x)", "Q=[1+1/Q[1],Q[2]/Q[1]^2];"),
    }[parameter]
    return pari(gp, f"""
E=ellinit([0,0,0,0,{k}]);
bound={bound};
found=[]; covers=ell2cover(ellrankinit(E));
{{
for(i=1,#covers,
  my(cover=covers[i], q=cover[1], M=cover[2], hits=hyperellratpoints({search_polynomial},bound,1));
  if(#hits,
    my(Q=hits[1], P);
    {recover}
    P=substvec(M,[x,y],Q);
    if(ellisoncurve(E,P) && !ellorder(E,P),
      found=[apply(z->Str(z),P),apply(z->Str(z),Q),Str(q)];
      break
    )
  )
);
}}
print(found);
""", timeout)


def good_primes(gp, k):
    return pari(gp, f"""
K={k}; p=nextprime(2^60); G=List();
{{
while(#G<3,
  if(kronecker(K,p)==1 && isprime(p),
    listput(G,[p,lift(sqrt(Mod(K,p)))])
  );
  p=nextprime(p+1)
);
}}
print(Vec(G));
""")


def certificate_for_point(gp, k, point, helper):
    if point[1]**2 != point[0]**3 + k:
        raise ValueError("point failed the exact curve equation")
    _, initial_upper = height_interval(k, point[0])
    index = isqrt(initial_upper // Fraction(37, 500))
    basis = saturate(k, [point], index+1, gp)
    if len(basis) != 1 or not basis[0] or basis[0][1]**2 != basis[0][0]**3+k:
        raise ValueError("unexpected saturation output")
    generator = basis[0]
    lo, hi = height_interval(k, generator[0])
    if lo <= 0:
        raise ValueError("could not certify positive generator height")
    indices = [(n,) for n in range(-74,75)]
    diagnostics = {}
    active = prefilter(indices, basis, [None], good_primes(gp,k), k, helper, diagnostics)
    packet_count = scalene_packets(k, exact_points(active,basis,[None]))
    return {
        "generator": list(map(str, generator)),
        "height_lower": str(lo), "height_upper": str(hi),
        "initial_index_upper": index, "saturated_at_primes_below": index+1,
        "index_box": [-74,74], "packet_survivors": len(active),
        "positive_scalene_packets": packet_count,
        "h0": (ceiling(75**2*lo)-1 if packet_count == 0 else None),
    }


def search_covers(gp, d, bound, timeout, helper, models, parameter):
    k = 16*d
    row = {"d": d, "cover_bound": bound, "status": "no_generator", "attempts": []}
    constants = {"original": (k,), "companion": (-27*k,), "both": (k,-27*k)}
    for model in constants[models]:
        started = perf_counter()
        try:
            hit = cover_point(gp, model, bound, timeout, parameter)
        except subprocess.TimeoutExpired:
            hit = None
        row["attempts"].append({"constant": model, "seconds": round(perf_counter()-started,4),
                                "result": "timeout" if hit is None else "empty" if not hit else "point"})
        if not hit:
            continue
        point = tuple(map(Fraction, hit[0]))
        if model != k:
            x, y = point
            point = ((x**3+4*model)/(9*x**2), y*(x**3-8*model)/(27*x**3))
        row.update(certificate_for_point(gp, k, point, helper))
        row.update({"status": "saturated_generator", "cover_model": model, "cover": hit[2],
                    "cover_point": hit[1], "point_before_saturation": list(map(str,point))})
        break
    return row


def cover_height_cap(numerator, denominator, x_bound):
    """Bound the parameter height from Bezout identities for both affine charts."""
    integer_scale = lcm(*(x.denominator for x in numerator + denominator))
    top = [int(x*integer_scale) for x in numerator]
    bottom = [int(x*integer_scale) for x in denominator]
    identities = []
    for a, b in ((top,bottom),(top[::-1],bottom[::-1])):
        f, g = fmpq_poly(a), fmpq_poly(b)
        one, u, v = f.xgcd(g)
        if one != 1 or u*f+v*g != 1 or max(u.degree(),v.degree())>3:
            raise ValueError("could not certify degree-four covering map")
        identities.append(list(map(lambda x: Fraction(str(x)), list(u)+list(v))))
    common = lcm(*(x.denominator for ident in identities for x in ident))
    norm = max(sum(int(abs(x)*common) for x in ident) for ident in identities)
    return isqrt(isqrt(x_bound*norm)), common, norm


def finite_exclusion(gp, d):
    """Exclude h0=64 using the unique nonzero quadratic Kummer coset."""
    k = 16*d
    data = pari(gp, f"""
E=ellinit([0,0,0,0,{k}]); S=ellrankinit(E);
if(#S[3]!=1 || #S[3][1]!=10 || poldegree(S[3][1].pol)!=3 || !bnfcertify(S[3][1]),error("actual cubic descent field not certified"));
C=ell2cover(S);
if(#C!=1 || elltors(E)[1]!=1,error("unexpected Selmer dimension or torsion"));
R=C[1][1]; F=C[1][2][1]*y^2;
if(poldegree(R)!=4 || issquare(pollead(R)),error("possible point over infinity"));
if(poldegree(F)>4,error("unexpected abscissa map"));
w(q)=apply(z->Str(z),vector(5,i,polcoef(q,i-1)));
print([w(R),w(F),Str(R),Str(S[3][1].pol)]);
""")
    den, num, quartic, polynomial = data
    ctx.prec = 96
    bound = (arb(72*abs(k)).root(3)*(arb(128)/9).exp()).upper().ceil().unique_fmpz()
    cap, common, norm = cover_height_cap(list(map(Fraction,num)), list(map(Fraction,den)),
                                        int(bound))
    points = pari(gp, f"print(apply(v->apply(z->Str(z),v),hyperellratpoints({quartic},{cap+1},1)));")
    return {
        "d": d, "status": "excluded_at_height_64" if not points else "inconclusive",
        "h0": 64 if not points else None, "cover_coefficients": den,
        "numerator_coefficients": num, "descent_polynomial": polynomial,
        "naive_x_height_upper": int(bound), "bezout_common": common, "bezout_norm": norm,
        "cover_height_cap": cap, "cover_search_points": points,
    }


def requested_classes(table, classes):
    with open(table) as csv_table:
        remaining = {int(row["d"]) for row in csv.DictReader(csv_table)
                     if row["rank_status"] == "certified_at_most_one"}
    if classes and not set(classes) <= remaining:
        raise ValueError("requested a curve outside the missing-generator list")
    return classes or sorted(remaining, key=lambda d: (abs(d), d))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("derivative","covers","finite"), nargs="?", default="derivative")
    parser.add_argument("--table", required=True)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--classes", nargs="+", type=int)
    parser.add_argument("--bound", type=int, default=2_000_000)
    parser.add_argument("--timeout", type=int, default=45)
    parser.add_argument("--helper")
    parser.add_argument("--model", choices=("both","original","companion"), default="both")
    parser.add_argument("--parameter", choices=("original","reciprocal","shifted_reciprocal"),
                        default="original")
    args = parser.parse_args()
    for d in requested_classes(args.table, args.classes):
        started = perf_counter()
        if args.stage == "derivative":
            row = derivative(args.gp, d)
            row["derivative_seconds"] = round(perf_counter()-started, 4)
        elif args.stage == "covers":
            row = search_covers(args.gp,d,args.bound,args.timeout,args.helper,args.model,
                                args.parameter)
            row["cover_search_seconds"] = round(perf_counter()-started, 4)
        else:
            row = finite_exclusion(args.gp,d)
        print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
