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
- Dead end (prior attack, recorded here): the Gram route alone gave no height cap at rank 2; what is
  missing is a certificate that a leading-order model on a 16-dimensional configuration space has no
  solution. Next attempt: an exact certificate, or additional inequalities (`classical/gram-cone/`).
