# Comparison report: `squares/THEOREM.md`, reordered version `7a119c2` against reviewed version `848cb32`

Scope: the author states that the change from `848cb32` to `7a119c2` is a reordering, two citation repairs, and
two added sentences, with no other change to the mathematics. That is the claim checked here. This report does not
re-referee the mathematics; that was done in [`REVIEW.md`](REVIEW.md).

## Verdict

**The claim is confirmed.**

The mathematics of `7a119c2` is that of `848cb32` with the two announced sentences added:

- **(i)** positive definiteness on the rank-two span, from the `½ log 2` height floor;
- **(ii)** reduction and the formal parameter on nonminimal integral models over ramified extensions.

Both are correct and sufficient for the repairs that `REVIEW.md` §8 (b) asked for. Every other difference falls
into one of four groups:

- notation renamed consistently;
- section references updated to the new numbering;
- non-mathematical sentences removed or rewritten (audit framing, evidence table, history);
- the Silverman citations changed from IV §§1–2 to IV §§1–3, with "Proposition 2.1" dropped.

No formula, constant, hypothesis or quantifier changed. The main proof (§§1–2) is in dependency order.

I found four presentation slips, all one-line fixes. None affects correctness (details in §6):

1. **Stale section reference.** §5 says "the stronger real bound **in §4**". That bound is now in §2; §4 is the
   dependency table.
2. **Lean scope understated.** §4 says the Lean norm-two assembly "assumes a short-row height input **and dyadic
   parity**". At `7a119c2`, dyadic parity is proved in Lean: `Board.relation_even`, standard axioms only, from
   commit `854cd77`. The assembly assumes only `ShortRowHeightInput`.
3. **Broken inbound link.** `squares/effective/PART2.md` links to `THEOREM.md#b-ranks-zero-one-and-two`. That
   anchor no longer exists. The two legacy anchors added for `squares/lean/README.md` do resolve.
4. **Missing path.** "Further work is tracked in `squares/sector23/`" names a path that is not in commit
   `7a119c2`.

## 1. Method

- Both versions were extracted with `git show`.
- An order-independent sentence diff paired the remaining sentences:
  - paragraphs were split into sentences, with display formulas and table rows kept whole;
  - exact matches were removed as multisets;
  - the rest were paired by similarity and shown word by word.
- Every remaining item was read in context.
- Every relative link and anchor in the new file was resolved against the tree at `7a119c2`.

Counts: 475 units in the old version and 482 in the new; 406 match exactly, leaving 69 old and 76 new.

## 2. Every difference

### 2.1 Mathematical content added (the two announced sentences)

| Where (new) | Sentence | Status |
|---|---|---|
| §2, Local group facts | "Reduction on the smooth locus and the parameter expansion at `O` use only integral Weierstrass coefficients, so the proofs apply to nonminimal models and over ramified local extensions with the extended valuation." It replaces "The same facts hold after a finite extension, using the extended valuation." | **Correct and sufficient.** Silverman VII §2 works over any complete discretely valued field. The proofs of the reduction homomorphism on `E₀` and of the isomorphism of `E₁` with the formal group use only integrality of the coefficients. This was the repair requested in `REVIEW.md` §8 (b)2, and IV §3 (the depth filtration) was added as requested. |
| §2, Ranks zero, one and two | "If an axis has rank two, the height form is semidefinite on its real span by density of rational lattice combinations, and degeneracy would give the square of a linear form taking zero or arbitrarily small values on nonzero lattice vectors by rational approximation, contrary to the `½ log 2` height floor." | **Correct and sufficient.** `q ≥ 0` on `Λ ⊗ Q` by homogeneity, hence on `Λ ⊗ R` by continuity. A degenerate semidefinite binary form is `ℓ²`. Dirichlet's theorem gives nonzero lattice vectors with `\|ℓ(v)\| < ε`. The floor holds on nonzero lattice vectors: `ĥ = ½h(X) + ξ ≥ ½ log 2`, since `h(X) ≥ log 2` for nonzero doubles (stated in the height comparison) and `ξ ≥ 0`. This is exactly the alternative proposed in `REVIEW.md` §8 (b)1. Positive definiteness is needed only for this rank-two lattice step; the singularity of the Gram matrices in the rank-three test does not need it. One small point: the text uses "the `½ log 2` height floor" without stating `ĥ ≥ ½ log 2` in those words; it is one line from the height comparison. |

### 2.2 Notation renamed, consistently (no change of meaning)

| Old | New | Where |
|---|---|---|
| `T` (trace bound in the vertex lemma) | `T_tr` | spectral test; the step bound `T(e)` keeps its name |
| `H = 11091/10000`, `B = 19/125` (rational caps) | `H₀`, `b₀` | caps, the `x₀` and `x₁` steps, `F(x)`, rank one (`n_i² < H₀/x₁`), rank two (`< H₀L`, `‖c‖ < 2H₀/(√3x₁) < 3`), `4H₀² < 27x₁²` |
| `B`, `C` (real term) | `b_∞`, `c_∞` | real-term paragraph and its display |
| `e^{23/50}` | `(√m)^{23/50}` | shared-prime estimate (same value, since `√m = e`) |

The letter `H` stays as the generic box bound in the vertex lemma, as `H(e)`, and as a local variable in §5.
`B₋ = 15253/100000` stays in the sharpness paragraph. I checked every occurrence; no clash remains. This answers
`REVIEW.md` §8 (c)4.

### 2.3 Cross-references updated to the new numbering

- "estimates proved in §4" became "The height and pairing estimates give".
- "comparison … in §4" became "the canonical comparison" and "the common-depth lower bound".
- "§1(a)", "§1(b)" became "§1", "the depth bound", "the short-relation exclusions".
- "Section 2 excludes" became "The preceding short-relation arguments exclude".
- "as proved in §4" became "in §2".
- "covolume bound in §1" became "in §2".
- "alignment of §2" became "above".
- "§2 shows" became "the coefficient tests above show".
- In the table: "Written above" became "Proved in §1"; "§§1 and 4" became "§2"; "§§2 and 4" became "§§2–3".

All of these are correct, except the stale "in §4" in §5 (finding 1).

### 2.4 Removed sentences (none mathematical)

- **Audit framing.** The heading "The two audit remarks", "Both remarks hold.", and the three summary sentences on
  `e = 24`, `e ≥ 65` and singularity, now covered by §6. Also "Here is the quantitative check of the spectral
  argument…" and the headings "The setup", "(a)…", "(b)…", "The theorem". All are presentation (`REVIEW.md` §8
  (c)1).
- **Equation label (7).** "These are the two assertions of (7)." The label no longer exists. "Their proof here does
  not use the prior seventh-power cutoff `ρ > 7`." is a provenance remark; nothing in the file uses that cutoff.
- **"This completes the height proof of all the inputs to §1."** A transition sentence.
- **Dependency table.** The rows with "Refereed here" became links to the standalone review (`REVIEW.md` §8 (c)2).
  The "Bounded-pair sieves" row and the "older `e > 2^18` … compiler trust" clause moved in substance to §6 or
  were dropped. The theorem does not use them.
- **"The analytic proof here uses no sieve, earlier independence cutoff or theorem of Heard."** A scope statement,
  dropped. It remains true: Heard appears only in the Gaussian-rank corollary. It is worth keeping somewhere,
  because it is the reason the theorem is self-contained.
- **Link lines.** Lines pointing to the earlier audits and the prior review were replaced.

### 2.5 Added sentences other than (i) and (ii) (none mathematical)

- The theorem statement moved to the top, word for word.
- New headings.
- Three legacy `<a name>` anchors.
- History (§6): six sentences. Each is accurate (§5 below).
- "Further work is tracked in `squares/sector23/`." (finding 4).
- The new Lean-scope sentence (finding 2).
- Link lines.

### 2.6 Changed sentences

Apart from 2.2 and 2.3, these sentences changed:

- **Lean scope.** "assumes named height, parity and progression inputs" became "assumes a short-row height input and
  dyadic parity, and proves the group-progression obstruction separately". Finding 2: parity is also proved.
- **Lean proofs listed in the table.** "The elementary splitting … and the unit-pair obstruction also have Lean
  proofs" became the same with "and the group-progression obstruction" added. Correct; it could also list dyadic
  parity.
- **Conclusion.** "§1(a) would force both large depths and §1(b) would force a coincident pair or a norm-two
  relation" became "the depth bound would force a coincident pair or a norm-two relation". This is an elision of
  the same two steps, not a change of argument.

## 3. Is the new order logically sound?

- **§1 (board, marks, centre floor, step bound `T(e)`).** It uses nothing later.
- **§2 (proof).**
  - Local group facts.
  - Canonical heights and the Gram estimates. They use the local facts, the crossing content of §1, and the
    closure of the depth subgroups.
  - Spectral test. It uses (1), `T(e)`, `H(e)` and `β(e)`.
  - Short relations. They use the formal levels and the facts on doubles.
  - Ranks zero, one and two. They use the depth bound, the common-depth bound, the `½ log 2` floor and the short
    relations.
  - Conclusion. It uses the centre floor of §1.

  Everything is used after it is proved.
- **Forward references** (no cycle).
  - The real-term paragraph ends with "yields the last inequality of (1)". The display (1) is set at the start of
    the next subsection. That is a forward pointer to the summary display, not a circular use.
  - §3 (shared-prime estimate) applies `K_S > 0.23L` "proved in §5". §5 uses only §1 (step bound) and §2 (real
    bound), so there is no cycle. These are auxiliary one-axis statements, not part of the main theorem.
- **Numbered equations.** Only (1) exists. Its four uses resolve. No reference to (7) remains.
- **Section references.** All resolve except "the stronger real bound in §4" in §5 (finding 1).
- **Links.** Every relative link and every anchor resolves at `7a119c2`: 27 links checked, including the four
  anchors into `REVIEW.md` and the internal `#canonical-heights-and-the-gram-estimates`. One inbound link from
  another file is broken (finding 3). The two legacy anchors land on suitable targets:
  - `#4-the-theorem` lands on the height derivation;
  - `#1-the-two-audit-remarks` lands on the threshold.

## 4. Silverman references

As far as I could check from citing literature (no copy of the book was at hand):

- **Theorem VIII.9.3.** The canonical height is a quadratic form, vanishing exactly on torsion, and differs from
  `½h` by a bounded amount. The numbering is the same in both editions. Correct.
- **Ch. VII §2 (Proposition VII.2.2).** The isomorphism of `E₁(K)` with the formal group via `−x/y`, cited as such
  for the 2nd edition. Correct. Dropping the explicit "Proposition 2.1" (the reduction exact sequence) leaves the
  citation correct but less specific.
- **Ch. IV §§1–3.** Expansion at `O`, formal groups, and the groups associated to a formal group (the depth
  filtration). This matches the 2nd-edition contents as I know them; I could not confirm the §3 title from a
  source.

Positive definiteness on `E(Q) ⊗ R` (Silverman VIII §9, after the theorem) is no longer cited; the new sentence
(i) replaces the citation by a proof. Sources: [Elkies, Math 223 notes](https://people.math.harvard.edu/~elkies/M223.24/index.html),
[arXiv:math/0305041](https://arxiv.org/html/math/0305041v1), [arXiv:math/9912249](https://arxiv.org/pdf/math/9912249),
[arXiv:1808.07726](https://arxiv.org/pdf/1808.07726).

## 5. "Refereed" and "reviewed" labels in §4 and §6

| Label (new file) | Points to | Covers the statement? |
|---|---|---|
| §4: height comparison, finite coupling, real-place bound → "Independent review" | `REVIEW.md` §3 | Yes: §3 re-derives the whole height machinery. |
| §4: trace, crossing bound, vertex test, rank-at-most-two → "independently reviewed" | `REVIEW.md` §1 | Yes for the trace, crossing bound and vertex test. The rank-at-most-two argument is reviewed in `REVIEW.md` §2, which the link does not name. Add it. |
| §4: parity and norm-two obstructions → "independently reviewed" | `REVIEW.md` §4 | Yes. |
| §4: "an independent standalone review" | `REVIEW.md` | Yes. |
| §3: "Review of the one-axis estimates, §5" | `REVIEW.md` §5 | Yes. |
| §6: "The bound-40 rectangle certificate and the complete replay at bound 74 were independently reviewed" | `reviews/squares-effective/REVIEW.md` | Yes. |
| §6: "Its independent audit identified two improvements" | `reviews/squares-22/REVIEW-PART3.md` §2.4 | Yes: §2.4 states both, `e ≥ 65` and rank one via singularity. |
| §6: "A separate referee then checked the assembled proof as a standalone theorem" | `REVIEW.md` | Yes, at `848cb32`. This report covers the step to `7a119c2`. |
| §5 (unchanged from `848cb32`): "Refereed opposite-depth argument at the earlier floor", "Refereed one-axis results and exact replay" | `REVIEW-PART3.md` §1.1, `REVIEW-PART3.md` | Unchanged labels, already checked in `REVIEW.md` §7. |

## 6. Findings

### (a) Clear defects

None.

### (b) Fixable slips (one line each; correctness unaffected)

1. **§5.** Replace "In the stronger real bound in §4" with "in §2".
2. **§4, after the table.** "The library's norm-two assembly … assumes a short-row height input and dyadic parity"
   should read "assumes only a short-row height input; dyadic parity (`Board.relation_even`) and the
   group-progression obstruction are proved". This is checked at `7a119c2`: `AssemblyShortKernel.lean` calls
   `B.relation_even`, and `AXIOMS.md` lists both assembly theorems with standard axioms only. The table row on
   parity can add "dyadic parity" to its Lean list.
3. **Legacy anchor.** Add `<a name="b-ranks-zero-one-and-two"></a>` before "Ranks zero, one and two", or update the
   link in `squares/effective/PART2.md`.
4. **`squares/sector23/`.** The path does not exist at `7a119c2`. Commit it with the text, or drop the sentence.

### (c) Optional

1. Link `REVIEW.md` §2 next to §1 in the rank-at-most-two row.
2. After the height comparison, state `ĥ(R) ≥ ½ log 2` explicitly, which sentence (i) names "the height floor".
3. Make the forward pointer to (1) explicit ("(1) below"), and keep somewhere the dropped sentence that the
   theorem uses no sieve, no earlier cutoff and no theorem of Heard.

## 7. Sentence for the README

> `squares/THEOREM.md` at `7a119c2` is the reviewed proof of `848cb32`, reordered (theorem first, proof in
> dependency order, history last), with the two citation repairs: positive definiteness now follows from the
> `½ log 2` height floor, and the local arguments are stated for nonminimal integral models over ramified
> extensions. A sentence-level comparison found no other change to formulas, constants, hypotheses or
> quantifiers ([comparison](reviews/squares-theorem/REVIEW-REORDERED.md)).
