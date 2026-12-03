"""Referee's computational check of the triangle genus formulas of REPORT.md section 2.

For a balanced profile (largest coefficient = sum of the others), q = a^2+b^2+c^2,
the report proves g(B) = (3q-10)/2 for the plane curve F(d,s)=0 and
g(U) = (g(B)-2)/2 for its CM quotient G(v,s) = F(sqrt v, s).  This script exports
the referee's own plane factors (plane.py) to Singular (normal.lib, genus) over
the prime field F_32003 and compares.  A genus computed after reduction modulo a
prime is a check, not a proof, of the characteristic-zero genus.  The degree-73
curves of (2,3,5), (2,5,3) did not finish within 25 minutes, so the formula is
tested on the smaller balanced profiles given on the command line.

Usage: python3 -B genus_check.py SINGULAR_BINARY PROFILE [TIMEOUT_SECONDS]
       e.g. PROFILE = 123
"""

from pathlib import Path
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plane import multiples, plane


def singular_poly(terms):
    out = []
    for (i, j), v in terms.items():
        if v:
            out.append(f"({v})*v^{i}*s^{j}")
    return "+".join(out)


def run(binary, poly, prime, timeout):
    code = "\n".join([
        'LIB "normal.lib";',
        f"ring R={prime},(v,s),dp;",
        "option(noredefine); printlevel=-1;",
        f"poly P={poly};",
        'print("RESULT="+string(genus(ideal(P))));',
        "quit;", ""])
    start = time.time()
    proc = subprocess.run([binary, "-q", "--no-rc"], input=code, text=True,
                          capture_output=True, timeout=timeout)
    lines = [l for l in proc.stdout.splitlines() if l.startswith("RESULT=")]
    return (int(lines[0].split("=")[1]) if lines else proc.stdout[-300:] + proc.stderr[-300:]), time.time() - start


def main():
    binary = sys.argv[1]
    names = [sys.argv[2]]
    timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
    mult = multiples(5)
    for name in names:
        profile = tuple(int(ch) for ch in name)
        _, factors = plane(profile, mult).factor()
        f, = [g for g, e in factors if g.total_degree() > 1]
        terms = {(int(i), int(j)): int(c) for (i, j), c in f.terms()}
        assert all(i % 2 == 0 for i, j in terms)
        full = {(i, j): c for (i, j), c in terms.items()}                 # variable v plays d
        quotient = {(i//2, j): c for (i, j), c in terms.items()}         # v = d^2
        q = sum(x*x for x in profile)
        gB = (3*q - 10)//2
        expected = {"plane F(d, s)": gB, "CM quotient F(sqrt v, s)": (gB - 2)//2}
        for label, t in (("CM quotient F(sqrt v, s)", quotient), ("plane F(d, s)", full)):
            prime = 32003
            try:
                g, sec = run(binary, singular_poly(t), prime, timeout)
            except subprocess.TimeoutExpired:
                g, sec = "timeout", timeout
            print(profile, "degree", f.total_degree(), label, "mod", prime, "genus", g,
                  "report formula", expected[label], f"({sec:.0f} s)", flush=True)


if __name__ == "__main__":
    main()
