"""Convert the --emit-polynomial output of cayley_resultant.py into PARI input (one
coefficient vector in d per power of x, avoiding a deeply nested sum).
Usage: python3 part3_topari.py emitted.txt fpoly.gp"""
import re, sys
text = open(sys.argv[1]).read().split("POLYNOMIAL_BEGIN\n")[1].split("\nPOLYNOMIAL_END")[0]
terms = re.findall(r'([+-]?)\s*(\d*)\*?(x(?:\^(\d+))?)?\*?(d(?:\^(\d+))?)?(?=\s*[+-]|\s*$)', text.replace(" ", ""))
coef = {}
n = 0
for sign, c, xs, xe, ds, de in terms:
    if not (c or xs or ds):
        continue
    val = int(c) if c else 1
    if sign == "-":
        val = -val
    i = (int(xe) if xe else 1) if xs else 0
    j = (int(de) if de else 1) if ds else 0
    coef[(i, j)] = coef.get((i, j), 0) + val
    n += 1
print(f"\\\\ {n} terms parsed", file=sys.stderr)
maxi = max(i for i, _ in coef)
out = ["Fx = vector(%d);" % (maxi + 1)]
for i in range(maxi + 1):
    js = [j for (ii, j) in coef if ii == i]
    if not js:
        out.append(f"Fx[{i+1}] = 0;")
        continue
    mj = max(js)
    vec = [str(coef.get((i, j), 0)) for j in range(mj, -1, -1)]
    out.append(f"Fx[{i+1}] = Pol([" + ",".join(vec) + "], 'd);")
out.append("f = sum(i = 1, #Fx, Fx[i] * x^(i-1));")
open(sys.argv[2], "w").write("\n".join(out) + "\n")
