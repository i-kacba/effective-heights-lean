#!/usr/bin/env python3
"""Referee's recomputation of the density certificate of squares/sector23/PART4.md, section 1.

Input: the per-prime rules written by part4_rules.gp (the referee's own pointwise computation), one
line  [p, M_p, [G_p], [B_p^+], [B_p^-]]  per odd prime up to 151. The rule at p is

    q survives p   iff   q mod M_p in G_p   or   q mod p in B_p^(delta_q),   delta_q = (-1)^((q-1)/2).

The density of the odd q that survive every rule of the menu is computed exactly by the Chinese
remainder theorem, written here independently of the authors' code:

  * all periods M_p have the form (divisor of BASE) * (1 or one "satellite" prime s of the menu);
  * conditionally on q mod BASE, the residues of q modulo the other primes are independent and
    uniform, so a prime that occurs in no period contributes  1  or  |B_p|/p,  and each satellite s
    contributes the average over q mod s of the product of the rules whose period contains s.

Checks: exact enumeration of a whole period for a small menu; a Monte Carlo estimate for the full
menu; and, when the sieve file of part4_first.gp is given, agreement of the rules with the direct
test for every odd q up to 3401.

Run from the repository root:
    python3 -B reviews/squares-sector23/part4_density.py RULES [SIEVE]
"""
import ast
import random
import sys
from fractions import Fraction
from math import gcd, lcm, prod

CLAIM_RESIDUE = Fraction(79404845200765574803072, 5640482801091953277107645)
CLAIM_DEEP = Fraction(4962802825047848425192, 512771163735632116100695)


def load(path):
    rules = {}
    for line in open(path):
        p, m, g, bp, bm = ast.literal_eval(line)
        rules[p] = (m, frozenset(g), {1: frozenset(bp), -1: frozenset(bm)})
    return rules


def survives(q, p, rule):
    m, g, b = rule
    return q % m in g or q % p in b[1 if q % 4 == 1 else -1]


def base_part(m):
    b = 1
    for ell in (2, 3, 5, 7):
        while m % ell == 0:
            m //= ell
            b *= ell
    return b, m


def structure(rules):
    """Split the menu: base, satellites, the tests attached to each satellite, the free tests."""
    base = lcm(4 * 3 * 5 * 7, *(base_part(m)[0] for m, _, _ in rules.values()))
    extra = {p: base_part(m)[1] for p, (m, _, _) in rules.items()}
    for p, e in extra.items():
        assert e == 1 or (e in rules and extra[e] == 1 and base % e), (p, e)
        assert rules[p][0] % 49, "a period divisible by 49 would couple with the 7-adic rule"
    satellites = sorted({e for e in extra.values() if e != 1})
    attached = {s: [p for p, e in extra.items() if e == s] for s in satellites}
    fixed = [p for p in rules if base % p == 0]
    free = [p for p in rules if base % p and extra[p] == 1 and p not in satellites]
    assert sorted(fixed + free + satellites + sum(attached.values(), [])) == sorted(rules)
    return base, satellites, attached, fixed, free


def density(rules):
    """Exact density, among odd q, of the q that survive every rule; also with the 7-adic factor."""
    base, satellites, attached, fixed, free = structure(rules)
    # generic indicator of an attached test as a function of (q mod its base part, q mod s)
    table = {}
    for s in satellites:
        for p in attached[s]:
            m, g, _ = rules[p]
            b = m // s
            assert gcd(b, s) == 1
            table[p] = [[False] * s for _ in range(b)]
            for q in range(m):
                table[p][q % b][q % s] = q in g
    cache = {s: {} for s in satellites}
    core = {s: lcm(4, rules[s][0], *(rules[p][0] // s for p in attached[s])) for s in satellites}

    def group(s, r):
        """Sum over q mod s of the product of the rules of the group, as an integer weight."""
        key = r % core[s]
        if key in cache[s]:
            return cache[s][key]
        sign = 1 if r % 4 == 1 else -1
        ms, gs, bs = rules[s]
        own_generic = r % ms in gs
        total = 0
        for u in range(s):
            if not (own_generic or u in bs[sign]):
                continue
            w = 1
            for p in attached[s]:
                m, _, b = rules[p]
                w *= p if table[p][r % (m // s)][u] else len(b[sign])
            total += w
        cache[s][key] = total
        return total

    residue = deep = 0
    for r in range(1, base, 2):
        sign = 1 if r % 4 == 1 else -1
        if not all(survives(r, p, rules[p]) for p in fixed):
            continue
        w = 1
        for p in free:
            m, g, b = rules[p]
            w *= p if r % m in g else len(b[sign])
        for s in satellites:
            w *= group(s, r)
            if not w:
                break
        residue += w
        # the full 7-adic rule: in the classes +-5 mod 28 only a proportion 1/16 survives
        deep += Fraction(w, 16) if r % 28 in (5, 23) else w
    denominator = (base // 2) * prod(p for p in rules if base % p)
    return Fraction(residue, denominator), Fraction(deep, denominator)


def brute(rules):
    period = lcm(4, *(lcm(m, p) for p, (m, _, _) in rules.items()))
    good = sum(all(survives(q, p, rule) for p, rule in rules.items()) for q in range(1, period, 2))
    return Fraction(good, period // 2), period


def main():
    rules = load(sys.argv[1])
    assert sorted(rules) == [p for p in range(3, 152, 2) if all(p % k for k in range(3, 13, 2) if k < p)]
    # the classes modulo 28 of part 3 from the rule at 7
    assert [q for q in range(1, 28, 2) if not survives(q, 7, rules[7])] == [3, 7, 9, 11, 17, 19, 21, 25]
    menu = {p: rules[p] for p in rules if p not in (109, 149)}
    base, satellites, attached, fixed, free = structure(menu)
    print("menu:", len(menu), "odd primes up to 151 without 109 and 149; base", base,
          "| satellites and attached tests:", attached)
    for p in (109, 149):
        print("  dropped", p, ": period", rules[p][0], "=", base_part(rules[p][0]))
    vacuous = [p for p, (m, g, _) in menu.items() if len(g) == m // 2]
    print("  rules that every q passes (all generic classes pass):", vacuous)

    small = {p: rules[p] for p in (3, 5, 7, 11, 13, 17)}
    exact, period = brute(small)
    assert density(small)[0] == exact
    print("small menu 3..17: whole period", period, "enumerated, density", exact, "= formula")
    small2 = {p: rules[p] for p in (3, 5, 7, 11, 13, 41, 43)}
    exact2, period2 = brute(small2)
    assert density(small2)[0] == exact2
    print("small menu with two attached tests (41 on 13, 43 on 11): whole period", period2,
          "enumerated, density", exact2, "= formula")

    residue, deep = density(menu)
    print("density of survivors among odd q, residue rules:", residue, "=", float(residue))
    print("density of survivors with the full 7-adic rule:  ", deep, "=", float(deep))
    print("equal to the two fractions of PART4:", residue == CLAIM_RESIDUE, deep == CLAIM_DEEP)
    print("excluded proportion: 1 -", float(deep), "=", float(1 - deep))
    assert residue == CLAIM_RESIDUE and deep == CLAIM_DEEP
    assert 1 - deep > Fraction(9903216, 10**7)

    random.seed(20261203)
    trials = 400000
    hits = sum(all(survives(q, p, rule) for p, rule in menu.items())
               for q in (2 * random.randrange(10**17) + 1 for _ in range(trials)))
    sigma = (float(residue) * (1 - float(residue)) / trials) ** 0.5
    print("Monte Carlo,", trials, "random odd q below 2*10^17:", hits / trials,
          "(exact", round(float(residue), 6), ", standard error", round(sigma, 6), ")")
    assert abs(hits / trials - float(residue)) < 5 * sigma

    if len(sys.argv) > 2:
        first = {}
        for line in open(sys.argv[2]):
            q, p = map(int, line.split())
            first[q] = p
        bad = 0
        for q, p0 in first.items():
            by_rule = next((p for p in sorted(rules) if not survives(q, p, rules[p])), 0)
            direct = p0 if 0 < p0 <= 151 else 0
            bad += by_rule != direct
        print("rules against the direct test, odd q from 3 to", max(first), "at the 35 primes up to 151:",
              "differences", bad)
        assert bad == 0
        left = [q for q in first if all(survives(q, p, rule) for p, rule in menu.items())]
        print("odd q up to", max(first), "passing the 33 rules:", len(left), "of", len(first),
              "(density predicts", round(float(residue) * len(first), 1), ")")
    print("ALL PASS")


if __name__ == "__main__":
    main()
