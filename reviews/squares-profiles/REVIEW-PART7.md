# Referee report: small factors in the three descent columns

Under review: [`squares/profiles/PART7.md`](../../squares/profiles/PART7.md) as committed on `main` at `124f052`, with the
`part7_*` scripts and outputs. It is a negative result: no new exclusion. This is a **bounded pass**, as the orchestrator asked
when the work was wound down. I read the proofs in full, recomputed two factorisations and one rank bound, and list below
everything I did not replay.

**State of the checks.** All computations finished; nothing is left running.

## Verdict

**No clear defect in what I checked. The negative result stands as stated.**

| Claim | Check | Verdict |
|---|---|---|
| The endpoint middle column of `(1,0,41)` splits over `Q(i)` as `7, 7, 203, 203` | direct `nffactor` of the degree-420 column, built independently from division polynomials | ✓ exact |
| The adjacent middle column of `(0,5,7)` is irreducible of degree 18 over `Q(i, √2)` | direct `nffactor` over `Q(ζ₈)` | ✓ exact |
| `f₂₉` is monic, Eisenstein at `π = f₂₉(0) = −5+2i` (norm 29), and a factor of the column | divides `U − iV` exactly | ✓ |
| Rank bound 6 for `p = 29` (genus 3) | `L = K[T]/f₂₉`, degree 14: `bnfcertify` certifies class number 1; one prime over `1+i` and one over `π`, so `b_L = 7 + 2 + 0 = 9` and the bound is `b_L − 3 = 6` | ✓ unconditional |
| The `p = 61` bound is GRH-conditional where stated | PART7's table gives 346375 unconditionally and "14 under GRH"; the README row says "GRH" | ✓ labelled |
| Genera `3, 4, 4, 7, 6` of the forced twists | from the degrees, `⌊(e−1)/2⌋` with `e = (p−1)/4` (also `part6_rows.py`) | ✓ |

Script: [`part67_checks.gp`](part67_checks.gp), output in [`part67_checks.out`](part67_checks.out). The genera come from
[`part6_rows.py`](part6_rows.py).

The forcing of the twists in §2 is the same argument I verified for `f₁₃` and `f₁₇` in
[`REVIEW-PART5.md`](REVIEW-PART5.md) §5: the Eisenstein prime, the coprimality supports, and the dyadic class of the constant
term. Its specific residue checks for `p = 29, 37, 41, 61, 53` were not replayed.

### Findings

- **(a) Clear defects:** none.
- **(b) Fixable gaps:** none found in the parts read.
- **(c) Weak concern.** For `p = 29` the bound 6 equals `2g`. So no rank bound in the table is yet below `2g`, the threshold
  for Chabauty with the parameter restricted to `Q`. The report says this ("one independent local condition … would put it
  below `2g = 6`"); the README should not suggest otherwise.
- **(d) Optional.** For even `e` (`p = 41`) the bound is `b_L` rather than `b_L − 3`, through the `H²` argument of §3. The
  argument reads correctly, but I did not recompute it.

## What I did not replay

- The shifted-column irreducibility certificates for all 29 rows, and the 24 adjacent middle certificates
  (`part7-shifted.csv`, `part7-middle-adjacent.csv`), apart from `(0,5,7)` above.
- The factorisations for `p = 37, 41, 61, 53`, and the dyadic and 3-adic class checks of §2.
- The rank bounds for `p = 37, 41, 53, 61`, including the Minkowski fallback count for `p = 61`.
- The 2-adic reduction argument for the dyadic prime in the pairwise supports (§1, last paragraph). It reads correctly.

## Reproduction

```sh
nice -n 19 gp -q -s 2G part67_checks.gp < /dev/null     # this folder; about 2 s
nice -n 19 python3 -B part6_rows.py
```

## Statements safe to put in the README

Paste-ready status-table row (replaces the current `squares/profiles/PART7.md` row):

| II | Magic squares of squares, small factors in the three descent columns: a search with no new exclusion. On the 29 remaining two-support profiles of norm at most 74 the adjacent and shifted columns are irreducible over `Q(i, √2)`. The five endpoint middle columns each have a pair of small CM factors, of degrees 7, 9, 10, 15, 13, forcing twists of genus 3, 4, 4, 7, 6 with local points near `d = 0`. Unconditional Jacobian rank bounds are 6, 8, 13, 12 for `p = 29, 37, 41, 53`. For `p = 61` the bound is 346375 unconditionally, and 14 under GRH. None is below `2g` yet. No new exclusion | Exact computations and written proofs, refereed in a bounded pass. Two factorisations (`(1,0,41)` over `Q(i)`, `(0,5,7)` over `Q(i, √2)`) and the `p = 29` rank bound, with the class number certified, recomputed by the referee; the other certificates not replayed | — | [`squares/profiles/PART7.md`](squares/profiles/PART7.md), [`review`](reviews/squares-profiles/REVIEW-PART7.md) |

Safe statements:

1. Part 7 excludes no profile. **Refereed (bounded pass).**
2. `(1,0,41)`: middle column `7, 7, 203, 203` over `Q(i)`. `(0,5,7)`: middle column irreducible of degree 18 over `Q(i, √2)`.
   **Exact, recomputed.**
3. The genus-3 twist for `(1,0,41)` has Jacobian rank at most 6, unconditionally. The class number of its degree-14 field is
   certified. **Recomputed.**
4. The `p = 61` bound 14 holds **under GRH only**.
