"""Independent checks of Delta = 4 boards through Cayley readings and line norms (witness and real survivor).

Witness (packet order): V, 2V, U | U+3V, 2(U+V), U+V | 2(U+2V), 2U+3V, U+2V.
Unknown readings w = (y+1)/(y-1) on y^2 = x^3 + 1:  a = w(U), b = w(V), c = w(U+V), d = w(U+2V),
e = w(U+3V), g = w(2U+3V), and B2 = F(b), C2 = F(c), D2 = F(d) with F(z) = (2z-1)^3/(z(2-z)^3) (doubling).
Necessary conditions:
  * the six packet products of readings equal 1;
  * for every relation P + Q + R = O among marks (all affine), collinearity x_P(y_Q - y_R) + ... = 0; its norm over the
    cube roots of the abscissae, (A1 + A2 + A3)^3 - 27 A1 A2 A3 with A1 = (y_P^2 - 1)(y_Q - y_R)^3 etc., vanishes.
All readings are invertible and different from 1 on the chart (Rabinowitsch variable).  An empty scheme over Q
proves that the witness has no point on the marked affine chart over the algebraic closure.
Real survivor, in a basis of its lattice: 2(U+V), U, U+2V | -2V, U, -(U+V) | -(2U+3V), 2(U+2V), 2V.
Run: python part4_witness_cayley.py [prime] [witness|survivor]   (prime 0 = characteristic zero; SINGULAR env var)
"""
import os
import subprocess
import sys

SING = os.environ.get("SINGULAR", "Singular")
prime = int(sys.argv[1]) if len(sys.argv) > 1 else 0
board = sys.argv[2] if len(sys.argv) > 2 else "witness"

reads = ["a", "b", "c", "d", "e", "g", "B2", "C2", "D2"]
Y = {r: f"(({r})+1)" for r in reads}          # numerator of y
W = {r: f"(({r})-1)" for r in reads}          # denominator of y

def norm_condition(p, q, r, signs):
    """P + Q + R = O with readings p, q, r and ordinate signs (y of R may be negated)."""
    # y_i = s_i * N_i / D_i ; clear denominators: Y_i := s_i N_i, with common factor D_i
    sp, sq, sr = signs
    yp, yq, yr = (f"({sp})*{Y[p]}", W[p]), (f"({sq})*{Y[q]}", W[q]), (f"({sr})*{Y[r]}", W[r])
    def ydiff(u, v):   # (y_u - y_v) * D_u * D_v
        return f"(({u[0]})*({v[1]}) - ({v[0]})*({u[1]}))"
    def ysq1(u):       # (y_u^2 - 1) * D_u^2 = N^2 - D^2
        return f"(({u[0]})^2 - ({u[1]})^2)"
    # A1 = (y_p^2-1)(y_q-y_r)^3 scaled by D_p^2 (D_q D_r)^3; common scale D_p^2 D_q^2 D_r^2 * D_p D_q D_r ... use
    # homogeneous scaling: multiply A1 by D_p^3 ... make all three terms carry D_p^3 D_q^3 D_r^3 * D_p^-1 etc.
    A1 = f"({ysq1(yp)})*({ydiff(yq, yr)})^3*({yp[1]})"
    A2 = f"({ysq1(yq)})*({ydiff(yr, yp)})^3*({yq[1]})"
    A3 = f"({ysq1(yr)})*({ydiff(yp, yq)})^3*({yr[1]})"
    return f"({A1}+{A2}+{A3})^3 - 27*({A1})*({A2})*({A3})"

eqs = []
DOUBLING = (("B2", "b"), ("C2", "c"), ("D2", "d"))
if board == "witness":
    # slots: V, 2V, U | U+3V, 2(U+V), U+V | 2(U+2V), 2U+3V, U+2V   (a product of readings per packet)
    packets = [("b", "B2", "a"), ("e", "C2", "c"), ("D2", "g", "d"),
               ("b", "e", "D2"), ("B2", "C2", "g"), ("a", "c", "d")]
    relations = [  # (P, Q, R) with P + Q + R = O, R the negative of a mark (sign -1)
        ("a", "b", "c"), ("c", "b", "d"), ("d", "b", "e"), ("c", "d", "g"),
        ("a", "B2", "d"), ("e", "a", "g"), ("g", "b", "D2"), ("C2", "b", "g"),
    ]
else:
    # real survivor in a basis of its lattice (referee's HNF):
    # slots: 2(U+V), U, U+2V | -2V, U, -(U+V) | -(2U+3V), 2(U+2V), 2V
    # readings: F(c), a, d | 1/F(b), a, 1/c | 1/g, F(d), F(b); packet products cleared of inverses
    packets = [("C2", "a", "d", ""), ("a", "", "", "B2*c"), ("D2", "B2", "", "g"),
               ("C2", "", "", "B2*g"), ("a", "a", "D2", ""), ("d", "B2", "", "c")]
    relations = [("a", "b", "c"), ("c", "b", "d"), ("c", "d", "g"), ("a", "B2", "d"),
                 ("C2", "b", "g"), ("g", "b", "D2")]   # V is not a mark; b = w(V) is still invertible
                                                        # and != 1 on the rank-two chart
    reads = ["a", "b", "c", "d", "g", "B2", "C2", "D2"]
    Y = {r: f"(({r})+1)" for r in reads}
    W = {r: f"(({r})-1)" for r in reads}
for pk in packets:
    if len(pk) == 3:
        x, y, z = pk
        eqs.append(f"{x}*{y}*{z} - 1")
    else:
        num = "*".join(v for v in pk[:3] if v) or "1"
        eqs.append(f"{num} - ({pk[3] or '1'})")
for r, src in DOUBLING:
    eqs.append(f"{r}*{src}*(2-{src})^3 - (2*{src}-1)^3")
for p, q, r in relations:
    eqs.append(norm_condition(p, q, r, (1, 1, -1)))
inv = "*".join(reads) + "*" + "*".join(W[r] for r in reads)
script = f"""LIB "elim.lib";
ring R = {prime},({",".join(reads)},RINV),dp;
ideal I = {", ".join(eqs)}, RINV*{inv} - 1;
I = std(I);
print("DIM " + string(dim(I)));
quit;
"""
out = subprocess.run([SING, "-q"], input=script, capture_output=True, text=True, timeout=7000).stdout
line = [l for l in out.splitlines() if l.startswith("DIM")]
print(f"{board} via Cayley readings and line norms, char {prime}:",
      line[0] if line else "no result: " + out[-400:], "(DIM -1 = no point on the affine chart)")
