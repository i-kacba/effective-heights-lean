# Referee report on `classical/rank2-uniform/PART3.md`

Reviewed, as committed on main at `3a5cd07`:

- `PART3.md`, `part3_delta6_check.py` and `part3_credit_check.py`;
- the rewritten §5 ("Residual") of `PART2.md` in the same commit.

The files are unchanged at the current head.

## Verdict

**No clear mathematical defect.** I could not break any of the three claims. The lcm argument, the
constants, the 29-adic record and the 5-adic certificate all check: by hand, with the author's replays,
and with my own independent code.

| # | Claim | Verdict | Level after this review |
|---|---|---|---|
| (i) | Charged coherent-rectangle mass `≤ 18·log((16/√3)h/μ)`; charged mass `≥ h/10` ⟹ `h/μ < 31,000` | **Correct.** The Fermat norm is **not** used here (see below). The cutoff is exact at `Q ≈ 30,526` | Written proof, refereed. The numerical cutoff uses the Prior floor `0.074` |
| (ii) | Comparison with the Part VI residual, (3) `Q < max(5.3·10⁶, 339/δ)` outside `ℛ*_δ`; the 29-adic `22` record | **Correct** as a deduction from refereed Part VI and the **unrefereed** Part VII norm input. The record is verified exactly. It is a local record with a chosen transversal | Written proof, refereed **conditional on Programme B Part VII** for the norm term; the record is checked by direct 29-adic computation |
| (iii) | The determinant-six record excluded over `ℚ₅`, uniformly in the twist, good and bad reduction | **Correct.** Residue tables, slope cubics and bad-reduction modes recomputed independently. The depth contradiction was confirmed on 90 lifted 5-adic pairs over ten unit twists | Written proof plus exact finite certificate, refereed, Prior-free |

**One repair matters for the public record.** `PART3.md` (claims (ii) and the Fermat paragraph of §1)
and the new `PART2.md` §5 cite and depend on two files that are **not in the repository** at `3a5cd07`,
nor at the current head:

- `barrier/programme-b/PART7.md`;
- `classical/coupled-packets/PART5.md`.

Both exist only as uncommitted working files. The links are broken on main, and the Part VII dependency
is an unrefereed input that is not yet public. Either commit those reports first or mark the
dependency as "in preparation" (fixable gap 1).

**What (i) gives, precisely.**

- The bound caps only the **charged** mass. That is the coefficient-gap credit at eligible primes, at most
  `O(log Q)`.
- If the charged mass is below `h/10`, nothing about `h/μ` follows.
- The following carry no charge at all and are unconstrained by this report:
  - eligible records with tied lowest depths (for example `a = b` with both axial coefficients present);
  - primes where the four corners do not share a unit-abscissa residue disc, including primes where only
    one axis is deep, flex reductions, and unaligned CM phases;
  - `p ≤ 7`;
  - the real place.
- The Prior-free content of the sector statement is `h ≤ 180·log((16/√3)·h/μ)`. The Prior floor
  `μ > 0.074` turns it into `h/μ < 31,000`.
- Whether any board lies in this sector is unknown.

## 1. Claim (i): the lcm charge, re-derived

**Eligibility.** A prime `p ≥ 11` is eligible for a rectangle `R` when its four marks reduce, on the
normalised good model, to one point of unit abscissa. This includes `p | d`. At `v_p(d) ≡ 3 mod 6` the
common reduction can be the two-torsion point, which has unit abscissa. At the other ramified residues
the reductions are `O` or flexes, so those primes are never eligible.

At an eligible prime:

- `a = e(A) > 0` and `b = e(C) > 0`;
- `c = e(V) ≥ a + b`, by the coherent identity of Part 2 (refereed in
  [`REVIEW-PART2.md`](REVIEW-PART2.md)). Equality holds for a unit ordinate; otherwise only `≥`, which
  is all that is used;
- `V ≠ O` by (12a), refereed.

**The charge.** Fix the primitive cofactor relation `(m_A, m_C, m_V)` of the free vectors (rank-two
case). It is global, the same at every prime.

- **Exactness.** At an eligible prime the torsion error is formal of depth at least `1/6 > 1/(p−1)`,
  hence zero. So `m_A ℓ(A) + m_C ℓ(C) + m_V ℓ(V) = 0` exactly, with no torsion multiplier. This
  improves Part 2's factor 3.
- **The credit.** In a vanishing sum of logs the least valuation occurs twice. So a *unique* least depth
  among the terms with nonzero coefficient forces `v_p(m) ≥` (second least − least) for that
  coefficient. Since `c > max(a,b)`, the charged coefficient is `m_A` or `m_C`:
  - `a < b`, `m_A ≠ 0`: gap at least `b − a`;
  - `m_A = 0`: gap at least `a` (it is `c − b`);
  - ties: zero credit.
- **Rank-one case.** The coefficients `k_A, k_C, k_V` on a primitive generator are coprime. The Bézout
  lift is exact at the prime, so `v_p(k_V) = c − min(a,b) ≥ max(a,b)`.

**Coefficient sizes.** Planar Hermite gives `covol ≥ (√3/2)μ`, and Hadamard gives
`|det(w_X, w_Y)| ≤ |X||Y|/covol`. With `|A|, |C| ≤ 2√h` and `|V| ≤ 4√h`:

- `|m_A|, |m_C| ≤ 8h·γ/μ = 8γQ`, with `γ = 2/√3`, so `8γ = 16/√3`;
- `|k_V| ≤ |V|/√μ ≤ 4√Q ≤ 8γQ`, since `Q ≥ 1`.

**Why an lcm.** At each prime only the largest credit `r_p` is used, attributed to one charged nonzero
coefficient `m` with `v_p(m) ≥ r_p`. The coefficients are fixed integers, independent of `p`, and there
are at most two per rectangle, so at most 18 in all. Let `J` be their lcm. Then
`r_p ≤ v_p(J)` at every prime, even for fractional `r_p` at ramified primes, so
`Σ r_p log p ≤ log J ≤ 18·log(8γQ)`.

The constant 18 is 9 rectangles × 2 coefficients. The same bound holds even if the credits of
different rectangles at one prime are **added**: `Σ_R Σ_p r_{p,R} log p ≤ Σ log|m| ≤ 18·log(8γQ)`.

**Numerical step.** `Σ r_p log p ≥ h/10` and `h = Qμ > 0.074Q` give `0.0074Q < 18·log(8γQ)`. The
crossing is at `Q = 30,526.1`, below `31,000`; at `31,000` the left side exceeds the right by `3.23`,
and its slope is larger from there on.

The "whole coherent depth" bound `Σ(a+b) log p ≤ ĥ(V_R) + 0.354` is also correct. Its constant
`0.354` traces to the earlier attack (Prior); the refereed Prior-free `0.677` works equally well (same
remark as in my Part 2 review).

**The Fermat norm does not enter (i).** It appears only in (2), as the integer `N`, and in the
comparison (3). The README sentence "Summing the coherent-rectangle identity … together with the norm
condition of Programme B's seventh report … hence if it is at least `h/10` then `h/μ < 31,000`" suggests
otherwise; reword (fixable gap 2).

**How Part VII's norm is used** (I did not referee its proof). For a pole transversal `L` of common
depth `n` and a preferred word `W` of depth at least `n + 2u`, the integer
`I_{L,W} = |N(Σ det(W,P_i)³)|` (or a single minor norm) has `v_p ≥ 2u`. PART3 uses only two facts:

- that divisibility, which gives `b_p ≤ v_p(N)/2` with `N = lcm I`;
- `I ≤ M(Q) = 9(2γQ)⁶`, which follows from `|det(W,P_i)| ≤ 2γQ`.

The count `162 = (6 transversals × 54 words)/2` and the joint bound
`Σ max(r_p, b_p, j_p) log p ≤ ½·log lcm(J², N, J₀²)` (with `J₀ ≤ 32γQ`, no torsion multiplier needed)
are correct. If Part VII's norm statement failed, only the `b_p` term would have to go. (1), the
31,000 sector and the `r_p` and `j_p` parts of (3) do not depend on it.

## 2. Claim (ii): the Part VI comparison and the 29-adic record

**Inequality (3).** In Part VI (13), `C*_fin` replaces `c_p` by
`max(c_p, b_p, min(s_p, r_p), min(s_p, j_p))` off `P₁₂ ∪ P_eq`. This increases it by at most
`½·log lcm(J², N, J₀²) ≤ 18·log(8γQ) + 162·log M(Q) + log(32γQ)`.

Doubled and multiplied by Part VI's factor 10, the extra terms are `360·log(8γQ)`, `3240·log M(Q)` and
`20·log(32γQ)`, exactly the new terms of the displayed comparison. I recomputed it in high precision:

- the right side at `5.3·10⁶` is `5,032,463`, with slope `0.057`;
- the fixed point is at `5,015,874`;
- with the new terms removed it reproduces Part VI's `479,116 < 500,000`.

So (3) holds, conditional on refereed Part VI and on Part VII for the `b_p` term.

**The 29-adic record** (`part3_credit.gp`: own code, 29-adic cube roots, SPEC marks, group law), for
`n = 1, 2`:

- the labels give nine positive distinct values; `v(B) = 6n` and `B/p^{6n} ≡ −64`;
- the first block reduces to `(4, 0)`, the two-torsion point with unit abscissa, so the record is
  eligible;
- `e(A) = 2n` (row) and `e(C) = n` (column), as claimed, and `e(V) = 6n` (claimed `≥ 3n`);
- only the corner `22` is a pole, of depth `n`;
- `Z₀₂` reduces to `(17, 21)` of order 15, so the prime is not in `P₁₂`;
- Part VI (1) gives `s_p = n` for both transversals through `22`.

The credit is at least `n` in every branch, and in fact `5n` when `m_A = 0`. With four divisible cells
there is no single-divisible-cell valuation credit `c_p`. With one pole there is no pole packet for
`B_ord` or the norm test.

The report's caveat is right and should reach the README: this is a local record with a chosen
transversal, not shown to occur with the maximising transversal at marked rank two (fixable gap 4).

## 3. Claim (iii): the determinant-six record over `ℚ₅`

**Structure.** The packet-order array matches the ledger record: its rows and columns are the six
transversals. `(U, V)` is a basis of `ℤ²` (the minor `det((1,0),(−1,1)) = 1`), and `3U + 2·6V + 3(−U−4V) = 0`
gives the first packet word `(3,2,3)`.

The two identities used are:

- the trace `y₁y₂ + y₂y₃ + y₃y₁ + B = 0` of every packet, which I verified symbolically for the cyclic
  marks;
- the first packet's Cayley product.

For finite points the Cayley product actually follows from the trace: `∏(y_i + K) = ∏(y_i − K)` once
`Σ y_i y_j = −K²`.

**Reduction modes** (uniformity in the twist). Scale so that `0 ≤ v₅(B) ≤ 5`.

- **Good reduction.** The unit classes modulo sixth powers are the square classes, so `B ≡ 1` or `2`.
- **Bad reduction.** The normalised reductions are:
  - `v ≡ 1, 5`: only `O`;
  - `v ≡ 2, 4`: `O` or a flex;
  - `v ≡ 3`: `O` or the two-torsion point `(4, 0)` (its abscissa is in `𝔽₅` because `B` is a 5-adic
    cube times `5³`).

I confirmed these modes on random 5-adic points, about 650 to 1,550 per valuation `v₅(B) = 0…5`
(`part3_delta6.gp` D3). The modes seen are exactly the stated ones.

**Tables** (D1: PARI's group law over `𝔽₅`, every pair in each admissible group, six homogenised
traces). The nonzero survivors are exactly the report's:

| Model | Survivors |
|---|---|
| `B = 1` | `((4,0),(4,0))` |
| `B = 2` | `((4,±1),O)`, `((3,±3),(2,0))`, `((2,0),(2,0))` |
| Inversion | `((4,0),(4,0))` |
| Flex or origin | none |

In each survivor `x(U)` is a unit and `2V ≡ O`.

**All-formal pair** (D2). For all six slopes of `ℙ¹(𝔽₅)` I computed the six packet cubics. None has all
six zero, and the first two packets already suffice, as the report says.

The argument is sound because two facts make the `s³` coefficient exactly `Σ(a_iα + b_iβ)³ mod 5`:

- `f − 1 = −2z³ + O(z⁶)`;
- the `j = 0` formal group law has only terms of degree `≡ 1 mod 6`.

**The contradiction.**

- `[3]` and `[−2]` preserve formal depth at 5, so `6V` and `−4V` both have depth `d₀ = e(2V) > 0`.
- On the unit residue disc of `−U`, `f(U)f(−U+S) − 1` has a unit linear term `−6z(S)/x(U)`, so it has
  depth `d₀`.
- `f(6V)⁻¹ − 1` has depth `3d₀`. The two sides cannot be equal.

D4 checks this on actual 5-adic points. Ten unit twists (`B ∈ {1,4,6,9,11}` and `{2,3,7,8,12}`) cover
both classes. For every surviving mode, `U` and `V` were lifted with `V` nontorsion. All 90 lifted pairs
give `v(f(U)f(−U−4V) − 1) = d₀` and `v(f(6V)⁻¹ − 1) = 3d₀`. The `B ≡ 2` class is computed in the
unramified `ℚ₅(√B)` via norms.

**Uniformity and scope.** Every class of `d` modulo the relevant powers of 5 is covered: good with both
unit classes, and bad with every `v₅ ≡ 1…5 mod 6`. I did not run p-adic tests in the ramified extensions.
The bad cases rest on the valuation argument, the mode check D3 and the tables.

The scope sentence is accurate: other determinant-six arrays and omitted torsion targets are not
covered. The "general form" paragraph is a correct local lemma, but it is not applied to the catalogue.

The record is also reported excluded by an algebraic computation in Coupled Packets V. That report is in
preparation and not in the repository, so PART3 provides a second, independent certificate for this one
record.

## 4. The rewritten residual of PART2 §5

The new text is consistent with Parts 1–3 and with refereed Part VI. Three wording points:

1. **"The individual isogeny depths cannot bound the finite pairing."** Add "at a single place". The
   31-adic family is local, so this is the same repair as fixable gap 1 of my Part 2 review.
2. **"The reported torsion-free search reaches Δ = 5."** Qualify it. The refereed exclusions are
   `Δ ≤ 5` with packet words of sup-norm at most 2, and `Δ ≤ 3` with arbitrary words. Coupled Packets III
   (unrefereed) reaches 7 at word bound 2, and Coupled Packets V (in preparation) claims more.
3. **"Programme B VII …"** Label it unrefereed and not yet in the repository.

Optionally, the sentence on the §3 family ("its assigned singleton records fail the joint determinant
test") can be strengthened. My Part 2 review's exact LP shows every local-cone allocation forces at
least `0.9759·h₀₀` of singleton mass at the failing centre.

## 5. Inputs from the earlier attack (Prior), unrefereed and non-public inputs

| Where | Input | Status |
|---|---|---|
| (i), numerical cutoff 31,000; (3) class cutoff `339/δ` | Rational floor `μ > 0.074` | **Prior**, labelled in the report |
| §1 whole coherent depth | Rational floor subtraction `0.354` | **Prior** (via the earlier Gram report); replaceable by the refereed `0.677` |
| (2), (3) | Fermat-norm charge `b_p` of Programme B Part VII, which itself uses rational Fermat at exponent 3 | **Unrefereed**, and **not in the repository** at `3a5cd07` |
| (iii) context | Coupled Packets V ledger (the record's provenance) | **Not in the repository**; not used in the proof |
| (i) | Coherent rectangle identity (Part 2), (12a), planar Hermite, rational torsion | Refereed |
| (3) | Part VI ratio estimates and the count (14) | Refereed (Part VI), with Part VI's own Prior inputs |
| (iii) | Trace and Cayley identities (packet dictionary), formal group facts | Refereed / standard; Prior-free |

## 6. Findings, by kind

**Clear defects.** None.

**Fixable gaps.**

1. **Non-public dependencies.** `barrier/programme-b/PART7.md` and `classical/coupled-packets/PART5.md`
   are cited (and the former used) but are not in the repository. Commit them, or mark the dependency
   "in preparation, unrefereed" and drop the links.
2. **README (i).** The 31,000 sector does not use Part VII; say so. Say also what happens below `h/10`:
   nothing follows. State the Prior-free form `h ≤ 180·log((16/√3)h/μ)`.
3. **Prior labels.** Mark the `0.354` in §1 as Prior, or use `0.677`.
4. **README (ii).** Add the report's own caveat on the 29-adic `22` record: local, with a chosen
   transversal, not shown at the maximising transversal at marked rank two. Name Part VII as
   unrefereed for (3).
5. **PART2 §5.** The three wording points of §4.

**Weak concerns.**

- Occupancy of the 31,000 sector is unknown. The charge is `O(log Q)` by construction, so it constrains
  only boards whose height is concentrated at coherent unequal-depth records.
- The uncharged branches (ties, non-coherent primes) are where the main difficulty sits, as the report's
  own "Open" paragraph says.

**Optional remarks.**

- The summed-over-rectangles version of (1) holds with the same constant.
- The fixed point in (3) is about `5.02·10⁶`.
- In the 29-adic record `e(V) = 6n`, twice the claimed bound.
- The Cayley product of a packet follows from its trace identity for finite points.

## 7. What I did not check

- The proof of Programme B Part VII (Fermat projection, norm nonvanishing), as instructed. I checked only
  how its statement is used and that the derivation sketch reproduced in PART3 §1 is consistent.
- Part VI's own constants (refereed elsewhere), beyond reproducing its `500,000` comparison.
- p-adic computation in ramified extensions for the bad-reduction modes. These rest on the valuation
  argument, D3 and the residue tables.
- The provenance of the determinant-six record in Coupled Packets V (not public).

## 8. Reproduction

Run in bash from the repository root, with PARI/GP 2.17.4 and Python 3 (standard library). The block
takes under a minute.

~~~sh
scratch="$(mktemp -d)"
nice -n 19 python3 -B classical/rank2-uniform/part3_delta6_check.py
nice -n 19 python3 -B classical/rank2-uniform/part3_credit_check.py
nice -n 19 gp -fq reviews/rank2-uniform/part3_delta6.gp < /dev/null > "$scratch/part3_delta6.out"
nice -n 19 gp -fq reviews/rank2-uniform/part3_credit.gp < /dev/null > "$scratch/part3_credit.out"
for f in part3_delta6 part3_credit; do
  diff <(grep -v Warning "$scratch/$f.out") reviews/rank2-uniform/$f.out && echo "$f: same"
done
~~~

| File | Checks |
|---|---|
| `part3_delta6.gp` | (iii): D1 residue tables (PARI group law, own trace test), D2 slope cubics, D3 reduction modes from random 5-adic points for `v₅(B) = 0…5`, D4 the depth contradiction on 90 lifted 5-adic pairs over ten unit twists |
| `part3_credit.gp` | (i)–(ii): the 31,000 crossing, the comparison (3), the 29-adic `22` record (reductions, depths, pole, order 15, `s_p`) |

## Statements safe to put in the README

Status-table row (replaces the current Part 3 row):

| I | Marked rank two, uniformly in the class, third report: global rectangle charges and a determinant-six record. (i) At primes `p ≥ 11` where the four corners of one of the nine additive rectangles reduce to one point of unit abscissa, a unique lowest depth among the two incident differences and the alternating word (with nonzero coefficient in their fixed primitive relation) makes that coefficient divisible by `p` to the depth gap. Through the lcm of at most 18 charged coefficients, each at most `(16/√3)·h/μ`, the charged mass is at most `18·log((16/√3)·h/μ)`. So if the charged mass is at least `h/10`, then `h ≤ 180·log((16/√3)·h/μ)`, and `h/μ < 31,000` with the earlier attack's floor `μ > 0.074`. Below `h/10` nothing follows: tied depths, primes without a coherent unit residue disc, `p ≤ 7` and the real place carry no charge. (ii) Adding these charges and Programme B Part VII's Fermat-norm charge (unrefereed; not yet in the repository) to the refereed Part VI ratio test gives `h/μ < max(5.3·10⁶, 339/δ)` outside the reduced residual `ℛ*_δ` in `S > T`. An explicit 29-adic `22` refinement, unpaid by the earlier tests for a transversal through its pole, receives full rectangle credit; this is a local record, not shown to occur with the maximising transversal at marked rank two. (iii) The labelled torsion-free pair-determinant-six record `((1,0),(0,6),(−1,−4),(−1,−2),(−1,1),(−1,−2),(0,−4),(1,1),(−1,−5))` is excluded over `ℚ₅`, uniformly in the sextic twist, at good and bad reduction. The six ordinate traces leave only residue modes with `2V` formal and the first outer mark finite non-flex, or the all-formal pair, which a residue slope test removes; in the first case the first packet's Cayley product would need `depth(−4V) = 3·depth(6V)`, while both equal `depth(2V) > 0`. Other determinant-six arrays and torsion targets are not covered. Uniform exclusion of rank two remains open | Written proofs with exact replays; **refereed** (no defect; dependency and wording repairs). (i) uses the refereed coherent-rectangle identity and (12a), and the Prior floor only for the numerical cutoff; it does not use Part VII. (ii) is conditional on Programme B Part VII (unrefereed) for the norm term; the 29-adic record is checked by direct computation. (iii) is independently re-checked (residue tables, slope cubics, reduction modes, and the depth contradiction on 90 lifted 5-adic pairs) and is Prior-free | `s0 = 6`: refereed; not used | [`classical/rank2-uniform/PART3.md`](classical/rank2-uniform/PART3.md), [`reviews/rank2-uniform/REVIEW-PART3.md`](reviews/rank2-uniform/REVIEW-PART3.md) |

The same content, one statement at a time:

1. **(i)** The coefficient-gap charge and `Σ r_p log p ≤ 18·log((16/√3)h/μ)`. *Written proof, refereed;
   inputs refereed (Part 2 coherent identity, (12a)).* The sector consequence: `h ≤ 180·log((16/√3)h/μ)`,
   Prior-free; `h/μ < 31,000` with the **Prior** floor `0.074`. Independent of Part VII.
2. **(ii)** `h/μ < max(5.3·10⁶, 339/δ)` outside `ℛ*_δ` in `S > T`. *Written deduction, refereed,
   conditional on Programme B Part VII (unrefereed, not yet public) for the norm term, and on refereed
   Part VI with its Prior inputs.* The 29-adic `22` record has rectangle credit `≥ n = s_p`. *Exact
   29-adic computation; local, with a chosen transversal.*
3. **(iii)** Exclusion over `ℚ₅` of the named determinant-six record, uniformly in the twist. *Written
   proof plus exact finite certificate, refereed and independently re-checked; Prior-free.*
