# Attack log

Chronological. One entry per event: what was tried, what came out, where the evidence is.
Dead ends get one sentence and stay in the log.

## 2026-12-03

- Attack opened. Tracks started in parallel: literature review; review of the two prior attacks; Lean
  infrastructure; classical track; general statement; second test case; exotic approaches.
- Mission revised on the owner's decision. The threshold "rank deficiency at least `dim V`" was wrong for
  the nine cell points: the sharp anomalous index is claimed to be 6, not 4, so classical bounded height
  reaches rank at most 3 and ranks 4–6 form a barrier where rationality must be used. Work reorganised
  into stages 0 (recompute the indices), I (explicit bounds for rank ≤ 3), II (the barrier: programmes A
  and B), III (a specialisation theorem for twist families). Results of the earlier attacks may now be
  published here, labelled as prior work.
- Second wave of tracks: anomalous index of the gap embedding; referees for three unrefereed prior
  reports (count of marks, same-axis pairings, rank 2 by the Gram route); programmes A and B.
- Review of the earlier cube attack's manuscript finished (summary in `docs/prior-work-cubes.md`). It
  already contains qualitative finiteness of marked rank two and an effective but astronomically large
  bound at rank one (`log Z < 1,629,000`). Its five walls, in order: explicit bounds at rank two; the
  exceptional curves and moving parameters at rank three; ranks four to six, where a frozen-cross curve
  removes every physical point from the open sets; the gap-curve product at rank nine and above; the
  generic sector. Next: an effective version of rank two along the manuscript's own architecture
  (`classical/rank2-effective/`).
- Review of the earlier squares attack finished (summary in `docs/prior-work-squares.md`). New deduction:
  the six-mark surface in `E^6` has anomalous index 2, so "both axes of rank two" lies inside the
  classical bounded-height range; referee assigned. The earlier attack already has statements of the
  Programme B type for squares (independence of the axis marks below an explicit height threshold in
  terms of the step class). Next: the anomalous curves through physical points and an effective roadmap
  for the (2,2) sector (`squares/exceptional/`).
- Own heavy-compute slot built and smoke-tested (one job at a time, single thread, 3 GiB).
- Referee report on the count of marks: the prior claims are correct as stated (nine independent
  sections, integral basis over `Q(X)`, Albanese multiplicities of the gap covers).
- First new statements of this attack, both awaiting referees: a counting bound `O(Z^{4/3+ε})` for
  additive grids of distinct positive cubes, and rank criteria (rank ≥ 3, rank ≥ 4) for squares
  dominated by the common depth (`exotic/wildcard/`).
- Dead end: the leading-order Gram model of the earlier attack cannot exclude rank two by itself. Exact
  rank-two (and rank-three) solutions of the model exist; no infeasibility certificate can exist. Next
  attempt: constraints the model omits (compatibility of exact relations across blocks, torsion bounds
  on Mordell curves, phase-sensitive floors), `classical/gram-cone/`.
- Lean: Lake project with pinned Mathlib and CI; 16 kernel-checked results (packet identities, repeated
  minimal depth at every valuation, the 512-subset classification of nine-cell patterns and its link to
  the additive cube grid).
- Stage 0, gap side (`stage0/gap-index/`, referee assigned): index 10 for 18 gap marks and for 27 marks
  with the cells; six further mixed marks on `y² = x³ + 16DG²`; Albanese of the joint Kummer cover
  isogenous to `E^50`; index 16 for the full system, so bounded height in the classical sense reaches
  joint rank 34 there.
- Referee report on the same-axis pairings: correct; the 9×9 Gram formula is now refereed here.
- Dead end (`exotic/tropical/`): cubic and Hilbert symbols with rational arguments give no global
  constraint on the local types (they cancel prime by prime; at `p ≡ 1 mod 9` the cubic symbol does not
  see the type; any admissible type distribution on a finite support is realised by a single packet), and
  the local Gram matrix is not a graph Laplacian or its Green operator (a negative principal minor at
  `p = 19`). Next attempt: symbols over the Eisenstein integers for whole squares (`exotic/reciprocity/`).
- The rank-two witness of the leading-order model was confirmed in exact arithmetic by the referee of the
  prior report, who also identified the missing constraint: a floor for a combination with non-unit
  Eisenstein coefficients, which forces equal marks and contradicts distinct ordinates in a row.
- Stage 0, cell side (`classical/geometry/`, referee assigned): index 6 for the nine marks and 2 for the
  packet, proved independently of the earlier attack by a matroid computation on the `K_{3,3}` incidence
  graph; degrees 18 and 472,392; frozen-cross curve of genus 82. First explicit number from the
  literature route: rank-one packet points have `ĥ < 2·10^56` (Viada's normalisation). Checcoli–Veneziano–
  Viada's torsion-anomalous point theorems do not apply directly to rank-one packet points.
- Generic sector (`exotic/generic/`, referee assigned): a finiteness statement valid at every rank on
  planes with four concurrent cell lines; general type of all linear sections through the positive
  chamber. Dead end: transferring a degree bound for rational curves to characteristic 5 through
  separability alone (over `F_25(T)` separable polynomial grids of unbounded degree exist and their
  union is Zariski dense). Next attempt: families of such planes and maps to fixed curves of genus ≥ 2
  on subvarieties (`exotic/fibrations/`).
- First result of this attack to pass an independent referee from another model family: the six-mark
  surface of magic squares of squares has anomalous index 2 (`reviews/squares-index/`).
- Literature reviews finished. Result for novelty: with index 6 the explicit literature (Viada's
  approximation by translates plus arithmetic Bézout) covers rank 1 only, with constants like `10^336` for
  plausible degrees; ranks 2–3 need a stronger approximation; Masser's specialisation theorem is the
  precedent for Programme B. Voutier–Yabuta: `ĥ(P) > (log|d|)/36 − 0.27` on `y² = x³ + 16d`.
- Packet level settled in the negative: rank-two packets are unbounded even for a fixed relation
  (`classical/packet-rank2/`); rank-two results must use the whole square.
- Rank two along the earlier manuscript's architecture (`classical/rank2-effective/`): first explicit bound
  of this attack for squares, `log Z < 2.679·10^25` in the large-class range on the isolated locus. Dead
  end: Manin–Demjanenko on the Faltings curves (each spans exactly an abelian surface, so rank-two points
  are out of its range); replaced by effective Chevalley–Weil via the free scalar action. Dead end:
  Viada's translates at index 7 or on rank-preserving quotients (the absorption condition `N > ms` fails
  on every proper quotient). Open: small classes relative to the height.
- Rarity (`exotic/rarity/`, referee assigned): squares of marked rank ≤ 4 are `O(Z (log 2Z)^94)` among the
  `O(Z^{4/3+ε})` grids, by short Cramer relations and a uniform bound for rational points on curves; the
  small-class sector is thin at every rank. Next: ranks 5–8, where the relation loci are surfaces and
  threefolds.
- Stage III, first form (`general/gram-formula/`, referee assigned): a general local Gram identity on the
  cyclic cover, unconditional Lang-type lower bounds with slopes 1/36, 1/16, 1/8 for the three twist
  families, and a pointwise specialisation theorem bounding relation coefficients by `(γ_r H/M)^{r/2}`;
  one family solved completely as a test. On a one-dimensional base this sits next to Silverman's
  specialisation theorem; the new content is expected for bases of dimension ≥ 2 (`general/theorem/`).
- Programme B checked and made explicit (`barrier/programme-b/`, referee assigned): `h/μ < 97` in a sector
  defined by two inequalities, hence absolutely bounded relation coefficients there (18,818 at rank 4);
  the proposal of the internal brief was right in substance, with the exceptional sectors now precise
  ("scale not explained by common poles" and "real closeness to the discriminant sextic"). Next: those
  two sectors (`barrier/programme-b/PART2.md`).
- Dead end: "the small-class set of a twist family is thin" as part of the general theorem. It is false for
  every `δ > 0` already on `P¹×P¹` with the class constant along one ruling (positive lower density). Next
  attempt: state the general theorem on the class-dominant region only, and treat fibrations of constant
  class separately (`general/theorem/`).
- Squares, exceptional locus (`squares/exceptional/`, referee assigned): a uniform degree bound for anomalous
  curves, two anomalous quartics, the eight-mark model, and a finite algorithm for an explicit height bound
  in the sector of two rank-two axes via character orthogonality and Riemann–Roch. Dead end: Viada's
  Proposition 5.1 directly on the surface (`6 < 4·2`); it is used on the support curves in `E⁵` instead.
  Next: evaluate the bound; complete the list of anomalous curves.
- Gram cone finished (`classical/gram-cone/`, referee assigned). Verdict on the earlier route: the
  leading-order model cannot exclude rank two (two exact solutions) nor rank three (an explicit family);
  what real squares satisfy beyond the model is a common kernel of exact relations and floors for
  Eisenstein-coefficient combinations. A sectoral explicit bound exists (600,000 on the canonical height),
  four orders of magnitude from the target. Next attempt: the complete model with integer vectors in `Z²`
  and exact certificates (`classical/gram-cone/PART2.md`).
- Programme A, first report (`barrier/programme-a/`, referee assigned): geometry of the first relation loci;
  dead end for now: Gröbner decompositions over `Q` within seconds; next: runs with real time budgets
  and a uniform genus bound for curves in `W_R`.
- Exceptional sets for cubes (`classical/exceptional/`, referee queued): exact but astronomically large
  description of `Z_6`, `Z_7`; on the physical chart only curves of span two or three can be exceptional.
  Dead end: enumerating the relation lattices allowed by the uniform degree bound. Next attempt: decide
  existence of span-two curves through physical points from the packet classification and small relation
  matrices (`classical/exceptional/PART2.md`).
- Dead end (`exotic/reciprocity/`, referee assigned): reciprocity over the Eisenstein integers. No parity
  or mod-3 law for the number of non-trivial phases of a grid, and a no-go statement for every finite
  family of Hilbert symbols of rational functions. Next attempt on "how rationality enters": root numbers
  and the parity theorem, which are global signs that are not locally trivial (`exotic/parity/`).
- Referee report on `exotic/wildcard/`: the counting bound, the fixed-twist search and the rank criteria
  hold (one repair, wording fixes). The referee also reconciles the two rank-two witnesses: the full model
  admits rank two only through exact relations, which is the branch to close.
- Rank two, large-class sector closed with a number (`classical/rank2-effective/PART2.md`, referee
  queued): `log Z < 10^95` for every square of marked rank two with `log|d| ≥ (1/10) log Z`, by a
  quantitative Chevalley–Weil argument on the matching curves; no effective Faltings is needed because a
  bound for the class bounds the height in this sector. Effective, astronomically far from the search
  range. Open: small classes (a conjectural uniform lower bound for the third eigenvalue of the Gram
  matrix), and the same for rank three (`classical/rank3-effective/`).
- Referee report on `exotic/generic/`: the any-rank finiteness on planes with four concurrent cell lines
  is correct as stated (no twists arise: the auxiliary genus-ten curve is defined over `Q` from the actual
  cell forms). Limits made explicit: finiteness plane by plane, no uniformity; for squares of squares the
  analogue would need five concurrent lines and at most three occur.
- Explicit Habegger for the cube fourfold (`classical/explicit-habegger/`, referee queued): the classical
  route now gives numbers independent of the twist class, `log Z < 3.86·10^9` (rank ≤ 3) and
  `3.32·10^9` (rank ≤ 2), on a dense open set whose complement is not yet explicit. Sixteen orders of
  magnitude below the large-class route, eight above the search range. Next: explicit sections in place
  of existence statements, the descent on their supports, and the decomposition of the constant.
- Rarity extended (`exotic/rarity/PART2.md`, referee queued): rank ≤ 5 gives `O(Z^{32/25})`; the small-class
  sector `|d| ≤ Z^{1/160}` is `O(Z^{131/100})` at every rank. Open for ranks 6–8: low-degree relation
  threefolds that dominate every 2×2 frame; such families exist (generic rank 8), so the case is real and
  needs the classification of Programme A.
- Referee report on the Stage III report: no defects. Confirms that an "exact identity" of the earlier
  attack (accepted by its internal referee) is false and that the two-sided interval is correct; an
  audit of downstream uses of the equality is assigned. Novelty, as the referee puts it: the lower bounds
  are implied by Voutier–Yabuta for two of the three families, and the specialisation bound is the
  classical lattice lemma; what is new, if anything, lies in the uniform statements for bases of
  dimension ≥ 2 (in progress).
- Fibrations (`exotic/fibrations/`, referee assigned): first locus on which squares are excluded outright at
  every rank, a non-linear threefold where the grid forces a non-trivial solution of Fermat's equation for
  exponent three; a second threefold with finitely many grids. Next: all loci of this kind, stated in
  terms of the entries of the square.
- Novelty audit finished (`literature/novelty-audit/`): methods are known; what is apparently new are the
  concrete indices, constants, sectors and witnesses. Recorded in the README.
- Rank three, large class (`classical/rank3-effective/`): explicit bounds on the isolated locus and on
  curves with free scalar action. Dead end for now: ramified curves of span three with small root degree,
  where Chevalley–Weil is not available and a uniform bound may not exist; the missing lemma is an
  effective height bound for their rational points in the positive chamber, or `log|d| ≤ α log Z + C`
  with `α < 1/10` on them.
- Referee report on the gap indices: correct (10 and 16, Albanese `E^50` proved in both directions). The
  referee stresses the standing limitation of all Stage 0 statements: they concern a generic point; at the
  sharp index nothing is known about physical squares, and the excluded set is not empty.
- Referee reports: Programme B is correct line by line (its consequence for rank ≤ 4 remains conditional
  on a prior result and is not finiteness); the reciprocity no-go statements are correct within a
  narrower scope than "direction closed" (laws for rational grids and parity laws over `Q` are not
  excluded). Audit of the false exact identity: no report of this attack uses it in a derivation; the
  published digest still printed it as exact and has been corrected.
- Coupled packets (`classical/coupled-packets/`, referee assigned): first exact exclusion of rank-two squares
  in a bounded range of relations, by enumerating integer configurations and solving one polynomial
  equation. With Programme B this is the shape of an effective theorem for the favourable sector: what
  is missing is the range (coefficients up to 112 instead of 2), the torsion case, or a uniform lemma.
- General theorem, second form (`general/theorem/`, referee assigned): a quantitative statement for families
  whose invariant-coordinate map has finite fibres (finitely many explicit relation loci plus an
  exceptional set of size `O(T^η)`), and two counterexamples showing that no such statement holds for
  arbitrary bases. Next: its instances for cubes and for squares of squares, to be compared with
  Programme B and the rarity counts.
- Referee report on Programme A: five of seven claims correct as stated; a real defect in the rank-5 example
  (an index slip that makes the printed lattice cut out points, not surfaces; repairable) and a latent bug
  in the planned decomposition script. The README's shorthand "finiteness for fixed R by Faltings" claimed
  more than the report and has been corrected.
- Referee reports on effective rank two: both parts correct; the cutoff `log Z < 10^95` for the large-class
  sector stands, conditional on one prior theorem (free scalar action).
- Explicit sections (`classical/explicit-habegger/PART2.md`): where a section can be written down, the
  constant drops from `10^9` to about 20, below the search range, but so far only for coordinate orbits.
  Next: mixed matrices.
- Dead end (`exotic/parity/`): root numbers and the parity theorem exclude nothing; all local sign
  patterns occur for cubes and for squares. By-product: a pair of step classes with all four curves of
  rank exactly two and no local obstruction. Next attempt: Selmer structure (Monsky matrices, Cassels
  pairing) and a targeted search in Mordell–Weil coordinates on such class pairs.
- Dead end as a practical bound (`squares/exceptional/PART2.md`): the uniform height bound for two rank-two
  axes obtained from general effective elimination is of tower type. Next: run the finite enumeration
  of anomalous curves; explicit sections orbit by orbit.
- Referee reports: packet rank two and the unboundedness at ranks 4–6 are correct, the latter sharpened
  (exact rank 6 on a dense open set is not shown); the Gram-cone report has no defect (its 600,000 cap is
  a conditional theorem whose sector may be empty). The referee found a wrong constant in a neighbouring
  report: the rank-one packet bound is about `1.2·10^65`, not `2·10^56` (a squared factor of Viada's
  constant was dropped in a script); README corrected, author notified.
- Squares of squares (`squares/effective/`, referee queued): no magic square of nine distinct squares with
  both axes of rank two and axis relations of coefficient size ≤ 40, by an exact local sieve; this is the
  attack's strongest statement about one of the two motivating problems so far.
- Exceptional curves for cubes (`classical/exceptional/PART2.md`): the Latin direction is settled (six
  curves over 2,568 torsion offsets, none physical); any physical span-two curve has degree ≥ 24.
- Stage 0 is refereed: index 6 for the nine marks and 2 for the packet stand, recomputed independently by a
  referee of another model family. Standing caveat, now in the README: nothing shows that physical grids
  lie in the open set at index 6. The same referee confirms the exact description of the exceptional
  sets and that at index 7 only span-two curves through physical points remain; the index-6 analogue
  rests on earlier lemmas that were never reviewed.
- Rarity is refereed (both parts): rank ≤ 4 and rank ≤ 5 counts and the small-class sector stand, with
  their dependence on prior geometric exclusions spelled out; the statements are purely asymptotic.
- External review input: thinness of the dependency locus is classical (Néron–Serre), so the general theorem
  must not present it as new; the README's sentence on Programme B's exceptional sectors described the known
  examples, not a theorem, and has been reworded. Authors and referees notified.
- CLAIM UNDER AUDIT, not a result: the author of the squares track claims an unconditional exclusion of
  magic squares of nine distinct squares with both axes of rank two (a Gram-matrix argument forcing both
  axes into the regime covered by the exact sieve). An adversarial audit by another model family has been
  started (`reviews/squares-22/`); the inputs it rests on (the squares Gram formula, the sieve) are
  themselves still under review. Nothing is claimed in the status table until the audits are back.
- Referee report on the fibrations report: all claims correct; the "Fermat exclusion" is Euler's theorem for
  exponent three in disguise and the finiteness statement leaves a non-empty explicit list (one residual
  line contains Ramanujan's taxicab identity and an undecided genus-ten curve).
- Gram route, verdict on its reach (`classical/gram-cone/PART2.md`): sectoral cap 40,000; exact residue-sector
  exclusions of rank ≤ 3; and a limit: the scalar argument cannot go below about 48.94 on the root scale,
  so it cannot reach the search range 27.6 by itself.
- Gap marks (`stage0/gap-index/PART2.md`): intersection form and Siu margin 35/531 for the 18-mark system.
  The bounded-height statement at index 10 (joint gap rank ≤ 8, no constant) is the first report's and was
  already in the earlier attack; it has no hypothesis on the cell rank, which is not the same as reaching
  cell ranks 4–6 (corrected after the referee's report, `reviews/gap-index/REVIEW-PART2.md`).
- Explicit Habegger, referee's verdict (`reviews/explicit-habegger/`): both parts are correct, and the root
  transfer `2 log Z ≤ 2ĥ_M + 6 log 3 + 8 log 2` is now proved without prior input. Two limits: the excluded
  closed set is inexplicit (no physical square is known to avoid it), and the coordinate-orbit bounds of the
  second report are empty.
- Dead end: coordinate rounding matrices in the explicit Habegger argument. On the Cayley chart the decoder
  forces the retained marks to carry about half of the total height, so the selected sectors contain only
  points of height below 3.85 and no physical square; every square of large height is assigned a mixed
  matrix. Next attempt: explicit small sections for mixed matrices (in progress).
- Programme B, second report (`barrier/programme-b/PART2.md`): `S ≤ T` alone gives `h/μ < 2000` in ranks
  ≤ 6, so the real sector is not an independent exception; the residual problem for ranks 3–6 is exactly
  the estimate `S ≤ aμ + b`. Membership of a board with nine distinct entries in an exceptional sector
  stays open. Unrefereed at the time of writing.
- Instances of the general theorem (`general/theorem/INSTANCES.md`): for cubes, boards of marked rank ≤ 8
  outside an explicit finite union of relation loci number `O_η(Z^η)`; for squares of squares the same with
  `E^η`. Unrefereed at the time of writing.
- Rank-one theorem in Lean (`classical/rank-one/`): more finite steps are kernel-checked (equal indices,
  the word `(1,2,3)`, emptiness of mask intersections); four elementary obligations remain as named,
  unproved hypotheses next to the deep height inputs.
- Dead end: a uniform version of the two-prime argument of the Gram route. In rank two every independent
  pair of reductions has the same word kernel, so changing the primes cannot produce an eighth short word;
  the 227 congruence-neighbourhood exclusions stand but do not extend to all squares this way.
- Squares of squares, referee's verdict on the exceptional curves (`reviews/squares-exceptional/`): both
  reports correct as stated. The tower bound is a proof that an explicit bound exists, with sketched
  constants; the anomalous locus is finite but not classified (two quartics known).
- Searches by Mordell–Weil coordinates (`exotic/parity/PART2.md`): no square of cubes in the classes
  68, 181, 199 below canonical height 4,096 / 16,384 / 32,768, hence largest root above `10^889` there;
  Selmer filters for squares of squares pass a positive proportion of class pairs and exclude nothing.
- General theorem, referee's verdict (`reviews/general-theorem/`): no clear defect; Theorem 5a holds as
  stated for the three twist families over any fixed number field, and the dependence of the finite union
  on the exponent is necessary. One wording repair (the locus of infinite fibres is not treated). The
  general constants are effective only in principle.
- Lemmas of the earlier attack behind the index-6 trimming, the rarity counts at ranks 3–4 and the
  rank ≤ 4 consequence of Programme B (`reviews/exceptional/REVIEW-PART3.md`): re-derived by our referee,
  correct. The `10^95` rank-two bound stays conditional (free scalar action: only the global step checked).
- Explicit sections for mixed matrices (`classical/explicit-habegger/PART3.md`): one more relation lattice
  excluded algebraically; an obstruction on positive-dimensional fibres of the exact matrix. Unrefereed.
- Special loci (`exotic/fibrations/PART2.md`): Ramanujan's line has no completion with largest root up to
  `3.6·10^9`; the genus-four Jacobian is simple of rank ≥ 4, so Chabauty does not apply. Unrefereed.
- Squares of squares, referee's verdict on the Gram formula (`reviews/squares-gram/`): correct, no defect;
  the coupling between the axes is an exact identity at every odd prime.
- Squares of squares, anomalous curves (`squares/exceptional/PART3.md`): classified up to degree 3 (none
  through the physical locus); quartic charts timed out; boundary sections bound `log e` by about 211 on
  393 of 465 orbits. Unrefereed.
- Barrier, exact rank six (`reviews/unboundedness/REVIEW-RANK6.md`): the proof that points of exact rank 6
  have unbounded height on every non-empty open subset of the fourfold is refereed and correct. Mixed
  sections (`reviews/explicit-habegger/REVIEW-PART3.md`): correct, one unevaluated prescription repaired.
- Instances of the general theorem, referee's verdict (`reviews/general-theorem/REVIEW-INSTANCES.md`): no
  clear defect for cubes or for squares of squares; one sentence of wording (positive boards).
- Programme B, second report, referee's verdict (`reviews/programme-b/REVIEW-PART2.md`): no clear defect;
  `S ≤ T` alone gives `h/μ < 2000`. The "missing estimate" is equivalent to the ratio bound itself.
- Coupled packets, referee's verdict (`reviews/coupled-packets/`): the exclusion for `Δ ≤ 3` is correct.
- Dead end: settling rank two in the favourable sector by enumerating lattice configurations up to
  `Δ = 112`. The count grows like `Δ⁸` (about `10^20` boards) and the cut that works for `Δ ≤ 3` fails at
  `Δ = 4`. Next attempt: exact fibre computations lattice by lattice with structural pruning, and the
  gap-mark route of Programme B.
- Rank three, large class, referee's verdict (`reviews/rank3-effective/`): no significant issue; the
  bounds depend on the earlier attack less than the report said (the free-action theorem is not used).
- Parity and Mordell–Weil searches, referee's verdict (`reviews/parity/`): no defect changes a result; the
  exclusion on the classes 68, 181, 199 is replayed and re-implemented; one proof in the first report used
  the wrong layout (statement true, proof repaired by the referee).
- Special loci, second report, referee's verdict (`reviews/fibrations/REVIEW-PART2.md`): no significant
  issue; the Ramanujan-line sieve re-implemented independently and extended to largest root `3.6·10^10`.
- Gram route, parts 2 and 3, referee's verdict (`reviews/gram-cone/REVIEW-PARTS-2-3.md`): no clear defect;
  all 227 certificates replayed with independent code. Two sentences of the README summary were wrong as
  written (a self-contradictory quantifier and "one plane per marking") and are replaced.
- Programme B, third report (`barrier/programme-b/PART3.md`): the six gap twists. Off a set of
  `O(Z^{δ+ε})` boards the relation lattice of the eighteen gap marks has a bounded basis at every rank;
  the gap curves have rank bounded by the number of prime factors of the class. Unrefereed.
- Dead end: a finite classification of rank-one gap packets (the gap analogue of the scalene rank-one
  theorem). Every primitive triple of distinct indices occurs, already on one twist
  (`stage0/gap-index/PART3.md`). What survives is a count: `O(Z^{1/8}√log Z)` grids with at least four rank-one
  gap packets, which includes all grids of joint gap rank ≤ 8 with six distinct gap classes (refereed,
  `reviews/gap-index/REVIEW-PART3.md`; the count is asymptotic).
- Rank two in the favourable sector (`classical/explicit-habegger/PART4.md`): isolated points have
  `log Z < 8.24·10^17`; the open part is the span-two curves at index 7. Unrefereed.
- Squares of squares, third report on anomalous curves, referee's verdict
  (`reviews/squares-exceptional/REVIEW-PART3.md`): no clear defect; the boundary-section bounds are
  informative on 328 of the 393 orbits and superseded by an elementary argument on 65.
- General theorem, extensions, referee's verdict (`reviews/general-theorem/REVIEW-EXTENSIONS.md`): no clear
  defect; explicit constants reproduced; one finite union serves every exponent for squares of squares.
- Programme B, third report, referee's verdict (`reviews/programme-b/REVIEW-PART3.md`): no defect; the
  height floor on the gap curves is a proof for every class. The count `O(Z^{δ+ε})` is purely asymptotic
  (the hidden factor is still `Z^{5.2}` at `log Z = 10^6`), and the README now says so.
- General theorem, Theorem 5c (`general/theorem/THEOREM.md`): rank bounded by the number of prime factors
  when an isogeny survives twisting; sharper instance for squares of squares. Unrefereed.
- Class table for squares of cubes with `|d| ≤ 1000` (`exotic/parity/PART3.md`), referee's verdict
  (`reviews/parity/REVIEW-PART3.md`): correct; ranks recomputed in all 1,968 classes; the 733 classes of rank
  0 need no input from the earlier attack, only the 963 classes of rank one do.
- General theorem, Theorem 5c, referee's verdict (`reviews/general-theorem/REVIEW-5C.md`): no clear defect.
- Programme A, second report (`barrier/programme-a/PART2.md`): finiteness of rational physical boards for
  all five-packet systems on the six branches studied; one sector with no rational board at any rank
  (reduction to Fermat for exponent three); the three-conic locus decomposed. Unrefereed.
- Dead end inside it: Gröbner bases for the three-conic system over the rationals (no basis after 97
  minutes); replaced by an exact nested resultant on the Cayley correspondence.
- Span-two curves, third report, referee's verdict (`reviews/exceptional/REVIEW-PART4.md`): no significant
  issue; degree ≥ 27 for every physical span-two curve; the sieve at norm 7 is sound within its stated class.
- RESOLVED, the claim under audit above: no magic square of nine distinct positive squares has both axes
  of rank two. The adversarial audit (`reviews/squares-22/REVIEW.md`, `REVIEW-PART3.md`) could not break
  either proof: the coupled Gram argument with the pair sieve at bound 40 (sieve reproduced by a second
  implementation), and the later sieve-free argument (depth `> 0.4·log e` on both axes, coefficients ≤ 2),
  whose only computational input is the absence of boards with central root ≤ `2^18`.
- Gram route, part 4 (`classical/gram-cone/PART4.md`, unrefereed): the cell marks are coupled to the mixed Heron and Fermat (gap) marks; for marked rank at most two `√h ≤ √(7q+40) + (2/3)√q`, and every positive board of nine distinct cubes has `q ≥ 1/2`, so no board of marked rank at most two has `q ≤ h/100` on either axis. The general rank-two and rank-three height bounds stay open.
- REFEREED: the bounded-relation sieve for squares of squares at bounds 40 and 74 (`reviews/squares-effective/REVIEW.md`, different model family): no defects; bound 40 by a checked certificate and an independent stage-by-stage checker, bound 74 by a complete independent replay; the centre floor `e > 2^18` confirmed by a different method. With Heard's rank list the sieve alone excludes both axes of rank two for `e < 10^93`.
- Stage III: one-page summary with attributions (`general/theorem/SUMMARY.md`) and the gap-mark instance of Theorem 5c (asymptotic; excess exponent 10.54 at `log Z = 10³`). Not yet refereed as revised.
- Span-two curves, part 4 (`classical/exceptional/PART4.md`, unrefereed): norm-seven exclusion extended to mixed torsion offsets for unit-pivot packets and to 874 classes without a unit pivot; in the sector `h/μ < 97` coefficients ≤ 11, degree ≤ 508,084. The unrestricted norm-seven exclusion and the control of `S + ρ` on curves remain open.
- Special loci, part 4 (`exotic/fibrations/PART4.md`, unrefereed): the residual genus-four curve `h³ = t⁶ + (t+1)³ − 1` has exactly six rational points (elliptic Chabauty over a quartic field, Mordell–Weil sieve at 11); on the explicit threefold only the Ramanujan line `t = 1/3` can carry a positive grid, and whether it does remains open.
- REFEREED: Programme B, part 4 (`reviews/programme-b/REVIEW-PART4.md`, different model family): no defect. Wording repair: the single-packet counts `O(Z^{1+ε})` and `O(Z^{1/6+ε})` are asymptotic through the packing envelope; the fixed-class bounds are conditional on the earlier attack's coset exclusions. The constants of the 27-mark trichotomy are effective but astronomically large (the bound beats the trivial count only for `log Z` beyond about `10^241`).
- REFEREED: class table for squares of cubes to `|d| ≤ 3000` (`reviews/parity/REVIEW-PART4.md`, different model family): correct; one labelling repair (in 79 rows, and five rows of the earlier table, only rank ≤ 1 is certified, not rank one) and one dependence to state (the rank-one exclusion at every height uses the earlier attack's Gram intervals and the floor 0.074, though not its packet classification).
- REFEREED: special loci, part 3 (`reviews/fibrations/REVIEW-PART3.md`, different model family): no significant issue; no rational and no elliptic curve on the root surface over any rational nine-line plane (Langer's logarithmic inequality leaves indices 2 and 4, excluded on rational planes by part 2); elliptic Chabauty at 7 recomputed with independent 7-adic arithmetic. README rows of parts 1 and 2 now say which of their bounds became vacuous.
- REFEREED: Stage III synthesis and the gap-mark instance of Theorem 5c (`reviews/general-theorem/REVIEW-SYNTHESIS.md`): no defect; four sentences of the summary page to reword (asymptotic caveats, one credit).
- REFEREED: squares of squares, rounding orbits (`reviews/squares-exceptional/REVIEW-PART4.md`): no clear defect; bounds informative on 399 of the 464 bounded orbits; in the last orbit only boards on `J_0` are excluded; completeness of the even-quartic classification rests on the author's computation (replayed and audited).
- REFEREED WITH A DEFECT FOUND: coupled packets, part 2 (`reviews/coupled-packets/REVIEW-PART2.md`, different model family). The sign/axis screen of the published enumerators rejected valid boards (4,538 of 70,300 combinatorial patterns; it never wrongly accepted), so the enumeration was not complete from `Δ = 4` on: 2 orbits dropped at `Δ = 4`, 29 at `Δ = 5`, 15 at `Δ = 3` with all words, 71 torsion candidates at `Δ = 1`. With the corrected screen every dropped board fails the report's later tests and an independent enumeration at `Δ = 5` matches, so the three headline exclusions stand. Lesson: an enumeration whose completeness carries a proof must be cross-checked against an independent direct implementation on a small range, and the cross-check kept in the replay.
- Squares of squares, final form (`squares/THEOREM.md`, not yet re-refereed): the author confirms both remarks of the auditor. The Gram test closes from `e = 24`; four distinct offsets force `e ≥ 65` (Gaussian integers), so no search is needed; both axes of rank at most two are excluded, so one axis has three independent marks, without Heard's theorem. The one-axis facts taken from the earlier attack (norm at least five; the shared-prime estimate) are proved in the same file.
- REFEREED: Gram route, part 4 (`reviews/gram-cone/REVIEW-PART4.md`, different model family): no clear defect. The centroid bound and the list of ten curves stand without any input from the earlier attack (giving `h/q < 178` at marked rank ≤ 2); `q ≥ 1/2` and `h/q < 100` are conditional on two results of the earlier attack, not one as the README said.
- Special loci, part 5 (`exotic/fibrations/PART5.md`, unrefereed): the Ramanujan line has no affine rational point (genus-two quotient of Jacobian rank one; reduction at 61 forces one disc at infinity; elliptic Chabauty over `Q(∛37)`). With part 4, also unrefereed, the explicit threefold carries no positive grid of nine distinct cubes. All ten rational elliptic quotients have positive rank, so no rank-zero shortcut exists.
- Span-two curves, part 5 (`classical/exceptional/PART5.md`, unrefereed, and resting on an unrefereed input): in the sector `h/μ < 97`, `S + ρ < 8·10^19 + 6R` with an explicitly described residual mass `R` (torsion-neighbourhood primes and a few small primes); bounding `R` is open.
- Dead end: degree, genus and field-degree bounds on a span-two curve give no absolute height bound by themselves; a Jacobian-rank test on the catalogue of curves is not available.
- REFEREED: special loci, part 4 (`reviews/fibrations/REVIEW-PART4.md`, different model family): the genus-four curve `h³ = t⁶ + (t+1)³ − 1` has exactly six rational points; no defect; ranks, 43-adic discs, the 2-adic integrals and their zeros, 2-saturation and the sieve at 11 recomputed with the referee's own code. Wording repairs only.
- Class table, part 5 (`exotic/parity/PART5.md`, unrefereed): rank exactly one certified on the 79 undecided curves by `L′(E,1)`; generators on 78; the bound `Z > 5·10^13` for `|d| ≤ 3000` no longer uses the earlier attack's packet classification. One class (`d = 2887`) has no generator yet.
- REFEREED: gap marks, part 4 (`reviews/gap-index/REVIEW-PART4.md`): no grid with four or more rank-one gap packets up to `10^80`; exact computation with a proved completeness argument; an independent enumeration at `10^27` reproduces all 672 strips.
- Programme A, part 3 (`barrier/programme-a/PART3.md`, unrefereed): finite list of exceptional directions for boards with exactly four independent marks and finiteness for each fixed lattice outside it; the residual three-conic curve has exactly four rational points and no real point on its normalisation; its genus is only bracketed (10 to 7,624).
- Stage III, single union (`general/theorem/SINGLE-UNION.md`, unrefereed): conditional on Vojta's conjecture for points of bounded degree, one finite union contains every dependent board of nine distinct positive cubes. Unconditionally one union serves every `η ≥ 1/100`; smaller `η` is open.
- Lean, fifth round: 170 audited declarations; the two kernel-only versions of the exclusion of both axes of rank two are in the library; the 3-adic obstruction for `(1,1,2)` is proved (`no_progression_axis`).
- Infrastructure note: several referees were stopped by an API rate limit at about 14:25 and resumed after the reset; no result was lost.
- Coupled packets, part 2, repaired by the author after the review: both screens replaced, every range rerun, exhaustive comparison of the screen with the direct condition (70,300 patterns, no mismatch) added to the replay; corrected counts, same undecided orbits, same three headline exclusions. Awaiting the referee's confirmation.
- CONFIRMED: the repair of the coupled-packets enumerators (`reviews/coupled-packets/REVIEW-PART2-REPAIR.md`): the new screens are the direct condition; counts through `Δ = 5` re-derived from the committed code and byte-identical to the referee's corrected copy; the first report and the packet searches never used the defective screen.
- REFEREED: class table, part 5 (`reviews/parity/REVIEW-PART5.md`): no significant issue; rank exactly one on all 79 curves; `Z > 5·10^13` for every class with `|d| ≤ 3000` without the earlier attack's packet classification or Gram intervals (one Prior input left: the height floor 37/500).
- Gram route, part 5 (`classical/gram-cone/PART5.md`, unrefereed): `h < q_row + q_col + 4.669` at every rank; at marked rank exactly three `h < 11.338·max(q_row, q_col)` with no input from the earlier attack.
- Dead end: the centroid and rectangle inequalities do not transfer to a bound on `h/μ`; an exact family of real Gram data satisfies all of them with `μ = 9` and `h = 4n² + 1`. A comparison between the row differences and the lattice minimum is the missing ingredient.
- Programme B, part 5 (`barrier/programme-b/PART5.md`, unrefereed): in the exceptional sector `S > T` at marked rank two, `h/μ < 800` under an explicit valuation hypothesis (half of the excess), relation basis ≤ 923; no two cell marks of a board of nine distinct cubes are exact opposites, at any rank. The whole sector is still open.
- Dead end: the opposite-axis depth mechanism of the squares proof does not transfer to cube cells; a local configuration over `Q_5` and a global family with three distinct values have a relation with zero common depth on every transversal. What is missing is a global implication from one relation to a positive fraction of opposite-axis depth that uses nine distinct entries.
- REFEREED, second test case in final form (`reviews/squares-theorem/REVIEW.md`, adversarial, different model family, the text judged as a standalone proof): "I could not break it"; in any 3×3 magic square of nine distinct integer squares at least one axis has three independent marks. No search, no sieve, no unpublished input. Two one-line citation repairs; presentation points. The sector with one axis of rank two and the other of rank three remains open, as does existence.
- REFEREED (conditional statement): the single-union theorem for the nine cube cells (`reviews/general-theorem/REVIEW-SINGLE-UNION.md`): the deduction from Vojta's conjecture for points of bounded degree is correct; the complement is empty; the coefficient bound is not computable. The unconditional question for small `η` stays open.
- Lean, squares: parity of relations on an axis is proved (standalone `DyadicParity`); the kernel-only exclusion now assumes only the short relation from heights, and a rank-at-most-two variant exists.
- REFEREED: span-two curves, part 4 (`reviews/exceptional/REVIEW-PART5.md`): no mathematical error; one claim (three references on the whole `E[6]^7` menu at norm seven) exceeded the listed computations; the referee ran the twelve missing cases and they pass. Second time a referee finds a coverage gap in an enumeration; both closed.
- REFEREED: squares of squares, low-genus relation curves (`reviews/squares-exceptional/REVIEW-PART5.md`): no clear defect; the three enumerations that carry proofs re-implemented from the definitions and in exact agreement. The degree bounds 168,960 / 946,176 are a theorem only outside at most 66 uncomputed directions.
- Class table, part 6 (`exotic/parity/PART6.md`, unrefereed): per-class height floors replace the earlier attack's uniform floor; the bound `Z > 5·10^13` for `|d| ≤ 3000` then has no input from the earlier attack. No generator found for `d = 2887` (extended search); the class is excluded at every height through the 2-cover bound and the earlier Gram intervals.
- REFEREED: Programme A, part 2 (`reviews/programme-a/REVIEW-PART2.md`): no clear defect; a missing step of the genus certificate (birationality of the counted points onto the plane residual modulo `p`) supplied and checked by the referee; wording repairs.
- REFEREED: Gram route, part 5 (`reviews/gram-cone/REVIEW-PART5.md`): no significant issue; the report undersold two statements: `h < 11.338·max(q_row, q_col)` holds at every marked rank ≥ 2, and `h/q < 100` at marked rank exactly two needs no input from the earlier attack.
- REFEREED: Programme B, part 5 (`reviews/programme-b/REVIEW-PART5.md`): no clear defect. The exclusion of exact opposite cell marks holds for any rational additive grid of non-zero cubes with `D ≠ 0` (positivity is never used) and is now also kernel-checked in the Lean library. The conditional ratio bounds reproduce; the obstruction is a statement about the method.
- `squares/THEOREM.md` reordered after its review (theorem first, proof in dependency order, history at the end; two sentences added for the two citation repairs). The reviewed text is commit `848cb32`; a check of the reordered text against it is under way.
- REFEREED: class table, part 6 (`reviews/parity/REVIEW-PART6.md`): no significant issue; `Z > 5·10^13` for every class with `|d| ≤ 3000` now has no input from the earlier attack. The class table is complete for this range.
- Stage III, squares instance (`general/theorem/SQUARES-INSTANCE.md`): what the general theorem says for squares once both axes cannot be dependent; counts for exactly one dependent axis by restriction of refereed counts.
- REFEREED (conditional): span-two curves, part 5 (`reviews/exceptional/REVIEW-PART6.md`): no mathematical error; `S + ρ < 8·10^19 + 6R` holds conditionally on §§2–3 of the fifth explicit-Habegger report (still unrefereed); `R = 0` is a hypothesis on the point, not a property of the curve.
- REFEREED: explicit Habegger, part 4 (`reviews/explicit-habegger/REVIEW-PART4.md`): no significant issue; isolated points of marked rank two in the sector `h/μ < 97` have `log Z < 8.24·10^17`; a bound, not an exclusion, and conditional on the sector constant. Two independent confirmations in characteristic zero did not finish in 36 minutes and are recorded as not done.
- Squares of squares, part 6 (`squares/exceptional/PART6.md`, unrefereed): a contact and jet calculation closes all quartics (only the 16 lifts of `J_0` meet the positive chart through plane degree four); the 128 conics are complete; no rational root curve through plane degree five. The older Gröbner route for general quartics ran out of time on one chart and of memory on two; the contact calculation replaces it.
- Exceptional locus of the root varieties (`exotic/generic/SPECIAL-SET.md`, unrefereed): no rational or elliptic curve through the physical chamber on any rational nine-line plane, triple points included; conditional non-density (weak Bombieri–Lang) at every rank; the explicit exceptional set for cubes is open for non-linear surfaces and threefolds.
- PRIORITIES CHANGED (owner's decision, afternoon of 2026-12-03). Main line: the sector of magic squares of squares with one axis of rank two (target: both axes always have rank three). Second line: squares of cubes at marked rank two, uniformly in the class, by an exact coupling identity rather than better constants. Paused after their reviews: constants in the explicit height bounds, further generalisations of the general theorem, counting and rarity, exotic tracks without a line to the two targets, enumeration of relation lattices, the low-genus census.
- Squares, sector (2,3) (`squares/sector23/REPORT.md`, unrefereed): the count of primitive boards with central root at most `H` is `O_η(H^η)` for every `η > 0` with no exceptional curve omitted; emptiness is open.
- Dead end: bounding the axial Gram entries by the pole depths of the two diagonal marks fails pointwise (an explicit local family at `p = 41`).
- Lean, canonical heights: an external Apache-2.0 library (Tau Ceti) formalises Néron–Tate heights but needs a newer Lean and Mathlib than this project's pin; the square-specific estimates would still have to be written (`squares/lean/HEIGHTS-FEASIBILITY.md`).
- REFEREED (adversarial): the Ramanujan line has no affine rational point (`reviews/ramanujan-line/REVIEW.md`): no defect; with the refereed fourth report, the explicit threefold of the first special-loci report carries no positive grid of nine distinct rational cubes.
- REFEREED: the exceptional locus of the root varieties (`reviews/fibrations/REVIEW-SPECIAL-SET.md`): no significant issue; the geometric statements stand, the arithmetic ones are conditional on the named conjectures. This track is now paused.
- Coupled packets, part 3 (`classical/coupled-packets/PART3.md`, unrefereed): with no opposite marks as input the exact sieve decides `Δ = 6, 7` (word bound two) and torsion at `Δ ≤ 2`.
- Dead end for the exact sieve as a route to the uniform rank-two theorem: without a bound on `q/μ` the pair determinant is unbounded (explicit lattice data with `Δ = 8N − 1` satisfy `h/q < 100` and `q ≥ 1/2`; that family breaks the refereed inequality `h < q_row + q_col + 4.669`, but a centred variant satisfies all three, with `Δ` unbounded), so no finite run can finish; the missing piece is a ratio bound or a structural obstruction.
- REFEREED (adversarial): the sub-power count in the sector (2,3) of magic squares of squares (`reviews/squares-sector23/REVIEW.md`): no defect. Emptiness of the sector remains the target.
- The three rank-two classes 68, 181, 199 (`classical/rank2-classes/REPORT.md`, unrefereed): excluded for lattice coordinates up to 1,728 by an exact search; not decided at every height.
- Common finding of two independent lines for cubes at rank two (the exact sieve by pair determinant, and the per-class lattice search): every known scalar and residue constraint admits unbounded lattice configurations; the uniform theorem is reduced to an upper bound for one axial diameter `q` in terms of the lattice minimum, or to a structural exclusion that needs no such bound.
- Dead end for the main line (`squares/covers/REPORT.md`, unrefereed): the division covers of one axis have points everywhere locally above the distinct chart and irregularity zero, so neither a local obstruction on the covers nor a map to a curve of positive genus can exclude the sector with one axis of rank two.
- Programme A paused with `barrier/programme-a/PART4.md` (28 of 31 parallel configurations resolved; genus of the residual curve between 298 and 6,733), unrefereed.
- Lean, rank one for cubes: all 422 remaining mask rows and the shifted-ordinate specialisation are kernel-checked; `rankOne_scalene_line` depends only on the deep height inputs and the torsion of Mordell curves.
- Programme A, part 3 refereed (no clear defect; statement narrowed to an explicit finite box of directions and to exact marked rank four, per lattice). Programme A is paused.
- Squares of squares, part 6 (quartic contact calculation, 128 conics, low-genus census through degree five) refereed: no defect; three censuses re-enumerated independently. The low-genus track is handed over to the separate attack and closed here.
- Programme B, part 6 (unrefereed): exact cross-axis exclusion for cubes (diagonal sums of a rectangle differ), which excludes the unbounded lattice family on torsion-free twists. Dead end: one exact word plus local data cannot bound the opposite-axis depth (adelic counterexample); the seven simultaneous relations must be used.
- Cubes, rank two, uniform model (unrefereed). Dead end: the leading Gram and metric constraints alone are feasible at rank two with unbounded q/mu (exact rational family), so no certificate on that system can prove the theorem; arithmetic word constraints are needed. New: an exact depth identity through the 1 - omega isogeny.
- Special set addendum (eight-line degree test) refereed: no significant issues. The special-set track is closed here.
- Squares, sector (2,3), part 2 (unrefereed): rank one excluded on either axis from the Gram inequalities alone; relation bound 0.652 log e + 0.226. Dead end: local tests at any fixed finite set of primes cannot exclude the two-support profiles (0,q,1) (explicit family on E_4896); what remains is one explicit curve per two-support profile and arguments coupling all places.
- Squares, profile family (refereed, no defect in the report): strengthened sieve leaves 14,663 profiles of norm at most 74 at its stated precision (14,634 at higher 2-adic and 3-adic precision; three at norm five). Each residual profile has ONE certified good prime at which no test of any depth excludes it; tests at other primes can (an earlier wording of this log and of the README claimed more and was wrong). The Pell profiles have local mixed-rank points at every completion.
- Squares, profile curves (unrefereed): (1,4,5) excluded 3-adically at every height; (0,5,1) descends to a genus-two curve over Q(sqrt 2) of Jacobian rank at least three; (2,3,5), (2,5,3) undetermined (genus-25 quotients, residue discs at 43 remain).
- Coupled packets, part 4 (unrefereed): torsion-free rank two excluded through Delta = 11 at word bound two, using the rectangle exclusion. Dead end: any fixed finite set of the current prime tests, with the lattice and real inequalities, is passed by an unbounded family of integer configurations; only arguments using all places or the actual rational traces can give the uniform theorem.
- Rank-two classes 68, 181, 199 refereed (no significant issue): excluded in the coordinate box of radius 1728, hence Z > 10^110,200, 10^454,917, 10^1,378,227 (inputs of the earlier attack). No class is decided at every height.
- Squares, per-class lattice search (unrefereed): rank zero and one excluded at every height from the Gram inequalities (second route); no board in the 53 rank-two classes with squarefree n <= 1000 through marked coordinate radius 1024.
- Explicit Habegger, part 5 refereed (no significant issues): at marked rank two with log|d| >= (log Z)/10, log Z < 2*10^24 including points on curves, with no input from the earlier attack. The explicit-constants track is paused here.
- MILESTONE: second, slower referee pass on squares/THEOREM.md (independent rewrite of the whole proof): complete and correct; three one-line wording repairs applied. The theorem is now refereed twice inside the project.
- Programme B, part 6 refereed (no clear defect): the rectangle exclusion (12a) holds on every real additive grid with distinct entries along rows and columns; no input from the earlier attack.
- Squares, division covers refereed: local points at every completion and irregularity zero (negative results); orbifold fibrations over the line not excluded (open).
- Squares, sector (2,3): the obstruction page (squares/OBSTRUCTION.md). First layer: three explicit profile curves; 14,663 bounded survivors; an infinite Pell tail (0,n,1) with local boards at every completion. Local sieves, scalar heights, division covers and ordinary Chabauty are shown not to close the sector; the exact sign test of the Gram formula, arguments coupling all places and rational-parameter Chabauty remain live.
- Lean, rank one for cubes: rational torsion of Mordell curves killed by six is now a theorem (reduction at large primes 2 mod 3 and primes in progressions); the torsion hypothesis is reduced to one classical premise, the rational points of y^2 = x^3 + 1.
- Squares, sector (2,3), part 2 refereed (adversarial; could not be broken): each axis has rank at least two with no outside input; the only rank patterns left are (2,3), (3,2), (3,3); a rank-two axis needs e >= 1525.
- Squares, depth identity beyond the first digit: refereed with corrections. The two global theorems stand; the local valuation range of the first version was wrong (59-adic counterexample) and its verdict 'vacuous' was too strong: the size models tested exclude no profile (LP on all 14,663; uncapped numerical SDP on 4,535), but no impossibility theorem for depth arguments follows, since an exact board fixes the digits of one common S. The missing input for a uniform argument is an elliptic greatest-common-divisor bound for two independent points, known only conditionally on Vojta's conjecture and not uniformly in the twist.
- Cubes, rank two, second uniform report (unrefereed): exact rectangle depth identity (depth of the alternating rectangle word = sum of the two incident axial depths). Dead end: the squares coupling does not transfer through the 1 - omega isogeny (explicit local family with all individual depths zero and unbounded pairing contrast).
- Squares, step classes (unrefereed report; deductions from refereed theorems): both steps are congruent numbers of Mordell-Weil rank at least two, one of rank at least three; squarefree parts at least 1254 and 34; primitive centre root at least 85.
- Squares, the two-support tail (unrefereed): genus 24q^2 - 31, gonality 8, automorphism group of order 64 for every odd q. Dead end: no quotient or map to a curve of bounded genus and degree exists uniformly in q (Castelnuovo-Severi), so no single curve argument covers the Pell tail; a uniform elliptic gcd estimate would.
- Squares, two-support relations (unrefereed): a global quadratic-unit descent on all three columns excludes 70 of the 103 two-support residual profiles at every height (33 survive; (0,q,1): only q = 5, 29); two authors' implementations agree row by row.
- Lean, rank one for cubes: the last elementary premise (rational points of y^2 = x^3 + 1) is proved by descent; `rankOne_scalene_line` now assumes only the height inputs `RankOneDeepInputs`.
- Lean, squares theorem: kernel-checked from four height estimates per axis (`TwoAxisHeightBounds`); the coupled depth inequality, the Gram criterion, the board arithmetic and the numerical comparisons are theorems.
- Cubes, rank two, third uniform report (unrefereed): a global charge from coherent rectangles gives h/mu < 31,000 on a named sector (charged mass at least h/10); one determinant-six record excluded over Q_5.
- Cubes, rank two, uniform model refereed (no defect; scope repairs): the 1 - omega depth identity holds at places above p >= 5 (not at 2 or 3) and is a correct local ingredient, not a cross-axis identity; the feasible family stands and also passes the rectangle exclusion.
- Squares, the profile (0,5,1) excluded at every height (unrefereed): Chabauty at 3 on a genus-five quotient of Jacobian rank four. The first Pell profile is gone; the next one, q = 29, has no quotient of positive genus below 209.
- Squares, sector (2,3), part 3 (unrefereed): (0,q,1) excluded at every height for eight of the fourteen odd classes of q modulo 28; on exact relation curves the signed Gram equation forces all nine cells to be squares, so the remaining question is one of rational points.
- Squares, two-support relations to norm 500 (unrefereed): (1,0,7) excluded at every height by a second Gaussian descent onto a rank-zero elliptic curve. Dead end: the finite residue tests do not prove that only square-boundary pairs survive (eight counterexamples to the finite form through the prime 5000).
- Coupled packets, part 5 (unrefereed): torsion-free marked rank two excluded through Delta = 6 with arbitrary words (41 orbits, all excluded; two authors' certificates agree) and through Delta = 13 at word bound two. Marked torsion of order two or three is not covered.
- Lean, rank one for cubes: the hypothesis bundle is reduced to the canonical quadratic height, its limit characterisation (both published) and two Gram inequalities of the earlier attack; the height floor 37/500, the cyclic identities and the naive-height comparison are now theorems.
- Squares, multiple fibres (unrefereed). Dead end: the division covers are geometrically simply connected, so no fibration has a classical orbifold base of general type and the Colliot-Thelene-Skorobogatov-Swinnerton-Dyer paucity argument is unavailable; natural pencils on the nine-root surface have negative orbifold canonical degree.
- Programme B, part 7 and the obstruction page for cubes at rank two (unrefereed): the singleton obstruction is resolved by a coupling through all seven relations; the first uncovered case is an explicit 22 collision in class 68, approximated to any finite precision at 29 and at the real place by rational rank-two tuples with one exact relation. No fixed-kernel argument follows the branch; uniform exclusion needs control of the remaining kernels or of the mass outside ordinary pairs.
- Lean library: 206 audited declarations, the rank-one classification for cubes included (earlier state); CI green again with queued runs and a build cache.
- Cubes, rank two, second and third uniform reports refereed (no defect): the rectangle depth identity and its global charge stand; the comparison with Programme B's residual is conditional on the unrefereed part 7.
- Squares, per-class lattice search refereed (adversarial; no significant issue): rank table for n <= 1000 re-certified unconditionally (rank-two list = OEIS A062695); no board in the 53 rank-two classes to marked radius 1024, hence centre e > 10^272,898 there; 'each axis has rank at least two' confirmed by a second referee through a second proof.
- Squares, full-support relations (unrefereed). Dead end: the quadratic-unit descent that removes most two-support profiles excludes no full-support profile through the prime 251 (the two odd division denominators can share a prime).
- Squares, conditional Theorem C, refereed in a restricted form: the hypothesis on ALL pairs of independent rational doubles is false for every kappa < 1 (explicit family, with an arithmetic replay); what the referee signs is the implication for the pairs arising from rank-two board axes, with kappa < 23*sqrt(3)/40. Unconditionally the sector (2,3) remains open.
- MILESTONE: second, slower referee pass on 'each axis of a magic square of nine distinct squares has rank at least two' (complete rewrite, exact tests): complete and correct. Both headline statements about squares now have two referee passes.
- Squares, second descent (unrefereed): every endpoint profile with a^2 + b^2 = 2*5^(2k) excluded at every height; 31 of 33 two-support profiles to norm 74 and 212 of 233 to norm 500 survive both descents; the next endpoint cases lead to elliptic curves of positive rank.
- Lean: an isolated branch builds the library on Lean 4.36 with the Tau Ceti library and proves the canonical-height bridge for the congruent-number curves.
- Coupled packets, part 3 refereed (no significant issue): torsion-free rank two excluded for Delta <= 7 at word bound two and Delta <= 3 with arbitrary words; any marked torsion for Delta <= 2.
- Squares, the two-support tail refereed (no clear defect): genus, gonality, automorphism group and the absence of quotients of bounded genus stand for every odd q; maps of growing degree, isogeny factors and correspondences are not excluded.
- Squares, the triangles (2,3,5) and (2,5,3) (unrefereed). Dead end for curve methods as they stand: no curve of positive genus below 25 receives a map from the root components over Q, Q(i) or Q(sqrt 2), and every simple factor of the Jacobian has dimension at least 25; both profiles remain open.
- Squares, step-class corollary refereed (no mathematical defect). CREDIT CORRECTED: rank at least two for both step classes and the floor 34 are due to Heard's working paper (after Cilleruelo-Granville); the rank-three half and the floor 1254 are new here. 'Exactly seven rank-three classes through 5000' is certified modulo four rows that rest on PARI's Cassels pairing alone; the floors do not depend on them.
- Squares, first profile-curves report refereed (no defect): no board has a (1,4,5) relation on either axis at any height (3-adic), re-derived independently; the 177 exclusions reproduced; the genus-two descent for (0,5,1) and its rank at least three reproduced.
- Programme B, part 7 refereed (no defect): the norm bound holds uniformly at marked rank two; the three determinant-six eliminants recomputed independently; the class-68 branch is a local model of the 22 type, not a claimed rational survivor.
- Squares, the family (0,q,+-1) at all primes (unrefereed): excluded at every height for more than 99% of odd q and for every non-Pell q below 3400; q = 3401 passes every prime to 10^6, so the Pell law is not established. Dead end: the Pell index 29 survives every finite abelian descent and congruence sieve at its rational boundary; only a Chabauty-type argument on a genus-209 quotient is named as sufficient.
- Cubes, rank two, fourth uniform report refereed (no defect): the multipliers and the small- and bad-prime bound stand; three of the five unpaid local records recomputed independently; the class-68 word exclusions are conditional on Programme B's part 8 (in progress) and exclude words, not shapes.
- MILESTONE (cubes, rank one): the two Gram inequalities, the last input of the kernel-checked classification that was neither published nor refereed here, are refereed in this repository (three packet estimates at 2, 3 and the real place, and their assembly). The uniform rank-one theorem is now Lean-checked modulo published height theory and a refereed written estimate.
- 2026-12-03. Cubes, rank two: the exclusion over `Q_5` of the 37 determinant-seven labels refereed by a different model family, no defect (`reviews/rank2-uniform/REVIEW-PART5.md`): all 263 residue footprints recomputed and excluded by independently coded tests, for every twist class. The statement covers these 37 labels only; that they are all the torsion-free labels of determinant seven is the census of the sixth coupled-packets report (in progress, unrefereed). The Part 4 cutoffs hold with the constant 0.677 that does not depend on the earlier attacks.
- 2026-12-03. Cubes, rank two, sixth report of the determinant sieve (`classical/coupled-packets/PART6.md`, unrefereed): with arbitrary packet words the exclusion stands at determinant 7 for torsion-free marks, 5 for marked torsion of order three and 4 for order two. First survivors: 10 torsion-free labels at determinant 8, 56 labels with torsion of order two at determinant 5. The algebraic stage grows 41, 460, 2,361 leaves at determinants 6, 7, 8: the bounded method does not converge to a uniform theorem by computing further; a bound on the determinant is the missing statement.
- 2026-12-03. Squares, full-support relations: the descent report refereed by a different model family, no clear defect (`reviews/squares-full-support/REVIEW.md`). The scheduled single-prime unit tests exclude no profile (5,695 of 14,560 have a test, 8,865 have none). Exact coprimality of the two odd denominators fails for (2,3,5) and (2,5,3), but the referee shows that at good primes the common primes lie in an explicit set of eight resultant primes per profile: a descent with those primes added to the twist set is not ruled out (next attempt).
- 2026-12-03. Squares, mechanisms not tried before (`squares/fibrations/UNTRIED.md`, unrefereed): the diagonals of a board with a deficient axis are primitive, which gives a Gaussian factorisation of the two steps and excludes prime-power centres; for (2,3,5) and (2,5,3) an exact denominator and height identity for the short lattice generator gives `K_S > (7/12) log e + (7/6) K_D`. Dead end in the same report: the diagonal unit tests and the two-axis size model exclude neither profile (all four sign orientations survive through the prime 251; the size model has an explicit feasible point). Next attempt: a descent that uses the coprimality of the two Gaussian factors, and a descent with the referee's eight resultant primes added to the twist set.
- 2026-12-03. Squares, multiple fibres: the negative result refereed by a different model family, no clear defect (`reviews/squares-fibrations/REVIEW.md`); the census of all 2,776 conic pencils recomputed independently. The surfaces are simply connected, so the double-fibre argument of Colliot-Thélène, Skorobogatov and Swinnerton-Dyer has no étale cover to work with.
- Dead end (2026-12-03, the Gram author's mid-task note, unrefereed): the descent for (2,3,5) and (2,5,3) with the referee's resultant primes added to the twist set does not form a covering on the strength of the two-support argument: each of the three norm forms has its own simple geometric zero away from all division poles, cells and chord intercepts, so neither the norm nor its valuation parity follows from the relation. After all cell residues the shared odd denominators can occur only at 7321 or 1310999, resp. 521041. Next attempt: the descent through the Gaussian factors of the centre.
- 2026-12-03. Squares, three all-height exclusions refereed by a different model family (first pass each, no clear defect): no relation of magnitudes (0,5,1) on either axis (Chabauty at 3 on a genus-five quotient, rank at most 4 by an unconditional 2-descent; `reviews/squares-profile-curves/REVIEW-PART2.md`); no relation of magnitudes (1,0,7) (a rank-zero elliptic curve after one Gaussian descent; `reviews/squares-profiles/REVIEW-PART3.md`); 70 of the 103 two-support profiles of norm at most 74, and the profiles (0,q,1) for q in eight classes modulo 28 at every norm, by a quadratic-unit descent (`reviews/squares-profiles/REVIEW-PART2.md`). A second, slower pass is queued before any of these is quoted outside the repository.
- 2026-12-03. Squares, the three-column unit descent refereed by a different model family, no clear defect (`reviews/squares-sector23/REVIEW-PART3.md`): for `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)` neither outer mark of an axis is `±[q]` times the central mark, at every height; no search and no unrefereed input. Not covered: `q ≡ ±1, ±5, ±13 (mod 28)`, which contain the Pell indices 5, 29, 169.
- 2026-12-03. Cubes, Programme B, eighth report (`barrier/programme-b/PART8.md`, unrefereed): on class 68 a rectangle word `b·S_1 = a·S_2` forces `a ≡ b (mod 9)`, which excludes the word `7·S_1 = 13·S_2` of the refereed local model at every height. The obstruction of the `22` type survives with a new explicit word: `10 : 1` has real and 401-adic grids approximable by rational rank-two tuples. Eight ratios remain in the mass sector; the next test is at 3 (`E_2/E_3` of the two zero-row marks).
- 2026-12-03. Cubes, rank two: all 66 first survivors of the determinant sieve (10 torsion-free labels at determinant 8, 56 labels with torsion of order two at determinant 5) excluded over `Q_11` uniformly in the twist (`classical/rank2-uniform/PART6.md`, unrefereed). Subject to the unrefereed census the bounded exclusion stands at determinant 8 for torsion-free marks and 5 for marked torsion. The uniform statement is still open: the bounded method has no bound on the determinant.
- 2026-12-03. Squares, the triangles (2,3,5) and (2,5,3): the structural negative result refereed by a different model family, no clear defect (`reviews/squares-profile-curves/REVIEW-PART3.md`). Over `Q`, `Q(i)` and `Q(√2)` every simple factor of the Jacobian of a root component (genus 853) has dimension at least 25, so no curve of genus 1 to 24 receives a map defined over one of those fields; the quotient `U` attains 25 and its Jacobian is simple. Dead end for quotient methods over these fields; nothing is said over the algebraic closure, about ranks or rational points of `U`, or about excluding either triangle.
- 2026-12-03. Squares: independent audit of the obstruction page (`reviews/squares-obstruction/REVIEW.md`, 41 sentences against their sources). Verdict: an accurate status page, not yet a precise obstruction: the residual lists are bounded (norm 74, norm 500) and at finite precision, the tail is uncontrolled (there is no cap on the relation norm), and the failure of a mechanism is a theorem only for local tests on specified profiles, for classical fibrations and étale covers of the division covers, and for bounded-genus automorphism quotients of the `(0,q,1)` curves. What would make it one: a cap on the relation norm, or one explicit infinite family with a proof per mechanism (candidate: the two-support profiles with a rational square boundary). Eleven corrections sent to the author.
- 2026-12-03. Squares, depth, part 3 (`squares/depth/PART3.md`), refereed by a different model family (`reviews/squares-depth/REVIEW-PART3.md`). Holds: the three side divisibilities and the condition on the primes of the central root for (2,3,5) and (2,5,3); all 14,560 full-support residual words pass the leading-order size model at the proposed profile (exact arithmetic); neither triangle is excluded; Proposition 1.4 of part 2 (the counter-family and its odd multiples are not board pairs). Does NOT hold as written: the report's conclusion that the depth route is exhausted (removed by the referee); three local deductions refuted by exact local boards (the cubic valuation at 5 for (2,5,3), the support inference at 7 for (2,3,5), the distance to a torsion abscissa at a good prime dividing the signed sum); the claim that the three row contents determine the four phase masses; the plane curve is a value curve whose rational points include non-boards, and its identification as the largest factor is computed on 16 words only. So this is not a dead end for depth arguments: it is a finite test that excludes nothing on the listed words.
- 2026-12-03. Squares, Lean (standalone files): the theorem that no primitive board has both axial ranks at most two is kernel-checked from a canonical-height specification and one local statement, the subgroup property of the pole filtration; the two board-specific height estimates (`offDiagonal`, `lower`) are now theorems. Remaining: the pullback of the filtration from the Tau Ceti library, after the migration of the pin.
- 2026-12-03. Squares, the resultant-prime descent on the triangles (2,3,5) and (2,5,3) (`squares/sector23/PART5.md`), refereed with no significant issues (`reviews/squares-sector23/REVIEW-PART5.md`). What is proved: the covers of the proposed family are ramified (each of the nine candidate norms has a simple zero on the relation curve), and one strict smooth local point per triangle (at 122201, resp. 339841) lies on none of them; so coverage of the rational boards by this family is unproved and cannot be shown place by place. Not proved: that a rational board escapes the covers; nothing about other descents. The chord condition holds on every board and restricts nothing.
- Dead end (2026-12-03, `squares/fibrations/GAUSSIAN.md`, unrefereed): the descent through the Gaussian factors of the centre does not give a finite set of twists: the root content of a line can involve arbitrarily large primes. By-product for (2,3,5) and (2,5,3): `gcd(m² − D², m² − S²) = 1` at every height; the pulled-back profile curves have genus 1705. Both triangles remain open after five different mechanisms (two descents, depth, quotients, fibrations).
- Dead end (2026-12-03, `squares/profiles/PART7.md`, unrefereed): the one-step descent that excluded (1,0,7) does not extend: on the 29 remaining two-support profiles only the five endpoint middle columns have small factors, and their ten forced twists (genus 3 to 7) keep local points near the boundary and have rank bounds too large for Chabauty. No new exclusion.
- 2026-12-03. Squares, an infinite family of endpoint profiles excluded at every height, refereed by a different model family with no clear defect (`reviews/squares-profiles/REVIEW-PART4.md`, first pass): for every `k ≥ 1` and the coprime odd `a < b` with `a² + b² = 2·5^(2k)` (the pairs (1,7), (17,31), (73,161), (191,863), …), no axis has outer marks with a relation of magnitudes `(a,0,b)`. The proof extends the one for (1,0,7) by complex multiplication (the Weber value of the `1 ± 2i` torsion is `1 ± 2i`) and lands on the same rank-zero curve. Not covered: endpoint profiles with `5 ∤ c`, adjacent profiles.
- 2026-12-03. Cubes, rank two: two reviews by a different model family, no defect. (a) The exclusion over `Q_11` of the 66 frontier labels (`reviews/rank2-uniform/REVIEW-PART6.md`): all 342 residue footprints recomputed and excluded by independently coded tests; the extension "free through 8, marked torsion through 5" stays conditional on the unrefereed census and its inputs. (b) Programme B VIII (`reviews/programme-b/REVIEW-PART8.md`): the congruence modulo 9 for rectangle words on class 68 is correct, so the word 13:7 is excluded there; one gap: the reduction from ten ratios to eight needs `h ≥ 148` unless the earlier attack's constant 0.354 is used.
- 2026-12-03. Cubes: independent audit of the obstruction page (`reviews/programme-b/REVIEW-OBSTRUCTION.md`). Verdict: an accurate status page, not yet a precise obstruction. Its mechanism table analyses the 13:7 word, now excluded; the 10:1 model has not been run through it. Missing: a mechanism-by-mechanism account of one explicit family, the test at 3, other twists, mass spread over several pairs, the refined collision types, and a way to decide a single word threefold.
- 2026-12-03. Squares, the family (0,q,±1) at all primes refereed by a different model family, no clear defect (`reviews/squares-sector23/REVIEW-PART4.md`). Signed: the relation is excluded at every height for a set of odd `q` of density above 99.03%, and for every odd `q` from 3 to 3399 other than 5, 29, 169, 985 (each by an odd prime at most 487); `q = 3401` has strict local points at the real place, at 2 and at every odd prime up to 10^6; at a rational boundary point that is a limit of strict local points (every Pell index) no finite family of finite étale torsors unramified there and no Mordell–Weil sieve with finitely many primes excludes them. The referee adds, outside the claims: 3401 is not isolated: 6161 and 8399 show no obstruction at odd primes up to 200,000 either. So "only the Pell indices survive" must not be said.
- 2026-12-03. Squares, the family document asked for by the audit of the obstruction page (`squares/profiles/FAMILY.md`, unrefereed): the two-support profiles with a rational square boundary, as an explicit infinite family, with one statement per mechanism for the whole family (local solubility at every place with local ranks (2,3); finite local tests, finite unramified descents and finite sieves; first and second descent; heights and depths; genera and Chabauty; fibrations and covers), the excluded members, and the smallest open member of each shape. What a proof of the target would need there: a global condition uniform in the profile, or a cap on the relation norm.
- Dead end (2026-12-03, `squares/profile-curves/PART5.md`, unrefereed): ranks through modularity are not available for the Jacobians that block the Pell index 29 and the triangles: each is simple over `Q` with endomorphism algebra `Q` (no factor of `GL_2`-type, no complex multiplication; certificates from Frobenius fields and from a reduction with one node). The rank bound at 29 would have to come from descent over a field of degree 420.
- 2026-12-03. Cubes, rank two, the local cuts as theorems (`classical/rank2-uniform/PART7.md`, unrefereed). Two statements of opposite sign: (a) no fixed finite set of congruence tests at bounded precision excludes all rank-two labels (a construction by the Chinese remainder theorem gives labels of arbitrarily large determinant whose packet traces vanish to any prescribed precision at any prescribed finite set of primes, on fully finite flex footprints); (b) for each fixed free label there is no formal branch at such a centre, so the disk is excluded at all but finitely many inert primes, with a depth bound at the others. So a proof of the uniform theorem by local means would have to use label-dependent precision or exact coefficient comparisons, and the other footprints are not covered.
- 2026-12-03. Squares: the family document and the page re-audited by a different model family (`reviews/squares-obstruction/REVIEW-FAMILY.md`, `REVIEW-2.md`; a reading audit with hand re-derivations, no computation). Every statement called a theorem for the whole square-boundary family holds. Verdict on the page with the family document: a precise obstruction in a restricted sense: to local and finite-descent methods, on this explicit infinite family; not the obstruction for the sector (nothing about full-support relations, height arguments or either tail). The "square-boundary law" does not survive as a converse: `q = 3401, 6161, 8399` and six of the eight outside pairs survive without a square boundary. Global single-curve arguments are not obstructed; they are the open route.
- 2026-12-03. Cubes, Programme B IX (`barrier/programme-b/PART9.md`, unrefereed). Dead end for the test at 3: all eight class-68 words have exact 3-adic (and 2-adic) grids, so the place 3 excludes none. New: the zero-corner congruence is a local statement on every twist (`a ≡ b` modulo `2^(3e)` or `3^(3e−1)` under depth hypotheses on the complementary row); and, conditional on the bounded census, a first sector statement with no determinant hypothesis: marked rank two forces `h/μ ≥ 9` (torsion-free) or `≥ 6` (marked torsion). Programme B's refereed bounds are `h/μ < 97` in the sector `S ≤ T` and `ρ ≤ T`, and `h/μ < 2000` for `S ≤ T` alone, so the window from 9 to 97 (resp. 2000) is what a sector theorem has to close.
- 2026-12-03. Squares: the negative answer on ranks through modularity refereed, no significant issues (`reviews/squares-profile-curves/REVIEW-PART5.md`): the four Jacobians are simple over `Q` with endomorphism algebra `Q`, none of `GL_2`-type or CM type; nothing is claimed over larger fields.
- 2026-12-03. Squares: second, slower referee pass on four exclusions at every height (`reviews/squares-profiles-second/REVIEW.md`), no clear defect in any; every finite input recomputed (for the genus-five proof: point counts, the Selmer bound from the referee's own local points, class number one certified a second way through 3,422 prime ideals, the 3-adic logarithms by a third method). Signed: on no board is an outer mark of an axis ±5 times the central mark; nor ±7 times the other outer mark; nor ±q times the central mark for `q ≡ 3, 7, 9, 11, 17, 19, 21, 25 (mod 28)`; none of the 70 placed pairs with a recorded obstruction occurs. By-product: the dyadic step alone excludes (0,1,5) and (1,0,5), so no mark is ±5 times another mark of the same axis.
- 2026-12-03. Squares, centre bounds by squarefree step class refereed, no defect (`reviews/squares-classes/REVIEW-PART3.md`): one step has squarefree part at least 1254; if both are at most 20,000 the central root exceeds `10^30,038` (at most 5,000: `10^52,111`). The census of ranks through 20,000 re-certified with independent PARI routines (2-Selmer ranks on all 12,160 classes; the 33 rank-three classes; a sample of fifty rank-two classes); unconditional (no GRH or BSD), with two weak points named in the review (an unreplayed eclib run behind four rows; 1,413 rank-zero rows on PARI alone, affecting only counts).
- 2026-12-03. Squares, two-support profiles beyond the square boundary (`squares/sector23/PART6.md`, unrefereed): every endpoint profile with `(a² + b²)/2 = c²` and `5 ∣ c` excluded at every height (it contains the refereed family `c = 5^k` and every third odd Pell exponent for `(1,0,q)`); two of the eight outside pairs excluded 7-adically. The law for `(0,q,1)` at every place is open: the non-Pell indices 3401, 6161, 8399 have no known obstruction.
- 2026-12-03. Squares: the infinite endpoint family passed the second, slower referee pass with no clear defect (`reviews/squares-profiles-second/REVIEW-FAMILY.md`): for every `k ≥ 1` and the coprime odd `a < b` with `a² + b² = 2·5^(2k)`, on no board do the two outer marks of an axis satisfy `a·P = ±b·P′`; the cofactor at `π = 1 + 2i` recomputed for `k = 1, …, 4` (norm `2^(2c²−5)·5^(2k−1)`). The 18 mixed rows with `5 ∣ c` stay at one pass; the general statement for every `5 ∣ c` is a different, newer proof and is not covered by this pass.
- 2026-12-03. Cubes, rank two: the seventh report on the uniform model refereed, no clear defect (`reviews/rank2-uniform/REVIEW-PART7.md`). Theorems about all labels: no finite-precision congruence test covers all labels (the label grows with the precision; exact local solubility is not addressed); no non-boundary formal branch at a fully finite flex centre, for any label with nine distinct marks, tagged or not; such footprints are excluded at every inert prime `p > 64·H⁸` for labels of size at most `H`.
- 2026-12-03. Squares: both first full-support profiles, (2,3,5) and (2,5,3), are locally soluble at every place (`squares/profiles/PART8.md`, unrefereed): Weil threshold 2,950,013 from the genus-853 components, all 213,455 primes below it and six exceptional primes certified. So no local test excludes them; with the refereed structure of their Jacobians (no factor of dimension below 25 over `Q`, `Q(i)`, `Q(√2)`; no route to ranks through modularity) only a global argument on those curves can decide them.
- 2026-12-03. Cubes, the attempt at a theorem for a sector (`classical/rank2-uniform/PART8.md`, `classical/coupled-packets/PART8.md`, `barrier/programme-b/PART10.md`; all unrefereed): the label boxes are 11 on `S, ρ ≤ T` and 32 on `S ≤ T` at marked rank two; small-centre footprints are excluded uniformly at large inert primes; the cyclic centres of the box 11 are classified (1,242 factors) and several classes excluded by exact comparisons. Not closed: 57 heterogeneous factors, finite-order exceptions, all-origin disks with a non-rational tangent, good-reduction footprints outside the small subgroups. Direct enumeration of a sector's labels is infeasible at the present scale (about 4.2·10^10 tuples before any test). The sector theorem is open.
- 2026-12-03. Squares, depth, part 4 refereed (`reviews/squares-depth/REVIEW-PART4.md`): signed: for every admissible full-support word one candidate point satisfies the whole leading-order size model, linear and lattice (this covers all 14,560 residual words), so the size mechanism of parts 1 to 3 excludes no full-support word: a theorem about the relaxed model, not about boards. Degree and side divisibilities confirmed for the whole reduced value curve; the explicit height comparison holds under irreducibility over `Q`. Small text points left for the author (a table row, one sentence on triadic digits) are listed in the review.
- 2026-12-03. Cubes: two reviews by a different model family, no mathematical defect (`reviews/coupled-packets/REVIEW-PART7.md`, `reviews/programme-b/REVIEW-PART9.md`). The label predicates hold at every determinant; no formal branch at a fully finite flex centre for labels with no three equal marks (the same theorem and proof as in the uniform-model report; exceptions at inert primes lie below `64·H⁸`); the alternating family is excluded over `Q_5` whenever 5 is prescribed (open otherwise). Programme B IX: the eight words are locally soluble at 2 and 3 (three certificates rebuilt independently); the congruence uniform in the twist is correct; signed, conditionally on the unrefereed census: marked rank two forces `h/μ ≥ 9` for torsion-free marks and `≥ 6` in every case. The page is judged a precise obstruction in a restricted sense, embedded in a status page.
- 2026-12-03. Squares, three reviews of the fibrations line by a different model family (`reviews/squares-fibrations/REVIEW-FULL-SUPPORT.md`, `REVIEW-UNTRIED.md`, `REVIEW-GAUSSIAN.md`): no significant issue in the mathematics. Refereed: the geometry of full-support relation curves (one README sentence narrowed); primitive diagonals and the Gaussian linkage on a board with a deficient axis (the parametrisation is classical, the primitivity is new to the referee's knowledge); the edge factorisation with exact contents; `gcd(m² − D², m² − S²) = 1` on the two triangles (brute force to 200,000 consistent; crossing primes are 1 mod 24); the Gaussian profile curves have genus 1705. Two paragraphs of the Gaussian report lost their formula delimiters and need repair by the author on resumption.
- 2026-12-03. Squares, the endpoint theorem refereed, no significant issue (`reviews/squares-sector23/REVIEW-PART6.md`): every endpoint profile `(a,0,b)` with `(a² + b²)/2 = c²` and `5 ∣ c` is excluded at every height (the valuation identity at the order-five CM point re-derived, proved a second way and checked on 1,872 cases); for `(1,0,q)` this covers the Pell exponents divisible by three. The adjacent profiles `(0,319,289)` and `(0,449,359)` are excluded 7-adically. The indices 6161 and 8399 now have strict local witnesses at every odd prime through 200,000 by two implementations; they, 3401 and six further pairs stay open.
- 2026-12-03. Squares, the last three parts of the profile census refereed, no clear defect (`reviews/squares-profiles/REVIEW-PART5.md`, `REVIEW-PART6.md`, `REVIEW-PART7.md`). Part 5: for coprime odd `a < b` with `a² + b² = 2c²`, `c = 13^r·17^s·29^t` (`r ≥ 1`) or `c = 17^s` (`s ≥ 1`), no board carries `(a,0,b)` (elliptic Chabauty; the norm-13 rank is exactly 1 by the referee's own full 2-Selmer computation); first pass. Part 6: the census count 14,634 reproduced; of the four further removals at higher precision one reproduced, three rest on the author's computation alone. Part 7: the negative result stands.
- 2026-12-03. Lean: main migrated to Lean and Mathlib v4.36.0 with the Tau Ceti library after a full green build on a gate branch; 249 audited declarations; the bridge to Tau Ceti's canonical height on the congruent-number curves is in the library. What remains for the two headline theorems is in `docs/LEAN-STATE.md`.
- 2026-12-03. Cubes, the determinant sieve, parts 4 to 6 refereed (`reviews/coupled-packets/REVIEW-PART4.md`, `REVIEW-PART5.md`, `REVIEW-PART6.md`): correct. Safe: torsion-free marked rank two forces pair determinant at least 12 at word bound two and at least 7 with arbitrary words; no packet repeats a mark on twists with marked torsion; the flex descent and the other exact identities. Subject to census completeness (no independent enumeration of the large censuses that produced the 37, 10 and 56 late labels): free at least 9, marked torsion at least 6. Not independently enumerated: determinants 10 and 11 of part 4, the long-word search at 5 and 6. One latent code defect without effect on any count.
- 2026-12-03, evening. The attack is paused by the owner's decision. Where each line stopped and the first steps on resuming are in the README section "State at the pause"; each line's last report ends with its own such section.
- 2026-12-05. With the attack still paused, the rank theorem for magic squares of squares, the rank floor and the one-axis estimates were written up as a preprint, read twice by an AI referee of another model family, audited for citations, and posted as aiXiv:2612.02222 (`papers/marked-ranks/`, tag `ranks-preprint-aixiv-1`). The readings found three small slips in the text (Lemma 2.1, Lemma 8.3, the formal parametrisation in Section 3.1), none touching a theorem or a constant. The audit found that 1254 as the least positive squarefree class of rank three is already in the literature (Bremner, Silverman and Tzanakis, from the tables of Wada and Taira); what is claimed here is its application to the steps of a square. A note of the meta-review of the project was applied at the same time: the (2,2) theorem empties the classical range of the six-mark surface only for distinct step classes, and `squares/OBSTRUCTION.md` had stale labels for reports refereed on 3 December.
- Dead end (prior attack, recorded here): the Gram route alone gave no height cap at rank 2; what is
  missing is a certificate that a leading-order model on a 16-dimensional configuration space has no
  solution. Next attempt: an exact certificate, or additional inequalities (`classical/gram-cone/`).
