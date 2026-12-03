"""Checks for the synthesis report (commit fe76ecc).  Run: nice -n 19 python3 -B syn_check.py
Recomputes Programme B's packing envelope e(Z) from its definition in INSTANCES.md 2.1:
  e(Z) = 4 log(3 N(Z)) / t,  t = log Z,
  N(Z) = max over cubefree m <= Z^3 of 6 (1 + 2 sqrt((t + 0.136)/M+(log m)))^(6 + 4 omega(m)),
  M+(u) = max(0.2965, u/9 - 0.496).
For fixed omega the term is largest at the smallest m, i.e. at the primorial; scan all primorials
(and m = 1) with log m <= 3t.  Small memory: a bytearray sieve to the needed bound.
Also rechecks the Corollary 7 thresholds and the h >= 192 margin of Corollary 6.
"""
from math import log, sqrt, isqrt

ok = True


def check(c, msg):
    global ok
    if not c:
        ok = False
        print("FAIL:", msg)


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return (i for i in range(2, n + 1) if s[i])


def envelope(t):
    Mp = lambda u: max(0.2965, u / 9 - 0.496)
    best_log, best_w, u, w = None, 0, 0.0, 0
    # m = 1
    val = log(6) + 6 * log(1 + 2 * sqrt((t + 0.136) / Mp(0.0)))
    best_log, best_w = val, 0
    bound = int(3.2 * t) + 100          # theta(x) ~ x, so primes up to ~3t suffice
    for p in primes_upto(bound):
        if u + log(p) > 3 * t:
            break
        u += log(p)
        w += 1
        val = log(6) + (6 + 4 * w) * log(1 + 2 * sqrt((t + 0.136) / Mp(u)))
        if val > best_log:
            best_log, best_w = val, w
    e = 4 * (log(3) + best_log) / t
    return e, best_w


print("== e(Z) from the definition ==")
for t in (10, 100, 1000, 10**4, 10**5, 10**6):
    e, w = envelope(t)
    print(f"log Z = {t:>8}: worst omega = {w:>7}, e(Z) = {e:.4f}")
    if t == 1000:
        check(abs(e - 10.54) < 0.01, "e at 1e3")
    if t == 10**6:
        check(abs(e - 5.19) < 0.01, "e at 1e6")

print("\n== Pair thresholds (from the refereed height constants) ==")
L, U = log(8) / 6, log(4) / 6
A1, A2 = (log(12) + log(9)) / 6, log(72) / 6 + log(2) / 12
print(f"Cor 7, h>=32,  log|d|>=h/2: margin h/8-9L-U at 32 = {32/8-9*L-U:.4f}; threshold {8*(9*L+U):.3f}")
print(f"Cor 7, h>=16,  log|d|>=h  : margin h/8-4L-U at 16 = {16/8-4*L-U:.4f}; threshold {8*(4*L+U):.3f}")
print(f"Cor 6, h>=192, log|d|>=3h/2: margin h/24-9A2-A1 at 192 = {192/24-9*A2-A1:.4f}; threshold {24*(9*A2+A1):.3f}")
check(32 / 8 - 9 * L - U > 0 and 16 / 8 - 4 * L - U > 0 and 192 / 24 - 9 * A2 - A1 > 0, "pair thresholds")

print("\nPASS" if ok else "\nFAIL")
