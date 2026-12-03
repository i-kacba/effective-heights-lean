# effective-heights-lean

Explicit height bounds for low-rank rational points on subvarieties of powers of CM elliptic curves,
developed with Lean 4 verification from the first day. Test cases: 3×3 semi-magic squares of cubes and
3×3 magic squares of squares.

Started 3 Dec 2026. This is a live attack log, not a finished paper: the status table below is the
authoritative summary and is updated as work lands.

Credit: [@i-kacba](https://github.com/i-kacba) (owner); work done by AI agents under his direction.
License: Apache-2.0.

## Goal

The goal is **not** to solve a magic square. It is a general, unconditional theorem of arithmetic geometry:

> Let `E` be an elliptic curve with complex multiplication and `V ⊂ E^n` an irreducible subvariety of
> dimension `k`. A point `P ∈ V` whose `n` coordinates span an `End(E)`-module of rank `r` lies in an
> algebraic subgroup of codimension `n − r`. **Target:** if `n − r ≥ k` and `P` lies outside an explicitly
> described exceptional locus, then `ĥ(P) ≤ C(V)` with an explicit, small constant `C(V)`.

Bounded height in this situation is known qualitatively (Habegger, Rémond, Bombieri–Masser–Zannier, Maurin)
and explicitly in some cases of small relative codimension (Checcoli–Veneziano–Viada, Hubschmid–Viada). What
is sought here is an explicit mechanism with small constants in higher relative codimension, for varieties
with a cyclic cover whose Albanese variety is a power of a CM curve. Canonical heights are invariant under
twisting, so a bound over the algebraic closure applies to every twist at once; this is how such a theorem
reaches Diophantine problems in which every solution lives on its own twist.

### Scope, stated plainly

Height methods of this kind reach rank at most `n − dim V`. Points of higher rank ("generic" solutions)
escape. A complete success of this programme would show that every magic square of height above an explicit
bound is generic; it would **not** exclude generic squares, for which the missing tool is a Vojta-type
inequality with truncated counting functions. Dead ends are recorded in
[`docs/ATTACK_LOG.md`](docs/ATTACK_LOG.md), one sentence each.

## Status

Levels of evidence, strongest first:

1. **Lean** — kernel-checked, no `sorry`, axioms limited to `propext`, `Classical.choice`, `Quot.sound`.
2. **Lean mod H** — kernel-checked modulo explicitly named hypotheses (deep inputs such as Néron–Tate
   heights or Mordell–Weil are never hidden; each result carries a `#print axioms` audit).
3. **Refereed** — written proof, checked by an independent agent.
4. **Numerical** — checked numerically only. A numerically observed bound is never promoted to a proven one.
5. **Conditional** — depends on a stated conjecture.
6. **Open**.

| ID | Statement | Level | Where |
|---|---|---|---|
| T1 | Packet surface in `E^3` (one transversal of the cube grid): structure of points of rank 1 and 2 | Open here; rank 1 is settled in prior unpublished work by the same owner (review pending) | — |
| T2 | Grid fourfold in `E^9`: explicit height bound for squares whose nine cell points span rank ≤ 2, then ≤ 5 | Open | — |
| T3 | General Gram formula: for isotrivial fibrations `y² = x³ + F`, `y² = x³ + Fx`, the Néron–Tate Gram matrix of the marks is a sum of local terms read from boundary divisors; rank deficiency then bounds the height | Open | — |
| T4 | Products of different twists: bounded height when the total rank deficiency is at least `dim V` | Open | — |
| T5 | The same for magic squares of squares (quadratic twists) | Open | — |

Nothing in this repository is claimed as proven yet.

## Layout

| Path | Content |
|---|---|
| `EffectiveHeights/` | Lean 4 library (Lake project at the repository root, pinned Mathlib) |
| `literature/` | Literature review: precise statements, hypotheses and constants of the results this work builds on |
| `classical/` | Classical track: T1, T2 |
| `general/` | The general statement T3, T4 |
| `squares/` | Second test case T5 |
| `exotic/` | Unconventional approaches; each subfolder reports concrete, checkable statements |
| `reviews/` | Independent reviews of this repository's own claims |
| `docs/ATTACK_LOG.md` | Chronological log, including dead ends |

Each track folder has a `REPORT.md` and the scripts that reproduce its computations.

## Relation to prior work

Two earlier attacks by the same owner (semi-magic squares of cubes; magic squares of squares) are unpublished.
Their results are used here as inputs and are described only by statement; their files are not part of this
repository.
