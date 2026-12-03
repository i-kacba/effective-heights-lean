# Referee report: dense unboundedness at exact rank six (literature/bounded-height, revision `b46556e`)

**Reviewed.** [`literature/bounded-height/REPORT.md`](../../literature/bounded-height/REPORT.md) as changed in `b46556e` (SHA-256 prefix `69c624cdb7178979`, unchanged at `a9b275a`), and [`benchmarks.py`](../../literature/bounded-height/benchmarks.py). Read-only `git log -p` was used to isolate the changes since [the first review](REVIEW.md). The referee is the author of that first review and is independent of the report's author.

## Verdict

**The new written proof is correct, and it closes the gap left in my first report.** Over Q̄, points of exact rank six have unbounded height in every non-empty Zariski open subset of the nine-mark fourfold W.

The other changes are also correct:
- the corrected Viada constant C₂ = m³((2m)!)⁴/2^(4m−5), with benchmarks rerun;
- the statement that the monomial examples lie on the proper unit-coincidence locus;
- the dense statement for the union of exact ranks four and five on W^{oa,[6]};
- the description of W as the closure of the full Kummer cover.

Exact ranks four and five *separately* on dense open sets remain open, and the report says so. The frozen-cross construction cannot give them; see (d1).

| Claim | Verdict |
|---|---|
| Viada C₂ with denominator 2^(4m−5); benchmarks 330.24 / 336.24 / 345.24, 340.99 at the Stage 0 degree, 1290.43, 792.81, packet 64.43 | **Correct.** Matches my recomputation; `benchmarks.py` reruns. |
| W is the closure of the full Kummer cover, and the image of the grids is dense in it | **Correct.** This is the degree-472,392 consistency, refereed in Stage 0. |
| Monomial examples: exact ranks 4, 5, 6 with unbounded height, all on the unit-coincidence locus; no statement about positive distinct rational grids | **Correct.** This is the repaired wording requested in my first report. |
| Union of exact ranks 4 and 5 has unbounded height on every non-empty open subset of W^{oa,[6]} | **Correct.** Viada's Theorem 1.3, plus the frozen cross, plus Habegger at s = 6. |
| **Exact rank six has unbounded height on every non-empty Zariski open U ⊂ W** | **Correct.** Proof checked step by step below. |
| Arithmetic-barrier paragraph | **Correct** as worded. |

## The rank-six proof, step by step

The script is [`rank6_checks.py`](rank6_checks.py), with [output](rank6_checks.out).

1. **The base.** Project W to the five marks of one packet row and one packet column, which share the mark F. The image is three-dimensional, and on the chart it is the fibre product S ×_E S over F. For fixed F with w(F) ∉ {0, 1, ∞}, each factor is the curve C_F given by w(P)·w(Q) = w(F)⁻¹.

   Over the u = w(P) line, the two cubic classes are 64u/(u−1)² and 64cu/(c−u)², with c = 1/w(F). Their valuation vectors at u = 0, ∞, 1, c are (1,1), (−1,−1), (−2,0) and (0,−2). So the classes are independent, C_F is irreducible of degree 9 over the line, and Riemann–Hurwitz with four branch points of inertia 3 gives **genus 4**. C_F is therefore not an elliptic translate, and Manin–Mumford and Mordell–Lang give finiteness on it.
2. **Rank-two frozen data, dense in the base.** Take:
   - F torsion, with infinitely many choices away from O and ±T;
   - (P₁, Q₁) on C_F with P₁ torsion and Q₁ non-torsion — the doubly torsion pairs are finite by Manin–Mumford, and the projection to P₁ is finite and surjective;
   - (P₂, Q₂) on C_F with P₂ torsion and Q₂ outside the division hull of End(E)·Q₁ — the excluded pairs lie in C_F ∩ Γ for a finite-rank Γ ⊂ E², so they are finite.

   For each such pair the good second pairs are cofinite in an infinite set, hence dense in C_F. So the good data are dense in C_F × C_F for every such F, and dense in the irreducible base as F ranges over a dense set. The five frozen marks have rank exactly 2, because Q₂ ∉ div-hull(End·Q₁) excludes every relation involving Q₂.
3. **Meeting U.** The image of U contains a non-empty open subset of the base, by dominance and constructibility. The dense set meets it, together with the branch-separation open. Over such data the fibre of W is the frozen-cross curve. Its moving readings are a·t, b/t, c/t, d·t, and the remaining packet equations hold identically; I checked this. The four private poles t = 1/a, b, c, 1/d are distinct, so the four cubic classes are independent and the fibre is irreducible of degree 3⁴ over K(t). The curve meets U, so all but finitely many of its points lie in U.
4. **Hilbert irreducibility and height.** Infinitely many t ∈ K keep the full group (Z/3)⁴; this is an illustration over Q in step 3 of the script, 39 of 39 random specialisations. These t have unbounded height by Northcott. Each moving mark has ĥ = h(t)/3 + O(1) by the Cayley comparison (refereed in `reviews/explicit-habegger/`), so all four moving marks are non-torsion at large height.
5. **Exact rank.** Since ω ∈ K, a Galois element that rotates exactly one moving mark commutes with the CM action. Applied to any Z[ω]-relation modulo torsion among the nine marks, it gives [ω^{±1} − 1]·α_j·P_j torsion, hence α_j = 0. This applies to each of the four moving marks. So the rank is 2 + 4 = **6**, at points of U of unbounded height.

There are no gaps. The citation for Mordell–Lang with a division hull (Gao–Ge–Kühne, Theorem 1.1) covers finite-rank subgroups; the classical McQuillan / Faltings–Raynaud theorem would serve equally.

## Findings

### (a) Clear defects

None.

### (b) Fixable gaps

None.

### (c) Weak concerns

None that affect the conclusion.

### (d) Optional remarks

- **(d1)** The same construction cannot give dense exact ranks four or five. Frozen rank 0 would need (P₁, Q₁) both torsion on C_F, and frozen rank 1 would need Q₂ in the division hull of End·Q₁; both are finite sets by Manin–Mumford and Mordell–Lang. Whether exact rank four, or exact rank five, has unbounded height on every non-empty open subset of W is still open. Only their union is known on W^{oa,[6]}.
- Everything is over Q̄. No statement about rational, positive or distinct-entry grids follows, as the report says.

## Statement safe for the README

> **The barrier is dense** (Stage II, refereed). Over Q̄, on the nine-mark fourfold W:
> - points of exact rank six have unbounded height in every non-empty Zariski open subset (frozen-cross construction with rank-two frozen data and Hilbert irreducibility);
> - the union of exact ranks four and five has unbounded height on every non-empty open subset of W^{oa,[6]} (Viada's optimality theorem with Habegger).
>
> Separate density at exact rank four or five is open. The explicit monomial curves give unboundedness at each exact rank 4, 5, 6, but only on the proper unit-coincidence locus. None of this concerns rational, positive or distinct-entry squares. A height bound in these ranks must use the arithmetic of rational grids.

## Reproduction

~~~sh
nice -n 19 .venv/bin/python rank6_checks.py > rank6_checks.out
nice -n 19 python3 -B ../../literature/bounded-height/benchmarks.py
~~~
