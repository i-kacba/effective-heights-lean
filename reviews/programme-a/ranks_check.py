"""Referee check for claim 5: independent replay of every rank certificate in
ranks.csv, through PARI's number-field machinery instead of the author's
"cube root mod p" shortcut.

For each record: K = Q(t), t^3 = m (m the missing cube value); the hole root is
t, all other roots are rational integers.  For every listed prime p the script
takes the unique degree-one prime ideal above p (asserted), reduces the nine
marks through nfmodpr, checks #E(F_p) = p + 1 with 7 | p + 1 by ellcard, maps
to the 7-part and takes discrete logarithms.  The nine rows must have rank 9
mod 7.  For the listed torsion prime p0 it checks p0 prime to 6 * B * m and
7 not dividing #E(F_p0) (ellcard), at a degree-one prime above p0.

Usage (from this folder): python3 ranks_check.py [limit]
"""

import csv
import sys

import cypari2

pari = cypari2.Pari()
pari.allocatemem(256 * 10**6)
SRC = "../../barrier/programme-a/"

pari('read("ranks_cert.gp")')


def grid(line):
    """additive-layout roots -> semi-magic grid, same index map as ranks.gp"""
    h = [line[0:3], line[3:6], line[6:9]]
    return [[h[(i + j) % 3][(i - j) % 3] for j in range(3)] for i in range(3)]


def records():
    files = {"archive227": "archive.csv", "archive400": "archive400.csv", "small": "small.csv"}
    data = {}
    for cohort, name in files.items():
        with open(SRC + name, newline="") as stream:
            for row in csv.reader(stream):
                data[(cohort, int(row[0]))] = list(map(int, row[1:]))
    with open(SRC + "ranks.csv", newline="") as stream:
        for row in csv.DictReader(stream):
            key = (row["cohort"], int(row["id"]))
            primes = [int(x) for x in row["rank_primes"].strip("[]").split(",")]
            yield key, data[key], primes, int(row["no_7_torsion_prime"]), row


limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
count = failures = 0
for key, roots, primes, p0, row in records():
    g = grid(roots)
    m = -next(x for r in g for x in r if x < 0)
    gp_g = "[" + ";".join(",".join(map(str, r)) for r in g) + "]"
    full, rat, nrat, tors_ok, _ = pari(f"cert({gp_g}, {m}, {primes}, {p0})")
    ok = int(full) == 9 and int(rat) == 5 and int(nrat) == 5 and bool(tors_ok)
    ok &= int(row["full_lower_rank"]) == 9 and int(row["rational_lower_rank"]) == 5
    count += 1
    failures += not ok
    if not ok:
        print("FAIL", key, full, rat, nrat, tors_ok)
    if limit and count >= limit:
        break
print(f"records checked: {count}; failures: {failures}")
