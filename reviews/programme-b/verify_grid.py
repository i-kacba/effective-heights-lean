"""Independent recomputation of the 399 five-mark records of barrier/programme-b/grid_samples.csv.

Only the two primitive packet triples per record are taken from the CSV. Marks, the sextic scale,
Gram matrices (PARI ellheight / 2 at 80 digits) and lattice minima (PARI qfminim) are recomputed
here without the author's code, and h, mu, h/mu are compared with the CSV columns.
Run from the repository root:  GP=/path/to/gp nice -n 19 python3 reviews/programme-b/verify_grid.py
"""
import csv
import os
import subprocess
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).parents[2] / "barrier/programme-b/grid_samples.csv")))
prog = [
    "default(nbthreads,1); default(realprecision,80);",
    "sixpart(D)=my(f=factor(abs(D)));prod(i=1,#f~,f[i,1]^(f[i,2]\\6));",
    "mk(l)={my(a=l[1],b=l[2],c=l[3],A=a^3,B=b^3,C=c^3,D=(A-B-C)^2-4*B*C,s=sixpart(D));"
    "[D/s^6,[[4*b*c/s^2,4*(A-B-C)/s^3],[4*c*a/s^2,4*(B-C-A)/s^3],[4*a*b/s^2,4*(C-A-B)/s^3]]]};",
    "rec(l1,l2)={my(p=mk(l1),q=mk(l2),E,P,G,m);if(p[1]!=q[1],error(\"class\"));"
    "E=ellinit([0,0,0,0,16*p[1]]);P=Set(concat(p[2],q[2]));if(#P!=5,error(\"marks\"));"
    "if(#select(x->!ellisoncurve(E,x),P),error(\"curve\"));"
    "G=matrix(5,5,i,j,ellheight(E,P[i],P[j])/2);m=qfminim(G,,,2)[2];"
    "printf(\"%.15f %.15f\\n\",vecmax(vector(5,i,G[i,i])),m)};",
]
for r in rows:
    l1 = "[" + ",".join(r["line1"].split()) + "]"
    l2 = "[" + ",".join(r["line2"].split()) + "]"
    prog.append(f"rec({l1},{l2});")
out = subprocess.run([os.environ.get("GP", "gp"), "-fq"], input="\n".join(prog) + "\n",
                     capture_output=True, text=True, check=True)
if "***" in out.stderr:
    raise SystemExit(out.stderr)
vals = [tuple(map(float, line.split())) for line in out.stdout.splitlines()]
assert len(vals) == len(rows) == 399
worst = 0.0
ratios = []
for r, (h, mu) in zip(rows, vals):
    worst = max(worst, abs(h - float(r["h"])), abs(mu - float(r["mu"])), abs(h / mu - float(r["ratio"])))
    ratios.append(h / mu)
print("records", len(rows), "max abs deviation from CSV (h, mu, ratio):", worst)
print("h/mu min %.6f max %.6f" % (min(ratios), max(ratios)))
