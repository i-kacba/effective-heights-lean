"""Referee check of the PART4 index bound: all nonzero integer triples (n_a, n_b, n_c), |n| <= 300,
satisfying for every i (with {j,k} the other two)
    n_j n_k - n_i^2 <= 26   and   -2 n_j n_k - n_i^2 <= 67,
other than n_a = n_b = n_c. These are the integer forms of the Gram inequalities with
g >= 0.074: (2*0.522 + 2.825)/2/0.074 = 26.14 and (0.522 + 4.504)/0.074 = 67.92."""
import itertools
print("constants:", (2 * 0.522 + 2.825) / 2 / 0.074, (0.522 + 4.504) / 0.074)
B = 300
mx, arg, count = 0, None, 0
rng = [n for n in range(-B, B + 1) if n]
for a in rng:
    for b in rng:
        if a * b - 0 > 0 and False:
            pass
        for c in rng:
            if a == b == c:
                continue
            ok = True
            for i, j, k in ((a, b, c), (b, a, c), (c, a, b)):
                if j * k - i * i > 26 or -2 * j * k - i * i > 67:
                    ok = False
                    break
            if ok:
                count += 1
                m = max(abs(a), abs(b), abs(c))
                if m > mx:
                    mx, arg = m, (a, b, c)
print(f"solutions with |n| <= {B}: {count}; largest |n| = {mx} at {arg}")
