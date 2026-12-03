"""Generate column certificates and cross-check a bounded sieve directly."""

import argparse
import ast
from collections import defaultdict
from itertools import product
from pathlib import Path

from generate_shifted import allowed_mask, ordinate_table


def column_buckets(cases, column):
    buckets = defaultdict(list)
    for i, marks in enumerate(cases):
        buckets[marks[column]].append(i)
    for mark, indices in sorted(buckets.items()):
        yield mark, sum(1 << i for i in indices), indices


def normalized_words_direct(bound):
    words = []
    for a, b, c in product(range(1, bound + 1), range(1, bound + 1),
                           range(-bound, bound + 1)):
        if not (a <= b and (c < 0 or a < c and b <= c)):
            continue
        partners = (b * c, a * c, a * b)
        squares = (a * a, b * b, c * c)
        if max(map(abs, (a, b, c))) >= 7 and all(
                -sq - 2 * p <= 67 and p - sq <= 25
                for p, sq in zip(partners, squares)):
            words.append((a, b, c))
    return words


def direct_retains(order, p, q, marks):
    """Use signed repeated addition from the defining points."""
    t = q**3 if order == 2 else q**2 - 1
    k = (t**2 * (t + 1)**3) % p
    if k == 0:
        return True

    def chord(a, b):
        if a is None:
            return b
        if b is None:
            return a
        x1, y1 = a
        x2, y2 = b
        if a == b and y1:
            slope = 3 * x1**2 * pow(2 * y1, -1, p) % p
        elif x1 != x2:
            slope = (y1 - y2) * pow(x1 - x2, -1, p) % p
        else:
            assert x1 == x2 and (y1 + y2) % p == 0
            return None
        x3 = (slope**2 - x1 - x2) % p
        return x3, (-(y1 + slope * (x3 - x1))) % p

    generator = (t * (t + 1) % p, t * (t + 1)**2 % p)
    torsion = ((-q**2 * (t + 1)) % p, 0) if order == 2 else (0, (t * q**3) % p)

    def evaluate(n, j):
        x, y = generator
        step = (x, y if n > 0 else -y % p)
        point = None
        for _ in range(abs(n)):
            point = chord(point, step)
        for _ in range(j):
            point = chord(point, torsion)
        return point

    points = [evaluate(n, j) for n, j in marks]
    if None in points:
        return True
    a, b, c = [point[1] for point in points]
    return (a * b + a * c + b * c + k) % p == 0


def cross_check(words, cases, order):
    bound = 8
    words_ref = set(normalized_words_direct(bound))
    assert {w for w in words if max(map(abs, w)) <= bound} == words_ref
    cases_ref = {
        ((a, i), (b, j), (c, l))
        for a, b, c in words_ref
        for i in range(order)
        for j in range(order)
        for l in range(order)
        if i or j or l
    }
    small_cases = [case for case in cases if max(abs(n) for n, _ in case) <= bound]
    assert len(small_cases) == len(cases_ref) and set(small_cases) == cases_ref

    columns = [list(column_buckets(small_cases, col)) for col in range(3)]
    for p in (17, 19):
        for q in range(p):
            coords = ordinate_table(order, p, q)
            direct = sum(1 << i for i, marks in enumerate(small_cases)
                         if direct_retains(order, p, q, marks))
            assert direct == allowed_mask(order, p, coords, small_cases)
            if coords is None:
                continue
            k, ordinates = coords

            def merged(col):
                out = defaultdict(int)
                for (n, j), bits, _ in col:
                    offset = j if n > 0 else -j % order
                    ordinate = ordinates[(abs(n) - 1) * order + offset]
                    if n < 0 and ordinate >= 0:
                        ordinate = -ordinate % p
                    out[ordinate] |= bits
                return out

            x, y, z = [merged(col) for col in columns]
            grouped = 0
            for (a, aa), (b, bb), (c, cc) in product(x.items(), y.items(), z.items()):
                if -1 in (a, b, c) or (a*b + a*c + b*c + k) % p == 0:
                    grouped |= aa & bb & cc
            assert grouped == direct
    print(f"Order {order}: independent replay agrees on {len(small_cases)} bounded cases at 17 and 19.")


def column_source(order, col):
    identity = f"{order}_{col}"
    proj = ("Prod.fst", "(fun key => key.2.1)", "(fun key => key.2.2)")[col]
    header = f"""import EffectiveHeights.RankOne.GroupedMaskData

namespace EffectiveHeights.RankOne.Sieve

set_option maxRecDepth 65536 in
def buckets{identity} : List Bucket := mask_buckets% {order} {col}

set_option Elab.async false

"""
    if order == 2:
        body = f"""set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem checked :
    checkedBuckets ((cases {order}).map {proj}) buckets{identity} = true := by
  decide +kernel

theorem buckets{identity}_cover : BucketsCover ((cases {order}).map {proj}) buckets{identity} :=
  bucketsCover_of_checked checked
"""
        return {f"MaskBuckets{identity}.lean": header + body + f"""

end EffectiveHeights.RankOne.Sieve
"""}

    data = header + f"""set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets{identity}_indices : bucketIndicesBounded buckets{identity} (8*(38*26)) = true := by
  decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets{identity}_bits : bucketBitsMatch buckets{identity} = true := by
  decide +kernel

end EffectiveHeights.RankOne.Sieve
"""
    out = {f"MaskBuckets{identity}Data.lean": data}
    for start in range(0, 8, 2):
        name = f"MaskBuckets{identity}W{start}"
        out[name+".lean"] = f"""import EffectiveHeights.RankOne.MaskBuckets{identity}Data
import EffectiveHeights.RankOne.GroupedMaskWindows

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false
set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem buckets{identity}_window{start} (i : Fin 2) :
    bucketWindowMatches ((cases {order}).map {proj}) buckets{identity}
      (({start}+i.val)*(38*26)) (38*26) = true := by
  rw [← Nat.mul_assoc, ← checkWordWindow_eq]
  fin_cases i <;> decide +kernel

end EffectiveHeights.RankOne.Sieve
"""
    imports = "".join(f"import EffectiveHeights.RankOne.MaskBuckets{identity}W{start}\n"
                      for start in range(0, 8, 2))
    bounds = "".join(f"""  · have hi : i.val-{start} < 2 := by omega
    simpa [show {start}+(i.val-{start}) = i.val by omega] using
      buckets{identity}_window{start} ⟨i.val-{start},hi⟩
""" for start in range(0, 8, 2))
    out[f"MaskBuckets{identity}.lean"] = imports + f"""
namespace EffectiveHeights.RankOne.Sieve

theorem buckets{identity}_cover : BucketsCover ((cases {order}).map {proj}) buckets{identity} := by
  apply bucketsCover_of_windows (by decide)
    (by rw [List.length_map,cases_three_count]; decide) buckets{identity}_indices buckets{identity}_bits
  intro i
  rcases (show i.val < 2 ∨ (2 ≤ i.val ∧ i.val < 4) ∨ (4 ≤ i.val ∧ i.val < 6) ∨ 6 ≤ i.val
    by omega) with h | h | h | h
{bounds}

end EffectiveHeights.RankOne.Sieve
"""
    return out


def stage_source(order, stage, prime):
    prefix = f"{order}_{stage}"
    return f"""import EffectiveHeights.RankOne.MaskBuckets{order}_0
import EffectiveHeights.RankOne.MaskBuckets{order}_1
import EffectiveHeights.RankOne.MaskBuckets{order}_2

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false

private def coords : Array Ordinates := grouped_coords% {order} {stage}

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem rows (r : Fin {prime}) :
    checkGroupedRow {order} (sieveStage {order} {stage}) r.val (coords[r.val]?.getD none)
      buckets{order}_0 buckets{order}_1 buckets{order}_2 = true := by
  fin_cases r <;> decide +kernel

theorem maskStage{prefix} : StageMaskChecked {order} (sieveStage {order} {stage}) :=
  stageMaskChecked_of_rows (p := {prime}) (by decide +kernel) fun r =>
    checkGroupedRow_sound (by decide +kernel) (by decide +kernel) buckets{order}_0_cover buckets{order}_1_cover
      buckets{order}_2_cover (rows r)


end EffectiveHeights.RankOne.Sieve
"""


def stage_chunks(order, stage, prime, width):
    name = f"MaskStage{order}_{stage}"
    sources = {}
    regular = stage_source(order, stage, prime)
    prefix = f"{order}_{stage}"
    header, rest = regular.split("private def coords :", 1)
    main = rest[rest.index(f"theorem maskStage{prefix}"):]
    sources[name+"Data.lean"] = header + f"""def coords{prefix} : Array Ordinates := grouped_coords% {order} {stage}

end EffectiveHeights.RankOne.Sieve
"""
    check = f"""checkGroupedRow {order} (sieveStage {order} {stage}) INDEX
      (coords{prefix}[INDEX]?.getD none) buckets{order}_0 buckets{order}_1 buckets{order}_2 = true"""
    imports = []
    alternatives = []
    branches = []
    for start in range(0, prime, width):
        size = min(width, prime - start)
        stops = f"r.val < {start+size}" if not start else f"({start} ≤ r.val ∧ r.val < {start+size})"
        alternatives.append(stops)
        imports.append(f"import EffectiveHeights.RankOne.{name}R{start}")
        tactics = "fin_cases i\n  decide +kernel" if size == 1 else "fin_cases i <;> decide +kernel"
        sources[f"{name}R{start}.lean"] = f"""import EffectiveHeights.RankOne.{name}Data

namespace EffectiveHeights.RankOne.Sieve

set_option Elab.async false
set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem maskRows{prefix}_{start} (i : Fin {size}) :
    {check.replace("INDEX", f"({start}+i.val)")} := by
  {tactics}

end EffectiveHeights.RankOne.Sieve
"""
        upper = (f"  · have hi : r.val-{start} < {size} := by omega\n"
                 f"    simpa [show {start}+(r.val-{start}) = r.val by omega] using\n"
                 f"      maskRows{prefix}_{start} ⟨r.val-{start},hi⟩\n")
        branches.append(upper)
    scopes = " | ".join(["h"] * len(alternatives))
    predicates = " ∨ ".join(alternatives)
    sources[name+".lean"] = "\n".join(imports) + f"""

namespace EffectiveHeights.RankOne.Sieve

private theorem rows (r : Fin {prime}) :
    {check.replace("INDEX", "r.val")} := by
  rcases (show {predicates}
    by omega) with {scopes}
{''.join(branches)}
""" + main
    return sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--lean-files", action="store_true")
    args = parser.parse_args()
    directory = Path(__file__).parent
    lean_directory = directory.parents[1] / "EffectiveHeights" / "RankOne"
    words = [tuple(w) for row in ast.literal_eval((directory / "words.data").read_text())
             for w in row if max(map(abs, w)) >= 7]
    def output(name, text):
        path = (lean_directory if name.endswith(".lean") else directory) / name
        if args.check:
            assert path.read_text() == text, path
        else:
            path.write_text(text)

    for order in (2, 3):
        cases = [tuple(zip(w, offsets)) for w in words
                 for offsets in product(range(order), repeat=3) if any(offsets)]
        cross_check(words, cases, order)
        for col in range(3):
            text = "".join(" ".join(map(str, (*mark, mask, *indices))) + "\n"
                           for mark, mask, indices in column_buckets(cases, col))
            output(f"mask-buckets-{order}-{col}.txt", text)
            if args.lean_files:
                for name, source in column_source(order, col).items():
                    output(name, source)
        if args.lean_files:
            primes = [int(line.split()[0]) for line in
                      (directory / f"masks-{order}.txt").read_text().splitlines()]
            already_checked = {1, 7} if order == 2 else {12}
            for stage, prime in enumerate(primes):
                if stage not in already_checked:
                    if (order, stage) in {(2, 6), *((3, i) for i in range(2, 12))}:
                        for name, source in stage_chunks(order, stage, prime, 4).items():
                            output(name, source)
                    else:
                        output(f"MaskStage{order}_{stage}.lean", stage_source(order, stage, prime))


if __name__ == "__main__":
    main()
