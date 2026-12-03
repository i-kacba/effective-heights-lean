# Formal results

Run `lake exe cache get` to fetch the pinned Mathlib cache, then run `scripts/check.sh`.
Run `scripts/check.sh --update` after changing the list or its axiom dependencies.

| Lean declaration | Statement | Level | Named hypotheses |
| --- | --- | --- | --- |
| `EffectiveHeights.mark_on_curve` | The first mark satisfies the packet curve equation over a commutative ring. | Lean-verified | — |
| `EffectiveHeights.cyclic_marks_on_curve` | The other two marks satisfy the same equation. | Lean-verified | — |
| `EffectiveHeights.mark_pair_relation` | The sum of pairwise products of the three ordinates is `−16D`. | Lean-verified | — |
| `EffectiveHeights.restricted_fermat_discriminant` | In the line chart `(cU,cV,−aU−bV)`, the binary cubic has discriminant `−27 c⁶ D`. | Lean-verified | — |
