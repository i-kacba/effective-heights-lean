#!/usr/bin/env python3
"""List split quotient orbits with the explicit boundary divisor."""

import json
from itertools import combinations_with_replacement, product


def rows():
    return [a for a in product(range(5), repeat=3) if a <= a[::-1]
            and sum(max(0, 2*w-1)**2 for w in a) < 64
            < sum((2*w+1)**2 for w in a)]


def cross(a):
    return a[0]*a[1] + a[0]*a[2] + a[1]*a[2]


def witness(a, b):
    """Return (z-multiplicity, t-multiplicity, cell loads, height constant)."""
    A = [w*w-1 for w in a]
    B = [w*w-1 for w in b]
    budget = sum(A)+sum(B)
    options = []
    for x in range(cross(b), budget+1):
        for y in range(cross(a), budget-x+1):
            p = budget-x-y
            left = [max(0, v-x) for v in A]
            right = [max(0, v-y) for v in B]
            if max(sum(left), sum(right)) > p:
                continue
            left[0] += p-sum(left)
            right[0] += p-sum(right)
            cells = [[0]*3 for _ in range(3)]
            for i, j in product(range(3), repeat=2):
                cells[i][j] = min(left[i], right[j])
                left[i] -= cells[i][j]
                right[j] -= cells[i][j]
            assert not any(left+right)
            # 2(h_L-h_M) >= -constant * log 2. Denominator here is 3.
            constant3 = 6*p + 5*(sum(w == 0 for w in a+b)) + 13*(cross(a)+cross(b))
            options.append((constant3,x,y,cells))
    return min(options) if options else None


def main():
    menu = rows()
    assert len(menu) == 30
    counts = [0,0]
    maximum = 0
    below_reported_search_scale = 0
    for a,b in combinations_with_replacement(menu, 2):
        cert = witness(a,b)
        counts[cert is None] += 1
        if cert:
            constant3,x,y,cells = cert
            maximum = max(maximum,constant3)
            below_reported_search_scale += 2**(2*constant3+3) < 10**45
            print(json.dumps({"a":a,"b":b,"z":x,"t":y,"cells":cells,
                              "log_e_over_log_2":f"{2*constant3+3}/3"}))
        else:
            print(json.dumps({"a":a,"b":b,"status":"no witness in this construction"}))
    print(json.dumps({"rows":len(menu),"certified":counts[0],"remaining":counts[1],
                      "max_log_e_over_log_2":f"{2*maximum+3}/3",
                      "below_reported_search_scale":below_reported_search_scale}))


if __name__ == "__main__":
    main()
