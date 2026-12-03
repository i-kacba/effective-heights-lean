#!/usr/bin/env python3
"""Build the remaining norm-74 table from the certified descent data."""

import csv
from math import isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent


def read(name):
    with (HERE/name).open(newline="",encoding="ascii") as file:
        return list(csv.DictReader(file))


def profile(s):
    return tuple(map(int,s.strip("()").split(",")))


def t74():
    rows=read("chabauty-survivors-500.csv")
    inputs={tuple(int(r[k]) for k in ("left","middle","right")):r for r in read("two-support-74.csv")}
    previous={(r["placement"],int(r["a"]),int(r["b"])):r for r in read("two-support-500.csv")}
    certified_minimum={(0,5,7),(0,13,7),(0,7,17),(0,13,17),(0,17,7)}
    endpoint_p=(29,37,41,53,61)
    topics=[]
    for row in rows:
        if int(row["norm"])>74 or row["chabauty_status"]!="remaining after these descents":
            continue
        q=profile(row["profile"])
        a,b=int(row["a"]),int(row["b"])
        endpoint=row["placement"]=="endpoints"
        data=previous[row["placement"],a,b]
        witness=inputs[q]
        direct,reverse=(int(data[k]) for k in ("direct","reverse"))
        direct_sq=direct>=0 and isqrt(direct)**2==direct
        reverse_sq=reverse>=0 and isqrt(reverse)**2==reverse
        assert direct_sq or reverse_sq
        gQ=(a*a+b*b-2)//4-1
        pell=(q in {(0,5,1),(0,29,1)})
        if endpoint:
            c=isqrt(direct)
            assert c in endpoint_p and c*c==direct
            shape=f"endpoints of square progression with centre root {c}"
            e=(c-1)//4
            g=(e-1)//2
            factor=row["factor_degrees"]
            cheapest="Construct the two boundary-twisted CM factors and check for smaller quotients; otherwise obtain a certified rank bound before Chabauty."
            cost=f"Degree {e} norm-{c} factor, genus {g} over Q(i), restriction-of-scalars dimension {2*g}; ranks uncomputed."
        else:
            e=(a*a+b*b-2)//4
            g=(e-1)//2
            factor=f"{e}:1"
            if pell:
                shape="negative Pell profile"
                if q==(0,5,1):
                    cheapest="Refer the existing genus-five rational Chabauty proof; no duplicate computation."
                    cost="Genus 5 over Q, finished computation in profile-curves/PART2.md; awaits its review."
                else:
                    cheapest="Use the height author's 3-adic integral on the rational middle quotient."
                    cost="Genus 209 over Q; needs a certified Mordell–Weil span and an annihilating differential with unit constant term."
            else:
                shape="adjacent; rational direct boundary" if direct_sq else "adjacent; reversed boundary only"
                if not direct_sq:
                    cheapest="Extend the verified p≡3 mod 8 local lifts beyond 5000 or seek a global rank bound on the K quotient."
                    cost=f"168 such primes already checked; global degree {e}, genus {g} over Q(sqrt(2)) with uncomputed rank."
                else:
                    cheapest="Check small-prime strict charts and quotient symmetries; the next global step is a rank bound on the K quotient."
                    cost=f"Degree {e}, genus {g} over Q(sqrt(2)), restriction-of-scalars dimension {2*g}; no certified rank bound."
        if pell:
            q_status="least positive automorphism quotient (tail review)"
        elif q in certified_minimum:
            q_status="least positive automorphism quotient (profile-curves/PART3.md section 6)"
        else:
            q_status="explicit middle quotient; minimality unresolved"
        topics.append({
            "profile":row["profile"],"norm":row["norm"],"placement":row["placement"],
            "shape":shape,"pell":str(int(pell)),"direct_expression":str(direct),
            "reversed_expression":str(reverse),"square_boundary":
            ("endpoint mean" if endpoint else "direct" if direct_sq else "reversed only"),
            "first_unit":witness["descent_unit"],"first_descent":"passes through 5000, by the boundary proof when direct",
            "factor_degrees_with_multiplicities":factor,"root_genus":data["genus"],
            "smallest_computed_descent_genus":str(g),"Q_middle_quotient_genus":str(gQ),
            "Q_quotient_status":q_status,
            "genus_one_rank":"n/a",
            "next_step":cheapest,"cost":cost,
            "independent_result":row["independent_result"]})
    assert len(topics)==29
    assert sum(r["pell"]=="1" for r in topics)==2
    assert sum(r["placement"]=="endpoints" for r in topics)==5
    with (HERE/"remaining-two-support-74.csv").open("w",newline="",encoding="utf-8") as file:
        writer=csv.DictWriter(file,fieldnames=topics[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(topics)
    print("29 rows, including five endpoint rows and two negative Pell profiles.")


if __name__=="__main__":
    t74()

