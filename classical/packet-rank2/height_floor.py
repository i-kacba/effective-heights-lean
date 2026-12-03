"""Exact finite check for the 0.074 height floor using the diagonal correction."""
from math import gcd

def double(n, d):
    a = n * (n - 8*d)**3
    b = 64*d * (n + d)**3
    g = gcd(a, b)
    return a//g, b//g

def main():
    # log 36 > 6*(.074+.5216), so the retained heights have max <= 35.
    # Exceptional t=0,-1,8,-4 has finite doubling orbit.
    cases = 0
    shortest = None
    for d in range(1,36):
        for n in range(-35,36):
            if gcd(n,d) != 1 or (d == 1 and n in (0,-1,8,-4)):
                continue
            u,v = n,d
            for _ in range(5):
                u,v = double(u,v)
            bits = max(abs(u),abs(v)).bit_length()
            # log 2 > .69. Clear denominators in
            # ((bits-1)*.69/6-.5216)/4**5 > .074.
            assert (bits-1)*6900 > 6*(5216+740*4**5), (n,d,bits)
            cases += 1
            if shortest is None or bits < shortest[0]:
                shortest = (bits,n,d)
    print(cases, shortest)

if __name__ == "__main__":
    main()
