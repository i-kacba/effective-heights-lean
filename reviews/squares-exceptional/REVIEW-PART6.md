# Referee report: `squares/exceptional/PART6.md`

**Verdict: no clear defect.** Every headline claim of PART6 that I could test holds. The load-bearing
enumerations were cross-checked here by independent direct implementations (written from the definitions,
no shared screening code, no symmetry reduction), and they agree with the author exactly:

- **Pure-block quartics.** All \(2^{20}\) sign classes give exactly the author's 131,976 orbits, 96,168 of
  full value rank, and exactly the five quartic orbits.
- **Eight-line gluing.** The same holds for the three one-omission cases.
- **Singular cubics.** The census has the same 128 contact assignments, and all 128 systems are empty.

Two points need action, neither of them mathematical:

1. **The author's cross-check script does not meet the replay rule for the main enumeration.** It recounts
   the orbits and interpolates one template per case. It does not re-enumerate the kernels. The independent
   replays in this folder now supply that cross-check; the README should cite them.
2. **A Singular quirk.** In the Singular build used here, `sat(I,J)` returns the saturated ideal itself, so
   `sat(I,J)[1]` is only its first generator. Five scripts use `sat(...)[1]`. Every conclusion PART6 draws
   still holds, because a first generator only enlarges the solution set and every case is either "unit
   ideal" or "all solutions excluded". But one sentence of §1 describes the first generator, not the
   compatibility ideal, and should be reworded.

The quartic classification is **conditional on Prior inputs**. They are the same owner's earlier-attack
exclusions of positive admissible anomalies over lines and conics, and of anomalous curves carrying a
relation supported on at most two coordinates. The conic theorem and the low-genus cutoffs need no Prior
input.

| Claim (task order) | Verdict | Evidence level | Prior inputs |
|---|---|---|---|
| 1. The 16 lifts of \(J_0\) are the only six-mark anomalous curves with plane image of degree \(\le4\) meeting the positive distinct-entry chart; they carry no primitive board | **Correct** | Pure blocks: exact computation, independently re-enumerated. Mixed blocks: exact computation with modular rejections, replayed; their independent cross-check is small (§2). Prior steps cited. | Lines, conics, two-coordinate relations (all degrees); degree 3 via Part 3 |
| 2. The 128 conics of Auel–Singer are all the conics on the nine-root surface | **Correct**; it settles the question left open in their Remark A.2 | Written proof from three exact censuses, each independently re-enumerated | None |
| 3. No curve of geometric genus \(\le1\) meets the distinct nonzero chart with plane image of degree \(\le3\); no rational curve with plane image of degree \(\le5\) | **Correct** | Computation plus written proof; the cubic census and the omission gluing were independently re-enumerated; the 21 binary-form certificates were replayed | None |
| 4. The surviving profiles of norm \(\le4\) have root genera 277, 565, 565 | **Correct** | For 134 and 314: base curves (degree 49) and Kummer rank 4 recomputed independently; plane genus 34 and \(b=9\) rest on the author's certificates, replayed identically, with the arithmetic checked. 277 was recomputed independently in the PART5 review. | Single-axis sieve table (refereed elsewhere) |
| 5. `part6_crosschecks.py` as an independent replay | **Partly.** It meets the rule for the branch-support counts and the mixed parity patterns, and only on a few cases for the mixed values. It does **not** meet the rule for the pure and eight-line kernel enumerations, the 128 cubic systems or the 21 binary-form systems. This review supplies independent replays for the first three. | — | — |

**Scope.** I reviewed `PART6.md` at commit `c235dee`, with its scripts and logs. No later commit on
`main` touches `squares/exceptional/`, and the working tree there is clean. All four rewording points of my PART5 report were applied
correctly (§8).

## 1. Pure-block quartics (claim 1)

**The gluing argument is correct.** Restriction to the union \(D\) of the nine cell lines is an
isomorphism \(H^0(\mathcal O(4))\to H^0(\mathcal O_D(4))\), because
\(H^0(\mathcal O(-5))=H^1(\mathcal O(-5))=0\). A section of \(\mathcal O_D\) is a tuple of functions on the
lines, compatible in the local ring of the union:

- **Double crossing.** The two directions are independent, so only the values must agree.
- **Triple crossing.** Three directions in a 2-dimensional tangent space satisfy one linear relation, so
  the first derivatives must obey that relation.
- **Higher jets.** A binary form of degree \(k\ge2\) takes arbitrary values on at most three directions,
  so higher jets impose nothing. This is why "higher jets impose nothing" is right.

With \(q_k(P)=s_kq_a(P)\), the first-order condition for the squares is \(q_a(P)\cdot\ell_P(q)=0\), with
\(\ell_P\) linear. This splits into two linear branches, as the author does.

I derived the condition independently in \(\mathbf C^3\). The author uses the relation
\(\sum c_k u_k=0\) among line directions. I solve \(u_c=\alpha u_a+\beta u_b+\gamma P\) and use Euler's
identity \(dF_P(P)=4F(P)\), which adds a term \(-2\gamma q_a(P)\) to \(\ell_P\). The two forms are
equivalent. Every one of my leaves reconstructs a quartic agreeing on all 45 restriction coefficients,
which is a direct test of the conditions.

**Modular versus exact.** The prime \(1{,}000{,}003\) is used in only two directions, both sound:

- *Rejecting a full-rank value system.* Rank mod \(p\) \(\le\) rank over \(\mathbf Q\), so full rank mod
  \(p\) implies full rank over \(\mathbf Q\).
- *Certifying rank \(\ge5\) by the five-column Wronskian.* Singular reduces modulo \(F\) with leading
  coefficient 2, 5 or 12, a unit mod \(p\). So the normal form commutes with reduction, and a
  characteristic-zero Wronskian that vanished on the curve would vanish mod \(p\).

**Kernels are never inferred from a modular rank deficit.** Every retained kernel is an exact rational
nullspace (`fmpz_mat.nullspace`), every split is exact integer arithmetic, and each retained quartic is
reconstructed exactly and checked on all 45 restriction coefficients (`quartic_linear_verify.py`). So the
16 one-dimensional kernels are characteristic-zero objects by construction.

**The excluded branch types are all non-integral.** Each excludes only non-integral quartics, so excluding
them is sound:

| Branch type | Why the quartic is not integral |
|---|---|
| Zero system | No quartic at all |
| Forced cell-line factor | \(q_k\equiv0\) on the kernel, so \(L_k\mid F\) |
| Global square | One quadratic restricts to every \(\pm q_k\) identically on the kernel, so \(F=Q^2\) |
| More than three forced zero crossings | Each is a singular point (two lines with even positive contact); an integral quartic has at most three |

**The five orbits.** Replays of `quartic_linear_gluing.py` (one full run: the same counts and the same 16
kernels), `quartic_linear_verify.py` and `quartic_root_checks.py` are identical to the logs. The five orbits
are:

- \(J_0\) and \(J_1\), of rank 4 by the refereed earlier calculation;
- \(2r^4-r^2(t^2+z^2)+t^2z^2\) (genus 1);
- two genus-3 quartics.

The last three have a nonzero five-column Wronskian. All five are absolutely irreducible (Singular
`absFactorize`).

**Independent re-enumeration** (`part6_pure_quartics.py`). It processes all 1,048,576 sign classes, with
no orbit representatives. Its gauge (pivots at the highest incidences), prime (998,244,353), incidence order
and derivative condition all differ from the author's. At every leaf it reconstructs \(F\) and factors it.
Higher-dimensional leaves are tested by factoring their generic member over \(\mathbf Q(\lambda)\). This is
sound because reducible quartics form a closed set, so if the generic member is reducible, every member is.

- **Orbit counts.** My own canonical minima under the eight symmetries give **131,976** orbits, **96,168**
  of them of full value rank. 766,732 classes have full rank, as in my PART5 screen.
- **Leaves.**

  | Leaf dimension | 1 | 2 | 3 | 4 | 5 | 6 |
  |---|---:|---:|---:|---:|---:|---:|
  | Leaves | 9,358 | 1,584 | 5,568 | 606 | 36 | 1 |

  Every higher-dimensional leaf has a reducible generic member.
- **Quartics.** The one-dimensional leaves that are irreducible over \(\mathbf Q\) give exactly **11**
  distinct quartics. These are exactly the images of the author's five under the plane symmetries
  (`part6_quartic_compare.out`).

This confirms the enumeration step the author's replay script does not check, including the symmetry
screen (`lo[a]^hi[b]<mask`), which drops no orbit.

**Arithmetic.** \(J_0\) carries no primitive rational board: the mod-144 congruence (PART3/PART4,
refereed). \(J_1\) misses the positive chart (PART4, refereed). The other three have rank \(\ge5\), so they
are not anomalous for six marks.

## 2. Mixed blocks (claim 1, continued)

**Logic.** I checked the following steps; each is correct:

- *Block patterns.* By the Prior two-coordinate exclusion, the nine block patterns of Part 3 (refereed) are
  exhaustive.
- *Odd contacts at crossings only.* A line whose character is nonconstant on a block can have odd
  aggregate contact only at crossings of the eleven branch lines.
- *A linear system on aggregate parities.* At a crossing, the per-branch condition (each radicand ratio
  within a block has even valuation) summed over the branches gives a linear condition on aggregate
  parities. This holds at singular points too, which is the right necessary condition.
- *Contact budgets.* The budgets are sound.
- *The resulting patterns.* The parity systems and budgets give 59 nonzero patterns plus the zero patterns.
  On each line the pattern gives \(F|_L=H_Lq_L^2\).

**Modular-to-exact certificates**, which the task asks me to state. Each step either rejects soundly or is
exact:

1. **Linear screen** (`quartic_mixed_screen.py`). The values \(\sqrt{H_L(P)}\) lie in a multiquadratic
   field. The script uses a prime \(p\) at which every \(H_L(P)\) is a square, and maps each root to a
   chosen square root mod \(p\). This is reduction at a degree-one prime of the multiquadratic field.
   Because all sign patterns are enumerated, every characteristic-zero sign system reduces to one of the
   enumerated ones. Full rank mod \(p\) implies full rank over the field, so rejection is sound.
   Replayed: 1,171,456 assignments, 1,011,440 removed and 160,016 kept, identical to the log.
2. **Projective compatibility mod \(p\)** (`quartic_mixed_jet.py`). A characteristic-zero solution can be
   scaled to a primitive \(\mathfrak p\)-integral vector. Its reduction is a nonzero vector in the mod-\(p\)
   kernel, which contains the reduction of the characteristic-zero kernel, and it satisfies the reduced
   homogeneous compatibility equations. So "no nonzero mod-\(p\) solution" is a sound rejection. Replayed:
   1,606 signs in 18 patterns, identical.
3. **Exact stage** (`quartic_mixed_exact.py`). Kernels are computed over the exact algebraic field, and the
   compatibility ideals are saturated in Singular. With `sat(...)[1]` only the first generator is kept
   (§7, c1). This enlarges the solution set, so every "empty" stays valid and every residual case is
   examined on a superset. Replayed identically.
4. **Factor check and final rank test** (`quartic_mixed_factor.py`, `quartic_mixed_wronskian.py`). Both run
   over \(\mathbf Q\): exact Wronskians, specializations and pseudo-remainders, with every specialized root
   rechecked on the exact equation. The final step uses the Prior two-coordinate exclusion again (the
   outside marks cannot join the block). Both replay identically: 107 records, 2 isolated quartics and 8
   templates, all excluded.

**Zero patterns.** These need both step-zero restrictions to be squares, in addition to eight or nine
square cell restrictions. I checked this on my own lists (`part6_zero_patterns.py`), so it does not rely on
the author's lists (§4).

**What I did not re-implement.** I did not write an independent implementation of the mixed sign screen.
The author's replay covers six sign assignments in two patterns, in a different formulation (auxiliary
crossing variables and five-point interpolation), and all patterns of all 18 block/degree systems. That
meets the letter of the rule ("on a small range") but is thin for a 1.17-million-case screen. A broader
independent replay is the natural next step.

## 3. The 128 conics are all the conics (claim 2)

**The argument is correct.** Let \(\Gamma\) be a conic on the nine-root surface, with plane image \(B\).
Since \(2\deg\Gamma=[\Gamma:B]\deg B\), the pair \((\deg B,[\Gamma:B])\) is \((1,4)\), \((2,2)\) or \((4,1)\).

- **Lines, \((1,4)\).** Root components of relative degree 4 over lines occur only over \(t=0\) and
  \(z=0\), with 64 each. The cell lines give degrees 4, 8 and 16 in \(\mathbf P^8\). This is from the PART5
  line census, which I re-enumerated directly in my PART5 review.
- **Conics, \((2,2)\).** The base would be a smooth conic with \(b\le4\). There is none, by the PART5 conic
  census and my independent 43,270-system census.
- **Quartics, \((4,1)\).** The cover is birational over \(B\), so every ratio \(L_{ij}/r\) is a square in
  \(\mathbf C(B)\). Hence all valuations are even at every place, every cell restriction of \(B\) is a
  square, and \(B\) is rational. But the pure-block classification (§1, independently re-enumerated) has
  only base genera \(1,1,1,3,3\).

So the 128 conics over the step-zero lines are all the conics. Auel–Singer, Remark A.2, leave exactly this
open ("whether these are all the conics contained in \(V\)"), as I checked at the source. No Prior input is
used.

## 4. Low genus through degree five (claim 3)

**Degree 3, genus \(\le1\).** The argument for smooth cubics is correct: the cover would be unramified, so
every contact is even, against the odd total of 3. For singular cubics (rational base, \(b\le4\)) I
re-derived the contact model:

- at most one place with a single odd line;
- every other branch place is a smooth branch over a crossing;
- a cuspidal branch is odd only on its tangent;
- the admissible odd sets are "all lines through \(P\)" (flex tangents included), or "two of three, with
  the third tangent of contact 2";
- two places over one point make a node;
- on a line odd exactly once with contact 1, the residual quadratic must be a square.

**Independent census** (`part6_cubic_census.py`, own code, no symmetry reduction, full saturation by
\(F|_L\equiv0\) for the eleven branch lines). It finds the same **128** assignments, 20 with three places
and 108 with four, and **all 128 systems are empty**. Five control systems without the square conditions
are nonempty. This replays all of the author's 27 orbit systems rather than one. The author's
elimination log also replays identically.

**Degree 4, elliptic base.** This is correct. The cover would be unramified, so all restrictions are
squares, and the five orbits apply. The genus-one ones have ordinary nodes on crossings, with branches
transverse to a cell line, so they are ramified.

**Degree 4, rational root curves.** These need \(b\le3\).

- **\(b=0\).** Excluded by the all-square classification.
- **\(b=2\) (14 orbits) and nine \(b=3\) orbits.** At most one non-square restriction, so these are handled
  by the eight-line gluing.
- **The other 21 \(b=3\) orbits.** I checked the binary-form formulation:
  - the square conditions \(8A^2D=B(4AC-B^2)\) and \(64A^3E=(4AC-B^2)^2\), and \(B=0,\ D^2=4CE\) when
    \(A=0\), are the exact conditions for a binary quartic to be a square;
  - the normalizations are justified (non-concurrency gives the nonvanishing evaluations);
  - the inequations are correct.

  All 21 saturations replay as the unit ideal. With `[1]` this is still valid, because a unit first
  generator means the ideal is the unit ideal. The author's own cross-check of this step (an
  \(\mathbf F_5\) search of one system) is not a proof; the replay is the certificate.

**Eight-line gluing, re-enumerated independently** (`part6_omit_quartics.py`, all classes, no orbit
reduction). The orbit counts are **33,024 / 16,512 / 16,904** for corner / side / centre, equal to the
author's.

- **Centre.** The isolated quartics agree with the author's 26 orbits, except for two family members:
  - the author lists the endpoint \(p=\infty\) of one family as isolated;
  - my list contains \(r^4-r^2t^2-r^2z^2+t^4-t^2z^2+z^4\). This is the \(p=1\) member of both families,
    and it is absolutely reducible: \(\prod(r^2+\omega^{\pm1}t^2+\omega^{\mp1}z^2)\).
- **The two centre families.** They are identical to the author's. My own check (`part6_omit_genus.py`)
  finds the parameters where a member is singular from the eliminant of the singular locus. At each one it
  computes the genus by Singular (rational parameters) or by the conic quotient (quadratic parameters).
  These special parameters and genera are exactly the author's, and no member is rational.
- **The two rational eight-line quartics.** They are the corner and centre ones, each with three ordinary
  nodes on crossings (Singular genus 0). My Hamburger–Noether branch count gives \(b=10\) (corner) and
  \(b=8\) (centre), consistent with "at least six" (`part6_rational_branches.out`). Every root component
  therefore has genus \(\ge2\).
- **Corner and side lists.** Compared up to the full eight-element group, as the author's canonical forms
  are, my isolated quartics equal the author's exactly: corner 29 orbits (163 images), side 21 orbits
  (107 images). Neither has a family. My genera (Singular):

  | Omission | Genus 0 | Genus 1 | Genus 2 | Genus 3 |
  |---|---:|---:|---:|---:|
  | Corner | 1 | 6 | 9 | 16 |
  | Side | 0 | 4 | 5 | 15 |

  All are absolutely irreducible. The only rational ones are the two above.
- **Zero patterns.** None of the 164 isolated quartics (all images, all lists) has both step-zero
  restrictions square. The families have both square only at \(p\in\{0,2/5\}\) and \(p\in\{0,2\}\), all
  reducible members. This is exactly the author's `quartic_zero_mixed.out`, re-derived on my own lists
  (`part6_zero_patterns.out`).

**Degree 5, rational.** The argument is correct. Odd degree and \(b\le3\) force three disjoint concurrent
triples; a diagonal cannot occur, so these are rows or columns. Each row gives \(L_{ij}=\ell_iq_{ij}^2\),
with the \(q_{ij}^2\) in arithmetic progression. The map to the square-progression conic is the standard
parametrization, so \(z=\ell_ih_i\) with \(h_i\) a harmonic quartic. Then \(z\) has five simple zeros,
three of whose 4-point subsets would have to be harmonic. I re-derived the five-point lemma: two harmonic
quartets normalize to \(\{\infty,0,1,-1\}\) and \(\{\infty,0,1,2\}\), and the other three 4-subsets of
\(\{\infty,0,1,-1,2\}\) are not harmonic.

**Degree 7.** The argument also holds: removing the common factor of the cubic \(q\)'s, five odd zeros are
impossible, and three force degree \(\ge3+3\cdot2=9\). It is not in the headline statement.

**Status of the rest.** Genus one over rational quartics (157 patterns) and rational quintics (30 patterns)
remain open, as stated.

## 5. Single-axis profiles 134 and 314 (claim 4)

**My recomputation** (`part6_profiles_*`):

- **Base curves.** Derived here from the group law with \(x([4]P)=x([2][2]P)\), checked numerically against
  the chord-tangent law. Each is a single factor of degree **49**, equal up to a constant to the sibling's
  `curves.py` factor (`part5_compare_curves.out`).
- **Kummer rank.** **4** at two primes (200,003 and 300,007), by the mod-\(p\) Walsh method. The lower bound
  transfers to characteristic 0 (PART5 review §1); the upper bound is the descent argument checked in the
  PART5 review.
- **Not finished.** My Singular genus and Hamburger–Noether runs on these degree-49 curves (multiplicity-30
  and multiplicity-16 points) did not finish in about 15 minutes, and I stopped them
  (`part6_branches_134/314.out`, exit 143). The plane genus 34 and the branch count 9 therefore rest on the
  author's certificates. I replayed both identically (`axis_base_genus.py`, and `profile_contact_branches.py`
  for 134 and 314 in 34 s and 59 s) and checked the arithmetic below.
  For the multiplicity-30 point the author's description has the same shape as the norm-3 cases, which my
  independent HNE run confirmed in the PART5 review: double cell tangents give six smooth branches with one
  odd contact each, and the non-cell quartic slopes give branches with even contacts.

**The author's genus 34.** It comes from the relation-surface computation in `axis_base_genus.py`
(replayed identically):

- arithmetic genus \(4(a^2+b^2+c^2)-5=99\);
- 23 ordinary pole nodes;
- \(\delta=3\) at the triple pole;
- residual genus 73;
- 12 fixed points of the sign involution, so the plane genus is \((73\cdot2+2-12)/4=34\). Riemann–Hurwitz
  for the double cover gives \(2\cdot73-2=2(2g-2)+12\), so \(g=34\).

The arithmetic checks.

**Root genus.** \(1+16\cdot33+16\cdot9/4=565\). The figure 277 for \(132\) was recomputed in my PART5 review.

## 6. Are the author's replays independent? (claim 5)

| Replay in `part6_crosschecks.py` | Independent in the rule's sense? |
|---|---|
| Branch-support orbit counts (degrees 3–5) | **Yes.** A separate enumeration of mask multisets, with loads and \(\delta\) bounds recomputed. |
| Cubic contact assignments (128 in 27 orbits), one system eliminated | **Partly.** The enumeration is separately coded but uses the same contact model; only 1 of 27 systems is eliminated. My census eliminates all 128. |
| Pure and eight-line gluing | **No.** Burnside counts and one interpolated template per case; the kernels are not re-enumerated. My full re-enumerations (§§1, 4) supply this. |
| Quartic geometry (factors, nodes) | It checks properties, not an enumeration. Fine. |
| Mixed parity patterns, all 18 block/degree systems | **Yes.** |
| Mixed values and compatibility, 6 signs in 2 patterns | **Yes, but on a very small range.** |
| Implicit-fibre ranks and specialization products | They check certificates, not an enumeration. Fine. |
| Cubic system 0; one three-branch system over \(\mathbf F_5\) | **No** as certificates (one case; an \(\mathbf F_5\) search proves nothing over \(\mathbf C\)). The exact replays are the certificates. |
| Single-axis profiles | Separate checks of the table, the characters and the gradient ideals. Fine. |

The script also uses `sat(...)[1]` in its cubic check. As elsewhere, this is conservative.

## 7. Findings

**(a) Clear defects.** None.

**(b) Fixable gaps.**

- **b1.** PART6 calls `part6_crosschecks.py` the "independent replays" for every enumeration, but for the
  pure and eight-line kernel enumerations, the 128 cubic systems and the 21 binary-form systems it does not
  re-run the enumeration. The rule asks for this. The replays in this folder now cover the pure, eight-line
  and cubic cases. The README and PART6's table should cite them, and should say that the mixed sign
  screen has only a six-sign independent replay.

**(c) Weak concerns and wording.**

- **c1.** In this Singular build `sat` returns the ideal, so `sat(...)[1]` is its first generator. This
  occurs in `root_cubic_elimination.py`, `root_quartic_three_branches.py`, `quartic_mixed_exact.py`,
  `root_four_branch_systems.py` and `part6_crosschecks.py`. No conclusion changes. But in §1, "For each
  retained kernel the compatibility ideal has a single linear equation or a product of two linear
  equations" describes the first generator of the saturation, not the ideal. Drop `[1]`, rerun, and reword.
- **c2.** The isolated lists of the omission runs include family endpoints (\(p=\infty\)). Say so, so that
  the isolated and family cases are not double-counted when the lists are compared.

**(d) Optional remarks.**

- **d1.** The two rational eight-line quartics have exactly \(b=10\) and \(b=8\), not just "at least six".
- **d2.** The \(b=3\) rational-cubic pattern (rows) has a two-line proof: \(q_{i,j}^2\) linear in \(j\) with
  \(q\) linear forms would make the conic map constant.

## 8. PART5 rewording check

All four were applied correctly:

- the eight-mark sentence for the 28 distinct characters (b1);
- Auel–Singer Proposition 3.6 with the naming remark (c1);
- the split into "Proved here, smooth cubics" and "Open here, singular cubics" (c2);
- the Result now says the differential and the directions are not computed (c3).

(PART6 has since closed the singular cubics, §4.)

## 9. Replays of the author's scripts

`part6_replay.sh` reran every script in PART6's reproduction block at commit `c235dee` (niced, 2.5 GiB cap).
The outputs are **identical** to the stored logs, apart from the timing line that the author's runner
appends to `quartic_mixed_screen.out`. This covers:

- the full `quartic_linear_gluing.py` run (same counts, same 16 kernels);
- `quartic_linear_verify.py` and `quartic_root_checks.py`;
- the six mixed-block scripts;
- `root_branch_masks.py`, `root_cubic_contacts.py` and `root_cubic_elimination.py`;
- `root_quartic_three_branches.py`;
- `axis_base_genus.py` for both profiles;
- `quartic_omit_checks.py` for all three omissions;
- `part6_crosschecks.py`.

The longest run was 258 s (`quartic_mixed_wronskian.py`), and the peak RSS was 182 MiB.

## 10. Paste-ready README row and safe statements

**README row:**

| Squares of squares, part 6: quartic contact calculation and low-genus census through plane degree five | Refereed ([review](reviews/squares-exceptional/REVIEW-PART6.md)): no defect. The pure and eight-line gluing censuses and the singular-cubic census were re-enumerated independently and agree exactly. The quartic anomaly classification is conditional on Prior line, conic and two-coordinate exclusions. Genus-one root curves over rational quartics (157 patterns) and over rational quintics (30 patterns), and plane degree \(\ge5\) anomalies, remain open. |

**Statements safe to put in the README:**

1. *"An integral plane quartic whose nine cell restrictions are squares is, up to the plane symmetries, one
   of five: \(J_0\), \(J_1\), \(2r^4-r^2(t^2+z^2)+t^2z^2\) and two genus-3 quartics."* Level: exact
   computation, independently re-enumerated. Prior: none.
2. *"Over the positive distinct-entry chart, the six-mark anomalous curves with plane image of degree at
   most four are exactly the 16 lifts of \(J_0\), and they carry no primitive rational board."* Level:
   exact computation and written proof, refereed. The mixed-block sign screen has only a small independent
   replay. Prior: the earlier attack's exclusions over lines and conics and of relations on at most two
   coordinates.
3. *"The nine-root (magic-square) surface contains exactly 128 conics, the rational conics over the two
   step-zero lines; this answers the question left open in Auel–Singer, Remark A.2."* Level: written proof
   from three exact censuses, each independently re-enumerated. Prior: none.
4. *"No curve of geometric genus at most one on the nine-root surface meets the distinct nonzero chart with
   plane image of degree at most three, and no rational curve does with plane image of degree at most
   five."* Level: exact computation (cubic census independently re-enumerated) plus written proofs (degree
   5 harmonic-quartet argument), refereed. Prior: none.
5. *"The three norm-\(\le4\) single-axis profiles surviving the local sieve, \(132,134,314\), have
   root components of genus 277, 565, 565."* Level: computation with certificate. For 277 everything was
   recomputed independently. For 565 the curve and the Kummer rank were recomputed, and the plane genus and
   branch count were replayed (§5). Prior: none for the genera; the sieve table is refereed elsewhere.

**Must be reworded:** b1 and c1 (c2 optionally).

## 11. What I did not check

- An independent implementation of the mixed sign screen and of the mixed exact and Wronskian stages. I
  replayed them and audited their soundness only.
- The Prior inputs themselves.
- The plane genus 34 and the nine branch places of \(134,314\) by a method other than the author's. My
  Singular and Hamburger–Noether runs on the degree-49 curves did not finish and were stopped (§5).
- The "smaller systems" plan in §3 of PART6 and its counts (14,273,994,240, …): they are counts of
  systems, not results.
- The 157 + 30 open four-branch patterns.

## Reproduction

`PY` is a Python with sympy, python-flint and cypari2; `SINGULAR` is the Singular binary. Run everything
from `reviews/squares-exceptional/` with `nice -n 19`.

~~~sh
bash part6_replay.sh "$PY" "$SINGULAR"                # author replays -> part6_author_*.out
bash part6_pure_quartics.sh "$PY"                     # all 2^20 pure-block classes (4 slices)
bash part6_omit_quartics.sh "$PY"                     # corner, side, centre omissions
"$PY" -B part6_quartic_compare.py                     # comparison with the author's lists
"$PY" -B part6_omit_genus.py "$SINGULAR"              # genera, rational members, families
"$PY" -B part6_zero_patterns.py                       # step restrictions on all lists
"$PY" -B part6_rational_branches.py "$SINGULAR"       # b for the two rational eight-line quartics
python3 part6_cubic_census.py "$SINGULAR"             # independent singular-cubic census
"$PY" -B part5_profiles.py equations 134 314 > part6_profiles_equations.out
bash part6_profiles.sh "$PY" "$SINGULAR"              # ranks, genus, branch data for 134 and 314
~~~

| File | Content |
|---|---|
| `part6_pure_quartics.py`, `.sh`, `_0..3.out` | All \(2^{20}\) pure-block sign classes: own gauge, prime and derivative condition; leaves reconstructed and factored |
| `part6_omit_quartics.py`, `.sh`, `_0/_1/_4.out` | The same for the corner, side and centre omissions |
| `part6_quartic_compare.py/.out` | Orbit counts and quartic lists against the author's |
| `part6_omit_genus.py/.out` | Genera, absolute factorization, rational members, family special parameters |
| `part6_zero_patterns.py/.out` | Step-zero restrictions on all lists and families |
| `part6_rational_branches.py/.out` | Branch places of the two rational eight-line quartics (\(b=10,8\)) |
| `part6_cubic_census.py/.out` | Independent singular-cubic census: 128 systems, all empty; controls |
| `part6_profiles_equations.out`, `part6_profiles_rank_134/314.out`, `part6_profiles.sh` | Profiles 134 and 314: curves from the group law, Kummer rank 4 at two primes |
| `part6_branches_134/314.out` | Unfinished Singular genus and branch runs on the degree-49 curves (stopped, exit 143) |
| `part6_replay.sh`, `part6_author_*.out` | Replays of the author's scripts, all identical to the logs |
| `part5_profiles.py`, `part5_branches.py`, `part5_compare_curves.py/.out` | PART5-review tools, extended here to \(x([4]P)\) and the degree-49 curves |

None of my jobs is left running.

