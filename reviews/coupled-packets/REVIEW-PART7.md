# Referee report: Coupled Packets VII (label predicates and the remaining families)

Reviewed, as committed in `cf0d27e`: [`classical/coupled-packets/PART7.md`](../../classical/coupled-packets/PART7.md), with `part7_local.py`, `part7_alternating.py` and `part7_family.py`.

Background read:

- Coupled Packets I–VI; parts I–III are refereed, IV–VI are not;
- Programme B VI–VIII and my reports on them;
- Rank-two Model V–VII (`classical/rank2-uniform/`), whose part VII §3 states the same flex-centre theorem;
- the referee reports in `reviews/coupled-packets/` and `reviews/rank2-uniform/`.

All three author scripts replay with exit 0, each in under a second and under 17 MB:

- the \(\mathbb Q_{11}\) comparison prints 66 rows, 10 free and 56 \(C_2\), covering 342 footprints with no survivor;
- the carry check passes;
- the family check passes for \(N\ge228{,}823{,}096\) and at \(N=32\).

## Verdict

**No clear mathematical defect.** I could not break any of the five claims.

| # | Claim | Verdict | Evidence after this review |
|---|---|---|---|
| 1 | §4: no nonboundary formal branch through a fully finite flex centre for a free label; the whole disk excluded outside finitely many label-dependent primes; a depth bound at exceptional primes | **Correct** | Refereed. Expansions and the degree-2, 3 and 5 comparisons re-derived and verified symbolically. Matching and rescaling arguments checked by hand. Uses one Prior input (see §1) |
| 1′ | Agreement with Rank-two Model VII §3 | **Same core proof; statements differ in three hypotheses** | See §1 |
| 2 | §2: the alternating family (14) excluded over \(\mathbb Q_5\) for all parameters when 5 is prescribed | **Correct** | Refereed. Carry analysis redone by direct search over \(N\bmod625\). Relation (1) verified on 48 exact 5-adic packets |
| 2′ | Prescribed sets without 5 | Covered only when they contain an inert \(p\ge47\) with \(p+1\mid M\) and the stated non-divisibility. **Otherwise open, but the report does not say "open"** | Extension constants verified |
| 3 | §3: the label shapes of the ratio words are generic for every algebraic predicate; the determinant grows along the approximation family | **Correct** | Refereed. Random labels on all eight word loci trigger no predicate |
| 4 | §1: the predicates as theorems about labels | **Correct**, with their inputs stated, except one unlabelled Prior input | Refereed as restatements. The underlying Part IV–VI proofs are unrefereed (§4) |
| 5 | §5: independent \(\mathbb Q_{11}\) comparison; unfinished slices | **Correct.** "These counts advance none of the established bounds" is explicit | Replayed |

**Two wording repairs.**

- **§4.** The step "three identical free marks violate the prior bound of at most one repeated pair" uses an input from the earlier attack (the one-repeat bound). It should be labelled Prior, or the theorem restricted to labels with at most one repeated pair, which is what it uses.
- **§2.** The status of prescribed sets without 5 and without a suitable large prime should be stated as **open**.

There is also a LaTeX typo in §4 (`,qquad`).

## 1. Section 4: exact elimination at fully finite flex centres (priority 1)

**The expansions.** I integrated the invariant vector field \(x'=2y\), \(y'=3x^2\) from \(T=(0,K)\) to order 16. This gives \(x=2Kz+2K^2z^4+\cdots\) and \(y=K+4K^2z^3+4K^3z^6+\cdots\), with \(y^2=x^3+K^2\) to that order.

Then \((y-K)/(y+K)=2Kz^3h(z)\), and \(g=z\,h^{1/3}\) satisfies
\[
g=z-\tfrac K3z^4+\tfrac{8}{63}K^2z^7-\tfrac{26}{567}K^3z^{10}+\cdots,
\]
with only exponents \(\equiv1\pmod3\). So \(1/f(T+z)=2Kg(z)^3\) with \(g=z-Kz^4/3+O(z^7)\), as stated.

With \(f(-P)=1/f(P)\):
- a minority near \(-T\) has \(f=2Kg(-w)^3\);
- a majority near \(T\) has \(f=1/(2Kg(z)^3)\);
- so the packet product gives \(g(-w)^3=2Kg(z_1)^3g(z_2)^3\).

That is the displayed identity with \(\alpha^3=2K\).

**The matching argument.**
- **Minority order.** The minority's order is the sum of the two majority orders, by the triple zero and pole of \(f\) at the flexes.
- **One direction.** Minorities are deeper than the basis minimum. So they annihilate the leading slope and lie on one free direction.
- **Majorities off the direction.** A majority on that direction would have the minority's order, and its packet's minority would then be strictly deeper on the same direction. That is impossible.
- **The matching.** So the minority slots form a perfect matching of \(K_{3,3}\). Each packet has one minority, and the complementary six-cycle carries the majorities.
- **One sign.** The six-cycle is connected, so all majorities have one sign.

Correct.

**The degree-2, 3 and 5 comparisons** (my code, section B).
- I eliminated \(u=\varphi(v)\) through one packet symbolically, with general \(n_1,a_1,b_1,a_2,b_2\).
- I substituted into a second packet that shares one majority slot, as consecutive packets on the six-cycle do.

The residual's coefficients are:

- **Weight 2.** \(\alpha(b_1b_2n_2/n_1-b_2b_3)\). It vanishes iff \(b\,b/n\) agree.
- **Weight 3,** after that. It is proportional to \(a_3/b_3-a_1/b_1\), so the sums \(a_j/b_j+a_k/b_k\) must agree.
- **Weight 4.** It vanishes once \(a/b\) alternates.
- **Weight 5.** It is proportional to \(b_1^3-b_3^3\), and it comes only from the \(-Kz^4/3\) term (it vanishes at \(K=0\)).

This is exactly the report's sequence. The minority side contributes first at weight 8, as claimed.

Alternation around the six-cycle then makes both \(a/b\) and \(b\) alternate. So each parity class carries three equal free vectors.

**Where an earlier input enters.** "Three identical free marks … violates the prior bound of at most one repeated pair."
- **Distinct free marks:** the contradiction is immediate.
- **Labels with one repeat** (the report's "free marked group" includes repeated-mark labels, as in theorem 2): it is immediate too, because three equal marks need two repeated pairs.

So the argument needs only "at most one repeated pair among the labels considered". That is a hypothesis on the label, checkable on the integers; it need not be imported as a theorem.

The report calls it a "prior bound", meaning the earlier attack's one-repeat result. The theorem should either state the hypothesis, or label the input Prior.

**Whole-disk exclusion and exceptional primes.** At a good \(p\ge5\) the following hold:
- the minors, the direction multipliers and the nonzero comparison discrepancies are units outside a finite set;
- the matching argument then holds for actual \(p\)-adic points, by valuations;
- the first nonzero discrepancy is a nonzero rational, so it is a unit at almost all primes.

Then the eliminated series has a unit leading coefficient after exact lower-order agreement. Its only small zero is \(v=0\), which is boundary. So the whole fully finite flex disk is excluded.

The split-prime cube-root phases are handled by excluding the primes dividing the differences of the cubes of \(b\,b/n\). This is correct.

The rescaling argument is also correct. For a pivot \(n\) with \(p\mid n\), put \(u=p^rU\), \(v=p^rV\) with \(r>v_p(n)\) and divide by \(np^r\). The pivot becomes \(-U+p(\ldots)\), an integral unit pivot. The first nonzero term \(aV^d\) of the eliminated equation then bounds the rescaled depth of a nonzero zero by \(v_p(a)\). That is a finite depth bound for each label and prime. No explicit constant is given.

**Comparison with Rank-two Model VII §3.** The two proofs coincide on everything they share:
- the matching;
- the cube-rooting;
- the three summaries, \(bd/n\), \(a/b+c/d\) (with \(ac/(bd)\) following), and \(b^3+d^3\) with the factor \(K/3\);
- the alternation.

Model VII's weighted expansion (4) in \(z\) with \(q=x/z^2\) is the same as the weighted degrees 2, 3, 4, 5 here. The statements differ in three hypotheses:

| | Coupled Packets VII §4 | Model VII §3 |
|---|---|---|
| Labels | Free marked group; three equal marks excluded by "the prior bound of at most one repeated pair" | Distinct free marks ("contradicts distinct marks in the free case") |
| Whole-disk exclusion | Every good \(p\ge5\) outside finitely many label-dependent primes, split primes included after excluding cube-difference divisors | Inert good primes outside the exceptional set |
| Exceptional primes | A finite depth bound by rescaling, no explicit constant | Inert only: explicit \(s\le10M+10\), with \(M=O(1+\log_pH)\) |

Model VII §3 has since been refereed with no defect ([`REVIEW-PART7`](../rank2-uniform/REVIEW-PART7.md)). That referee finds two things, and both agree with what I find here:

- **"Free" can be dropped.** Same-sign majorities with equal free parts share one flex centre, so their tags agree and the marks coincide. Distinctness is used only in the last step. The same applies to this report's theorem.
- **The exceptional set is explicit at inert primes.** For entries at most \(H\), it is contained in the primes \(\le64H^8\), with \(s\le6M\) at exceptional inert primes. At split primes a rational can be congruent to a nontrivial cube root of unity, so \(M\) is not explicit there.

The two statements do not conflict:

- Coupled Packets' split-prime claim is non-explicit and holds. In characteristic zero the phases must agree, because \(\omega r_i=r_k\) is impossible for nonzero rationals. So for every phase choice the eliminated series is nonzero, and the rescaling bound applies. At primes not dividing \(r_i^3-r_k^3\), a phase mismatch gives a unit discrepancy.
- Model VII's explicit bound needs inertness.

A joint statement would read: for any label with no three equal marks (in particular distinct marks), no nonboundary formal branch exists. Its fully finite flex disks are excluded at all good \(p\ge5\) outside a finite label-dependent set, which at inert primes lies below \(64H^8\). The depth is bounded at the exceptional primes, explicitly (\(s\le6M\)) at the inert ones. The two certificates for the label \(N=32\) are consistent:
- here: the weighted sums \(3\) and \(0\bmod5\) differ on the first minority's row and column;
- Model VII: the specified flex disk is excluded at all 13 primes of its test set, with the first comparison already failing at 5 and 13.

## 2. Section 2: the alternating family at 5 (priority 2)

**Footprints.** At 5 both good groups are cyclic of order 6, and the bad-mode images have exponent dividing 6. Every unpinned label is \(\equiv(\varepsilon_i,0)\pmod M\) with \(6\mid M\). So the reductions are \(\varepsilon_iG\) on the unpinned slots. The all-origin last row then forces \(\bar V=O\). This holds for every centre type, including \(G\) of order 2 (\(G=-G\)), a flex, and \(G=O\).

**The depth inequalities.** The log is an isometry on depth \(\ge1/6\), because \(v_5(6k+1)<k\). The last row has no unique shallowest term, hence \(s=e(u)\) and \(e(v)\ge s+c\). Relation (1) then gives depth \(\ge s+3c\) for every active pair sum.

I verified (1) numerically on genuine packets over \(\mathbb Q_5\) on \(y^2=x^3+1\) (section D of my script):
- \(P\) at depth \(s\) around a centre \(G\in\{(2,3),(-1,0),(0,1),O\}\) (orders 6, 2, 3 and the origin);
- \(R\) at depth \(e(R)>s\) around \(O\);
- \(Q\) from the exact packet trace, with its unique 5-adic cube root.

In all 48 packets \(Q\) has displacement depth exactly \(s\), and \(e(S)\) equals \(3e(R)\), \(3e(R)\) (order 2), \(s+3e(R)\) and \(3e(R)-2s\) respectively. This test covers the good model only; the bad modes rely on the written normalization argument.

**Carries.** I redid the finite step by direct search rather than elimination. For \(\ell=1,2\) and every interval of \(x=D/L\) cut by \(j/A,j/B,j/C\), I searched all \(N\bmod625\) for a solution of \(q+Na\equiv w+Nb\equiv0\). Solutions exist only on intervals with \(q=w=0\), all with \(x<1/\max(A,B,C)\). This agrees with the author's eliminated congruence.

The remaining claims check:
- \(B-100A\), \(C-1000A\) and \(B+C\) are 5-adic units, and \(v_5(a)=v_5(b)=1\);
- only the constants \(\ell+21\) and \(\ell+24\) can wrap;
- the one-, zero- and two-wrap cases follow as written.

The zero-wrap case reapplies the first test at \(c'\), since the first coefficient of \(H_3\) or \(H_1\) is exactly divisible by \(5^{c'}\). In the two-wrap case, \(B+C\) is a unit and \(10NL\) dominates.

**The extension to other primes** checks:
- \(\gcd(a,b)=20\) and \(|a|/20>19\);
- \(|q|<\max(A,B)\) and \(|w|<\max(A,C)\), both \(\le19\);
- \(19(|a|+|b|)<47^4\);
- 137 is inert with \(138=6\cdot23\), and does not divide the two-wrap determinant for \(\ell=1,2\).

**With 5 omitted.** The report proves exclusion only for prescribed sets containing 5, or containing an inert \(p\ge47\) with \(p+1\mid M\) and the non-divisibility. "The claim covers sets with 5 omitted only when they supply such a prime" is accurate. For other sets the question is open, but the report does not use that word; it should.

## 3. Section 3: label shapes for the ratio words (priority 3)

**The relation module.** With \(Z_{10}=W-Z_{01}\) and \(Z_{11}=10W-Z_{00}\) (generally \(bW-Z_{01}\) and \(aW-Z_{00}\)), the module of formal integer relations among the nine labels is generated by one relation, \(Z_{00}+Z_{11}-10(Z_{01}+Z_{10})=0\), i.e. \((1,-10,-10,1)\). This is correct.

**Genericity.**
- Each predicate's input is a nonvanishing polynomial in the 16 free coordinates. It involves at most three formal labels, or two differences, and these are independent modulo a four-slot relation.
- The diagonal predicate produces combinations \(\lambda(Z_a-Z_b)-\mu(Z_c-Z_d)\). Their two opposite-sign pairs have equal magnitudes.
- The word for coprime \((a,b)\) has coefficients \((b,-a,-a,b)\) on the rectangle:
  - for \(a,b\) of the same sign, two opposite-sign pairs of unequal magnitudes \(|b|\ne|a|\);
  - for opposite signs, four coefficients of one sign.
  
  Neither can arise. So the argument covers all eight listed ratios, not only \(10:1\).
- "Maximum magnitude at least five" disposes of the packet words with coefficients \(\le4\).

My script draws 40 random label sets with entries up to \(10^6\) on each of the eight word loci. It finds no eligible input for any predicate:
- parallel pairs, repeats, opposites;
- equal signed pair sums, rectangles;
- pair sums or differences parallel to a third label;
- diagonal matches.

A forced repeat on the \(10:1\) locus is detected, as a control.

**Determinant growth.** Moving one label along an integer line with a nonzero minor, the others fixed, makes the maximum pair minor grow. The index of the generated subgroup is bounded by the fixed minor of two fixed independent labels, so the generated determinant grows too. Recurrence of the real torus translates keeps the line returning to the real neighbourhood. This is the Programme B VII argument, correct here.

**Scope.** The report rightly says this "does not impose the exact six packet equations".

## 4. Section 1: the predicates as theorems (priority 4)

| Predicate | Hypotheses | Inputs and their status |
|---|---|---|
| Rectangles, and signed pair sums with equal incidence character | Physical marks are finite real nonflex points (\(x\ne0\)), and the sums are nonzero | (12a) and real pair uniqueness: Programme B VI, **refereed**. No-opposites: **Lean** (`CubeGrid.mark_ne_neg`) |
| 1, common-direction products | An incidence relation supported on one direction (an edge cut for nine distinct labels); admissible roots per normalization | Part IV character analysis (**unrefereed**); certified rank bounds (PARI) for discarding roots |
| 2, free repeated packet | An exact repeat \((R,R,J)\) and **positive marks** (\(x>0\)) | Normalization (10), which I re-derived in my Programme B VII review; Part V (**unrefereed**) |
| 3, cross-direction chord | An integer-span determined triple with zero actual sum | Identity (11), which I re-derived in the Programme B VII review |
| 4, repeated torsion label | An exact repeat with \(m=2\) or 3 | Ranks of \(E_{-27}\), \(E_{16}\) (zero) and \(E_8\) (one): classical, PARI-certified in Part VI (**unrefereed**) |
| 5, flex descent | Actual \(C_3\), with \(4B\) not a rational cube (else class 16, rank zero) | Part VI (**unrefereed**) |

These are accurate restatements: each lists the integer data that triggers it and its exclusion condition, independent of any determinant bound.

**Inputs from the earlier attack.** Part VI's preamble lists the Prior scalene rank-one and six-shape inputs. The predicates restated here do not themselves need them. §4's "prior bound of at most one repeated pair" is the one place where a Prior input enters this report; see §1.

**One point of precision.** "The same proof excludes any two different signed pairs …" needs the pairs to differ *as label pairs*. Then equal point pairs would force two different signed labels to the same actual point: an opposite (excluded by Lean) or a repeat (excluded by distinct labels). The report's wording ("different signed pairs") carries this.

## 5. Section 5: computations (priority 5)

The independent \(\mathbb Q_{11}\) replay prints one line per label:
- 66 lines, 10 free and 56 \(C_2\);
- 342 trace-compatible footprints, each with its excluding test;
- no survivor.

This matches Model VI and its referee.

The unfinished slices (free \(\Delta=9\), \(C_2\) and \(C_3\) at 6) are stated plainly: "No first survivor of the entire pipeline has been identified, and these counts advance none of the established bounds". The README row also calls them "completed bounded stages". This is correct.

## 6. Findings

**(a) Clear defects.** None.

**(b) Wording repairs.**

1. **§4, the one-repeat input.** Replace "which violates the prior bound of at most one repeated pair" with "which is impossible for a label with at most one repeated pair (in particular for distinct marks)". Add that hypothesis to the theorem's first sentence, or label the input Prior.
2. **§2, 5 omitted.** Replace "The claim covers sets with 5 omitted only when they supply such a prime." with "For prescribed sets containing neither 5 nor such a prime, exclusion of the family is open."
3. **§4 typo.** Change "\(2K g(z)^3,qquad\)" to "\(2K g(z)^3,\qquad\)".

**(c) Weak concerns.**

1. **§4 and Model VII §3 state the same theorem with different scopes** (table in §1). One reconciled statement, with a cross-reference both ways, would prevent a reader from attributing the wider scope of one and the explicit bound of the other to a single proof. The joint statement is in §1.
2. **The bad-mode cases of (1) in §2** rely on the normalized-parameter remark. My numerical test covers the good model only.

**(d) Optional.** At exceptional primes the rescaling bound could be made explicit, as in Model VII. In the form \(v_p(\text{depth})\le r+v_p(a)\) it is easy to state per label.

## What I did not check

- The underlying proofs of predicates 1–5 in Parts IV–VI. They are with another referee; I checked only that the restatements match.
- The §4 "complement" family's real-log and Cayley-order inequalities beyond the author's replay.
- The Model VII finite-precision witness construction.
- The census completeness and the counts of §5's tables, which are author computations.

## Reproduction

From the repository root, with PARI/GP 2.17 as `gp`:

~~~sh
scratch="$(mktemp -d)"
(cd classical/coupled-packets && nice -n 19 python3 -B part7_local.py > "$scratch/q11" && test "$(wc -l < "$scratch/q11")" -eq 66)
(cd classical/coupled-packets && nice -n 19 python3 -B part7_alternating.py && nice -n 19 python3 -B part7_family.py)
nice -n 19 gp -fq reviews/coupled-packets/part7_check.gp < /dev/null > "$scratch/gp.out"     # seconds, < 100 MB
diff "$scratch/gp.out" reviews/coupled-packets/part7_check_gp.out && echo identical
nice -n 19 python3 -B reviews/coupled-packets/part7_check.py > "$scratch/py.out"             # seconds
diff "$scratch/py.out" reviews/coupled-packets/part7_check_py.out && echo identical
rm -rf "$scratch"
~~~

## Statements safe to put in the README

Paste-ready row (replaces the unrefereed seventh-report row):

> | I | Rank 2, exact exclusion, seventh report: label predicates and the remaining families. **Theorems about all labels.** (i) The exact predicates (rectangles and signed pair sums with equal incidence character, repeated marks, one-direction and cross-direction products, the two torsion predicates) are theorems about the integer labels, independent of any determinant bound. (ii) At a fully finite flex centre at a good prime `p ≥ 5`, for a label with no three equal marks (free or tagged), no nonconstant formal branch carries physical marks; outside finitely many label-dependent primes the whole flex disk is excluded, and at the exceptional primes the depth is bounded. This is the same theorem and proof as Rank-two Model VII §3 (refereed), which makes the inert exceptional set explicit (`p ≤ 64H⁸` for entries at most `H`). (iii) The label shapes of Programme B's ratio words, such as `S_1 = 10·S_2`, are generic for every algebraic predicate: no predicate has an eligible input on them, and the generated determinant is unbounded along the approximation family. **Families and computations.** (iv) The explicit alternating family is excluded over `Q_5` for all parameters when 5 is a prescribed prime, or over `Q_p` for a prescribed inert `p ≥ 47` such that `p + 1` divides `M` and a stated non-divisibility holds; for other prescribed sets its exclusion is open. (v) The 66 frontier labels fail over `Q_11` by an independent replay (342 footprints); with the parent census the full-word bounds are `Δ ≤ 8` for free marked groups and `Δ ≤ 5` for all marked torsion. Completed bounded stages at free determinant 9 and two `C_2` charts at 6 advance no bound. The uniform target remains open | **Refereed** (no defect; two wording repairs). Inputs: Programme B VI (12a) and pair uniqueness (refereed); no-opposites (Lean); predicates 1–5 rest on Parts IV–VI (unrefereed) and PARI rank certificates; the census of Part VI (unrefereed) | `s0 = 6`: refereed | [`classical/coupled-packets/PART7.md`](classical/coupled-packets/PART7.md), [`reviews/coupled-packets/REVIEW-PART7.md`](reviews/coupled-packets/REVIEW-PART7.md) |

**Theorems about all labels, refereed here:**

- The rectangle and signed-pair predicates exclude their labels at every determinant. Inputs: (12a) and pair uniqueness (refereed), no-opposites (Lean).
- No nonboundary formal branch through a fully finite flex centre carries physical marks of a label with no three equal marks. For each such label the whole fully finite flex disk is excluded at all but finitely many good primes \(p\ge5\), and the depth is bounded at the rest. At inert primes the exceptional set is contained in \(p\le64H^8\), following the Model VII referee.
- Generic labels of each of the eight class-68 ratio words give no input to any algebraic predicate.

**Theorems about one explicit family, refereed here:**

- The alternating family (14) is excluded over \(\mathbb Q_5\) whenever 5 is prescribed, for every \(N\), \(L\) and CRT choice.
- It is also excluded over \(\mathbb Q_p\) for a prescribed inert \(p\ge47\) with \(p+1\mid M\) and the non-divisibility. For other prescribed sets the question is open.

**Computations, replayed:**

- The 66 frontier labels fail over \(\mathbb Q_{11}\) (342 footprints).
- The free \(\Delta=9\) and partial \(C_2,\Delta=6\) counts advance no bound.
