import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import EffectiveHeights.Packet

/-! Finite certificates for the corrected rank-one theorem, based on the same
owner's earlier attack on semi-magic squares of cubes. -/

namespace EffectiveHeights.RankOne

abbrev Word := ℤ × ℤ × ℤ

/-- Rational constants obtained by outward rounding of the Gram inequalities. -/
def upper : ℚ := 1897672 / 1000000
def lower : ℚ := 5009966 / 1000000
def heightFloor : ℚ := 37 / 500

def boundedCoefficients (a b c : ℤ) : Prop :=
  b * c - a ^ 2 ≤ 25 ∧ a * c - b ^ 2 ≤ 25 ∧ a * b - c ^ 2 ≤ 25 ∧
  -2 * b * c - a ^ 2 ≤ 67 ∧ -2 * a * c - b ^ 2 ≤ 67 ∧ -2 * a * b - c ^ 2 ≤ 67

instance (a b c : ℤ) : Decidable (boundedCoefficients a b c) := by
  unfold boundedCoefficients
  infer_instance

/-- Replacing the positive generator height by its floor gives integer bounds. -/
theorem integer_upper {u : ℤ} {g : ℝ} (hg : 37 / 500 ≤ g)
    (hu : (u : ℝ) * g ≤ 1897672 / 1000000) : u ≤ 25 := by
  by_contra! h
  have h26 : (26 : ℝ) ≤ (u : ℝ) := by exact_mod_cast (show 26 ≤ u by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr h26) (show 0 ≤ g by linarith)]

theorem integer_lower {u : ℤ} {g : ℝ} (hg : 37 / 500 ≤ g)
    (hu : (u : ℝ) * g ≤ 5009966 / 1000000) : u ≤ 67 := by
  by_contra! h
  have h68 : (68 : ℝ) ≤ (u : ℝ) := by exact_mod_cast (show 68 ≤ u by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr h68) (show 0 ≤ g by linarith)]

/-- The diagonal correction and the two-sided Gram bound for one cyclic ordering
give the integer bounds on the two coefficients for that ordering. -/
theorem gram_coefficients {a b c : ℤ} {g K X ξ : ℝ}
    (hg : 37 / 500 ≤ g) (hK : 0 ≤ K) (hξ : -521588 / 1000000 ≤ ξ)
    (diag : (a : ℝ) ^ 2 * g = K + X + ξ)
    (lo : -X - 4488378 / 1000000 ≤ 2 * (b : ℝ) * (c : ℝ) * g)
    (hi : 2 * (b : ℝ) * (c : ℝ) * g ≤ 2 * X + 2752168 / 1000000) :
    b * c - a ^ 2 ≤ 25 ∧ -2 * b * c - a ^ 2 ≤ 67 := by
  constructor
  · apply integer_upper hg
    push_cast
    linarith only [diag, hK, hξ, hi, show
      ((b : ℝ) * c - (a : ℝ) ^ 2) * g =
        (b : ℝ) * c * g - (a : ℝ) ^ 2 * g by ring]
  · apply integer_lower hg
    push_cast
    linarith only [diag, hK, hξ, lo, show
      (-2 * (b : ℝ) * c - (a : ℝ) ^ 2) * g =
        -2 * (b : ℝ) * c * g - (a : ℝ) ^ 2 * g by ring]

theorem positive_bounds {a b c : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hne : a ≠ c) (h : boundedCoefficients a b c) : a ≤ 25 ∧ c ≤ 26 := by
  have hc : 0 ≤ c := by omega
  have hd : 1 ≤ c - a := by omega
  have hle : a * (c - a) ≤ 25 := by
    nlinarith [h.1, mul_nonneg (sub_nonneg.mpr hab) hc]
  have ha25 : a ≤ 25 := by nlinarith [mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ c - a - 1 by omega)]
  refine ⟨ha25, ?_⟩
  by_contra! hc27
  nlinarith [mul_nonneg (show 0 ≤ a - 1 by omega) (show 0 ≤ 25 - a by omega),
    mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ c - 27 by omega)]

theorem mixed_bounds {a b s : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hs : 1 ≤ s)
    (h : boundedCoefficients a b (-s)) : a ≤ 9 ∧ b ≤ 74 ∧ s ≤ 34 := by
  have h1 : a ^ 2 ≤ b * a := by nlinarith [mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ a by omega)]
  have h2 : a ^ 2 - s ^ 2 ≤ 25 := by nlinarith [h.2.2.1]
  have h3 : 2 * a * s ≤ a ^ 2 + 67 := by
    nlinarith [h.2.2.2.1, mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ s by omega)]
  have ha9 : a ≤ 9 := by
    by_contra! ha10
    have hsa : s ≤ a - 2 := by
      by_contra! hh
      nlinarith [mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ s - (a - 1) by omega),
        mul_nonneg (show 0 ≤ a - 10 by omega) (show 0 ≤ a + 8 by omega)]
    nlinarith [mul_nonneg (show 0 ≤ a - 2 - s by omega) (show 0 ≤ a - 2 + s by omega)]
  have ha2 : a ^ 2 ≤ 81 := by
    nlinarith [mul_nonneg (show 0 ≤ 9 - a by omega) (show 0 ≤ 9 + a by omega)]
  have hb74 : b ≤ 74 := by
    nlinarith [h.2.2.2.1, mul_nonneg (show 0 ≤ b by omega) (show 0 ≤ s - 1 by omega)]
  refine ⟨ha9, hb74, ?_⟩
  by_contra! hs35
  nlinarith [mul_nonneg (show 0 ≤ a - 1 by omega) (show 0 ≤ 9 - a by omega),
    mul_nonneg (show 0 ≤ a by omega) (show 0 ≤ s - 35 by omega)]

def ints (start : ℤ) (len : ℕ) : List ℤ := (List.range len).map (fun (n : ℕ) => start + (n : ℤ))

theorem mem_ints_iff {a start : ℤ} {len : ℕ} :
    a ∈ ints start len ↔ start ≤ a ∧ a < start + (len : ℤ) := by
  simp only [ints, List.mem_map]
  constructor
  · rintro ⟨n, hn, rfl⟩
    have hnlt := List.mem_range.mp hn
    omega
  · intro ⟨hstart, hend⟩
    exact ⟨(a-start).toNat, List.mem_range.mpr (by omega), by omega⟩

def row (a : ℤ) : List Word :=
  let positive := (ints 1 26).flatMap fun b =>
    (ints 1 26).filterMap fun c =>
      if a ≤ b ∧ b ≤ c ∧ a ≠ c ∧ boundedCoefficients a b c then some (a,b,c) else none
  let mixed := if a ≤ 9 then (ints 1 74).flatMap fun b =>
    (ints (-34) 34).filterMap fun c =>
      if a ≤ b ∧ boundedCoefficients a b c then some (a,b,c) else none
    else []
  positive ++ mixed

def wordTable : List Word := (ints 1 25).flatMap row

theorem positive_mem_wordTable {a b c : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (hne : a ≠ c) (h : boundedCoefficients a b c) : (a,b,c) ∈ wordTable := by
  have ⟨ha25, hc26⟩ := positive_bounds ha hab hbc hne h
  apply List.mem_flatMap.mpr
  use a, mem_ints_iff.mpr ⟨ha, by omega⟩
  apply List.mem_append_left
  apply List.mem_flatMap.mpr
  use b, mem_ints_iff.mpr ⟨by omega, by omega⟩
  apply List.mem_filterMap.mpr
  use c, mem_ints_iff.mpr ⟨by omega, by omega⟩
  simp [hab, hbc, hne, h]

theorem mixed_mem_wordTable {a b c : ℤ} (ha : 1 ≤ a) (hab : a ≤ b) (hc : c < 0)
    (h : boundedCoefficients a b c) : (a,b,c) ∈ wordTable := by
  have ⟨ha9, hb74, hc34⟩ := mixed_bounds ha hab (s := -c) (by omega) (by simpa using h)
  apply List.mem_flatMap.mpr
  use a, mem_ints_iff.mpr ⟨ha, by omega⟩
  unfold row
  rw [if_pos ha9]
  apply List.mem_append_right
  apply List.mem_flatMap.mpr
  use b, mem_ints_iff.mpr ⟨by omega, by omega⟩
  apply List.mem_filterMap.mpr
  use c, mem_ints_iff.mpr ⟨by omega, by omega⟩
  simp [hab, h]

def wordIndex (w : Word) : ℕ := max w.1.natAbs (max w.2.1.natAbs w.2.2.natAbs)

def distinctIndices (w : Word) : Bool :=
  w.1.natAbs != w.2.1.natAbs && w.1.natAbs != w.2.2.natAbs && w.2.1.natAbs != w.2.2.natAbs

/-- The order-three translation acts by this fractional linear map on the
normalized ordinate. This lemma is the trace computation for its three-cycle. -/
theorem orderThreeOrbit {F : Type*} [Field F] (y : F)
    (hp : y + 1 ≠ 0) (hm : y - 1 ≠ 0) :
    let y₁ := (y-3)/(y+1)
    let y₂ := (-y-3)/(y-1)
    y*y₁ + y*y₂ + y₁*y₂ = -9 := by
  dsimp
  field_simp
  ring

theorem shiftedOrbit_not_packet (y : ℚ) (hp : y + 1 ≠ 0) (hm : y - 1 ≠ 0) :
    let y₁ := (y-3)/(y+1)
    let y₂ := (-y-3)/(y-1)
    y*y₁ + y*y₂ + y₁*y₂ ≠ -1 := by
  simp [orderThreeOrbit y hp hm]

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

open Lean Elab Term in
/-- Read a generated Lean literal during elaboration. The literal is later
compared with the independent search by the kernel. -/
elab "load_data% " file:str : term <= expected => do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / file.getString)
  let term ← ofExcept (Parser.runParserCategory (← getEnv) `term contents)
  elabTerm term expected

private def wordRows : List (List Word) := load_data% "words.data"

def certifiedRow (n : ℕ) : List Word := wordRows[n]?.getD []

def certifiedWords : List Word := (List.range 25).flatMap certifiedRow

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem row_certificate (i : Fin 25) : row ((i.val : ℤ) + 1) = certifiedRow i := by
  fin_cases i <;> decide +kernel

theorem wordTable_eq_certifiedWords : wordTable = certifiedWords := by
  unfold wordTable ints certifiedWords
  rw [List.flatMap_map]
  apply List.flatMap_congr
  intro n hn
  have hn' := List.mem_range.mp hn
  simpa [add_comm] using row_certificate ⟨n, hn'⟩

set_option maxRecDepth 8192 in
theorem word_certificate_size : certifiedWords.length = 457 := by decide +kernel

set_option maxRecDepth 8192 in
theorem word_certificate_stats :
    (certifiedWords.filter distinctIndices).length = 184 ∧
    (certifiedWords.filter (fun w => !distinctIndices w)).length = 273 ∧
    (certifiedWords.filter (fun w => wordIndex w ≤ 6)).length = 164 ∧
    (certifiedWords.filter (fun w => wordIndex w ≥ 7)).length = 293 ∧
    certifiedWords.all (fun w => wordIndex w ≤ 34) = true ∧
    (certifiedWords.filter distinctIndices).all (fun w => wordIndex w ≤ 17) = true := by
  decide +kernel

#print axioms gram_coefficients
#print axioms positive_mem_wordTable
#print axioms mixed_mem_wordTable
#print axioms row_certificate
#print axioms wordTable_eq_certifiedWords
#print axioms word_certificate_stats
#print axioms orderThreeOrbit

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

def mordell (k : ℚ) : WeierstrassCurve.Affine ℚ := ⟨0, 0, 0, 0, k⟩

abbrev MordellPoint (k : ℚ) := (mordell k).Point

theorem mordell_delta (k : ℚ) : (mordell k).Δ = -432 * k ^ 2 := by
  unfold WeierstrassCurve.Δ WeierstrassCurve.b₂ WeierstrassCurve.b₄
    WeierstrassCurve.b₆ WeierstrassCurve.b₈ mordell
  ring

def affineMark (a b c : ℚ) (hk : 16 * packetDiscriminant a b c ≠ 0) :
    MordellPoint (16 * packetDiscriminant a b c) :=
  .some (markX b c) (markY a b c) <|
    ((mordell _).equation_iff_nonsingular_of_Δ_ne_zero (by
      rw [mordell_delta]
      exact mul_ne_zero (by norm_num) (pow_ne_zero _ hk))).mp <| by
        rw [WeierstrassCurve.Affine.equation_iff]
        simpa [mordell] using mark_on_curve a b c

theorem packetDiscriminant_rotate (a b c : ℚ) :
    packetDiscriminant b c a = packetDiscriminant a b c := by
  unfold packetDiscriminant
  ring

structure Line where
  a : ℤ
  b : ℤ
  c : ℤ
  nonzero : a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0
  scalene : a ≠ b ∧ a ≠ c ∧ b ≠ c
  primitive : ∀ t : ℤ, t ∣ a → t ∣ b → t ∣ c → t = 1 ∨ t = -1
  smooth : packetDiscriminant (a : ℚ) (b : ℚ) (c : ℚ) ≠ 0

def Line.k (L : Line) : ℚ := 16 * packetDiscriminant (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)

theorem Line.k_ne_zero (L : Line) : L.k ≠ 0 :=
  mul_ne_zero (by norm_num) L.smooth

def Line.coeff (L : Line) : Fin 3 → ℤ := ![L.a, L.b, L.c]

def Line.ordinate (L : Line) : Fin 3 → ℚ :=
  ![markY (L.a : ℚ) L.b L.c, markY (L.b : ℚ) L.c L.a, markY (L.c : ℚ) L.a L.b]

def Line.point (L : Line) : Fin 3 → MordellPoint L.k :=
  ![affineMark L.a L.b L.c L.k_ne_zero,
    by
      have h := packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)
      exact cast (congrArg (fun d => MordellPoint (16*d)) h)
        (affineMark L.b L.c L.a (by rw [h]; exact L.k_ne_zero)),
    by
      have h := (packetDiscriminant_rotate (L.b : ℚ) (L.c : ℚ) (L.a : ℚ)).trans
        (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ))
      exact cast (congrArg (fun d => MordellPoint (16*d)) h)
        (affineMark L.c L.a L.b (by rw [h]; exact L.k_ne_zero))]

theorem Line.ordinate_sum (L : Line) (i j k : Fin 3)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    L.ordinate j + L.ordinate k = -8 * (L.coeff i : ℚ) ^ 3 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp_all [Line.ordinate, Line.coeff, markY] <;> ring

def Exceptional (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (s : ℤ), (s = 1 ∨ s = -1) ∧
    L.coeff (π 0) = s ∧ L.coeff (π 1) = -2*s ∧ L.coeff (π 2) = -3*s

/-- Raw ordinates of the unique pure word, up to scale and permutation. -/
def ExceptionalOrdinates (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (s : ℚ),
    L.ordinate (π 0) = 144*s^3 ∧ L.ordinate (π 1) = 72*s^3 ∧
    L.ordinate (π 2) = -80*s^3

theorem exceptional_of_ordinates {L : Line} (hor : ExceptionalOrdinates L) :
    Exceptional L := by
  obtain ⟨π, s, h0, h1, h2⟩ := hor
  have E01 : π 0 ≠ π 1 := π.injective.ne (by decide)
  have E02 : π 0 ≠ π 2 := π.injective.ne (by decide)
  have E12 : π 1 ≠ π 2 := π.injective.ne (by decide)
  have hinj : Function.Injective (fun x : ℚ => x^3) :=
    (Odd.strictMono_pow (show Odd 3 by decide)).injective
  have ha : (L.coeff (π 0) : ℚ) = s := by
    apply hinj
    have hh := L.ordinate_sum (π 0) (π 1) (π 2) E01 E02 E12
    rw [h1,h2] at hh
    dsimp
    linarith
  have hb : (L.coeff (π 1) : ℚ) = -2*s := by
    apply hinj
    have hh := L.ordinate_sum (π 1) (π 0) (π 2) E01.symm E12 E02
    rw [h0,h2] at hh
    dsimp
    rw [mul_pow]
    norm_num
    linarith
  have hc : (L.coeff (π 2) : ℚ) = -3*s := by
    apply hinj
    have hh := L.ordinate_sum (π 2) (π 0) (π 1) E02.symm E12.symm E01
    rw [h0,h1] at hh
    dsimp
    rw [mul_pow]
    norm_num
    linarith
  let t := L.coeff (π 0)
  rw [← ha] at hb hc
  have hb' : L.coeff (π 1) = -2*t := by exact_mod_cast hb
  have hc' : L.coeff (π 2) = -3*t := by exact_mod_cast hc
  have hdvd' (j : Fin 3) : t ∣ L.coeff (π j) := by
    fin_cases j
    · exact dvd_refl t
    · change t ∣ L.coeff (π 1)
      rw [hb']
      exact dvd_mul_left _ _
    · change t ∣ L.coeff (π 2)
      rw [hc']
      exact dvd_mul_left _ _
  have hdvd (i : Fin 3) : t ∣ L.coeff i := by
    simpa only [π.apply_symm_apply] using hdvd' (π.symm i)
  exact ⟨π, t, L.primitive t (hdvd 0) (hdvd 1) (hdvd 2), rfl, hb', hc'⟩

def IsTorsion {k : ℚ} (P : MordellPoint k) : Prop :=
  ∃ n : ℕ, 0 < n ∧ n • P = 0

def Word.entry (w : Word) : Fin 3 → ℤ := ![w.1, w.2.1, w.2.2]

def Word.Normal (w : Word) : Prop :=
  1 ≤ w.1 ∧ w.1 ≤ w.2.1 ∧ (w.2.2 < 0 ∨ w.2.1 ≤ w.2.2)

/-- Integer multiples of one nontorsion rational point on the unscaled short
Mordell model. The same permutation orders the marks and their attached rational
torsion offsets. No ambient Mordell–Weil rank or primitivity of the generator is
required. Normalization only sorts the index word and allows a common change of
sign by changing the generator. -/
structure CyclicPresentation (L : Line) where
  order : Equiv.Perm (Fin 3)
  generator : MordellPoint L.k
  generator_nontorsion : ¬ IsTorsion generator
  word : Word
  normal : word.Normal
  offset : Fin 3 → MordellPoint L.k
  offset_torsion : ∀ i, IsTorsion (offset i)
  mark_eq : ∀ i, L.point (order i) = word.entry i • generator + offset i

/-- The height-theoretic inputs for an individual packet, with the half-abscissa
Néron–Tate convention. The rational Mordell floor is from Packet §3. The lower
diagonal correction and both bounds for twice the pairing are the outward
decimal endpoints of the Rank-one referee §1, combining the exact real-place
endpoints with the finite residual bounds in Gramproof referee §2 and
its Safe inequalities. The general nine-cell bounds are wider. -/
structure RankOneDeepInputs where
  height : (k : ℚ) → MordellPoint k → ℝ
  floor : ∀ (k : ℚ), k ≠ 0 → ∀ G : MordellPoint k,
    ¬ IsTorsion G → (37/500 : ℝ) ≤ height k G
  cyclicHeight : ∀ (k : ℚ) (G T : MordellPoint k) (a : ℤ), IsTorsion T →
    height k (a • G + T) = (a : ℝ)^2 * height k G
  cyclicPair : ∀ (k : ℚ) (G T U : MordellPoint k) (a b : ℤ),
    IsTorsion T → IsTorsion U →
    let P := a • G + T
    let Q := b • G + U
    height k (P + Q) - height k P - height k Q = 2*(a : ℝ)*b*height k G
  gram : ∀ (L : Line) (i j k : Fin 3), i ≠ j → i ≠ k → j ≠ k →
    let Q := L.point j
    let R := L.point k
    ∃ K X Xω ξ : ℝ, 0 ≤ K ∧ 0 ≤ Xω ∧ Xω ≤ X ∧
      (-521588/1000000 : ℝ) ≤ ξ ∧ ξ ≤ 366205/1000000 ∧
      height L.k (L.point i) = K + X + ξ ∧
      -4488378/1000000 ≤
        height L.k (Q+R) - height L.k Q - height L.k R - (2*X - 3*Xω) ∧
      height L.k (Q+R) - height L.k Q - height L.k R - (2*X - 3*Xω) ≤ 2752168/1000000

theorem presentation_coefficients (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    P.word.entry j * P.word.entry k - P.word.entry i ^ 2 ≤ 25 ∧
    -2 * P.word.entry j * P.word.entry k - P.word.entry i ^ 2 ≤ 67 := by
  have hg := deep.floor L.k L.k_ne_zero P.generator P.generator_nontorsion
  obtain ⟨K,X,Xω,ξ,hK,hω,hωX,hξ,_,hdiag,hlo,hhi⟩ :=
    deep.gram L (P.order i) (P.order j) (P.order k)
    (P.order.injective.ne hij) (P.order.injective.ne hik) (P.order.injective.ne hjk)
  rw [P.mark_eq i, deep.cyclicHeight _ _ _ _ (P.offset_torsion i)] at hdiag
  simp only [P.mark_eq j, P.mark_eq k,
    deep.cyclicPair _ _ _ _ _ _ (P.offset_torsion j) (P.offset_torsion k)] at hlo hhi
  exact gram_coefficients hg hK hξ hdiag (by linarith [hlo,hωX]) (by linarith [hhi,hω])

theorem presentation_in_certificate (deep : RankOneDeepInputs) {L : Line}
    (P : CyclicPresentation L) :
    (P.word.1 = P.word.2.1 ∧ P.word.1 = P.word.2.2) ∨ P.word ∈ certifiedWords := by
  rcases hw : P.word with ⟨a,b,c⟩
  change (a = b ∧ a = c) ∨ (a,b,c) ∈ certifiedWords
  have p := presentation_coefficients deep P 0 1 2 (by decide) (by decide) (by decide)
  have q := presentation_coefficients deep P 1 0 2 (by decide) (by decide) (by decide)
  have r := presentation_coefficients deep P 2 0 1 (by decide) (by decide) (by decide)
  have h : boundedCoefficients a b c := by
    simp [hw, Word.entry] at p q r
    refine ⟨?_,?_,?_,?_,?_,?_⟩
    all_goals nlinarith only [p.1,q.1,r.1,p.2,q.2,r.2]
  have hn := P.normal
  rw [hw] at hn
  change 1 ≤ a ∧ a ≤ b ∧ (c < 0 ∨ b ≤ c) at hn
  obtain ⟨ha,hab,hc|hbc⟩ := hn
  · right
    rw [← wordTable_eq_certifiedWords]
    exact mixed_mem_wordTable ha hab hc h
  · by_cases he : a = c
    · left
      exact ⟨by omega, he⟩
    · right
      rw [← wordTable_eq_certifiedWords]
      exact positive_mem_wordTable ha hab hbc he h

theorem Line.ordered_packet_relation (L : Line) (i j k : Fin 3)
    (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    L.ordinate i * L.ordinate j + L.ordinate i * L.ordinate k +
      L.ordinate j * L.ordinate k = -L.k := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp_all [Line.ordinate, Line.k, markY, packetDiscriminant] <;> ring

/-- The order-three torsion orbit, after normalizing ordinates by a square root of k. -/
def ThreeOrbitOrdinates (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (m y : ℚ),
    m^2 = L.k ∧ y+1 ≠ 0 ∧ y-1 ≠ 0 ∧
    L.ordinate (π 0) = m*y ∧
    L.ordinate (π 1) = m*((y-3)/(y+1)) ∧ L.ordinate (π 2) = m*((-y-3)/(y-1))

theorem no_threeOrbit {L : Line} (h : ThreeOrbitOrdinates L) : False := by
  obtain ⟨π,m,y,hk,hp,hm,hy,hy1,hy2⟩ := h
  have E01 : π 0 ≠ π 1 := π.injective.ne (by decide)
  have E02 : π 0 ≠ π 2 := π.injective.ne (by decide)
  have E12 : π 1 ≠ π 2 := π.injective.ne (by decide)
  have hr := L.ordered_packet_relation (π 0) (π 1) (π 2) E01 E02 E12
  rw [hy,hy1,hy2] at hr
  have hh : -9 * L.k = -L.k := calc
    -9 * L.k = m^2 * (y*((y-3)/(y+1)) + y*((-y-3)/(y-1)) +
        ((y-3)/(y+1))*((-y-3)/(y-1))) := by
      have hm' := orderThreeOrbit y hp hm
      dsimp at hm'
      rw [hm', hk]
      ring
    _ = -L.k := by
      rw [← hr]
      ring
  exact L.k_ne_zero (by linarith)

def shortPoint (k : ℚ) (hk : k ≠ 0) (x y : ℚ) (h : y^2 = x^3+k) :
    MordellPoint k :=
  .some x y <| ((mordell k).equation_iff_nonsingular_of_Δ_ne_zero (by
      rw [mordell_delta]
      exact mul_ne_zero (by norm_num) (pow_ne_zero _ hk))).mp <| by
    rw [WeierstrassCurve.Affine.equation_iff]
    simpa [mordell] using h

def pointOrdinate {k : ℚ} : MordellPoint k → Option ℚ
  | .zero => none
  | .some _ y _ => some y

theorem pointOrdinate_cast {k k' : ℚ} (h : k = k') (P : MordellPoint k) :
    pointOrdinate (cast (congrArg MordellPoint h) P) = pointOrdinate P := by
  subst k'
  rfl

private theorem pointOrdinate_castScale {d d' : ℚ} (h : d = d') (P : MordellPoint (16*d)) :
    pointOrdinate (cast (congrArg (fun e => MordellPoint (16*e)) h) P) = pointOrdinate P := by
  subst d'
  rfl

theorem Line.pointOrdinate (L : Line) (i : Fin 3) :
    RankOne.pointOrdinate (L.point i) = some (L.ordinate i) := by
  fin_cases i
  · rfl
  · simp [Line.point, Line.ordinate]
    exact pointOrdinate_castScale
      (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)) _
  · simp [Line.point, Line.ordinate]
    exact pointOrdinate_castScale
      ((packetDiscriminant_rotate (L.b : ℚ) (L.c : ℚ) (L.a : ℚ)).trans
        (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ))) _

/-- The ordinate of the secant sum with (0,m), expressed without a division
by the scaled x-coordinate. The opposite flex is obtained by changing m's sign. -/
theorem flex_secant_ordinate {x y m : ℚ} (hx : x ≠ 0) (hp : y+m ≠ 0)
    (h : x^3 = (y-m)*(y+m)) :
    let slope := (y-m)/x
    slope*(x-(slope^2-x))-y = m*(y-3*m)/(y+m) := by
  dsimp
  have hm : y-m ≠ 0 := by
    intro he
    rw [he, zero_mul] at h
    exact pow_ne_zero _ hx h
  calc
    ((y-m)/x)*(x-(((y-m)/x)^2-x))-y = y-2*m-(y-m)^3/x^3 := by
      field_simp
      ring
    _ = y-2*m-(y-m)^2/(y+m) := by rw [h]; field_simp
    _ = m*(y-3*m)/(y+m) := by field_simp; ring

/-- At an affine non-flex input, Mathlib addition gives the secant formula
used in the orbit exclusion. -/
theorem pointOrdinate_add_flex {k x y m : ℚ} (hk : k ≠ 0) (hm : m^2 = k)
    (hx : x ≠ 0) (h : y^2 = x^3+k) :
    pointOrdinate (shortPoint k hk x y h + shortPoint k hk 0 m (by simpa using hm)) =
      some (m*(y-3*m)/(y+m)) := by
  have hc : x^3 = (y-m)*(y+m) := by nlinarith only [h,hm]
  have hp : y+m ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at hc
    exact pow_ne_zero _ hx hc
  unfold shortPoint
  rw [WeierstrassCurve.Affine.Point.add_of_X_ne hx]
  simp only [pointOrdinate, WeierstrassCurve.Affine.addY, WeierstrassCurve.Affine.negAddY,
    WeierstrassCurve.Affine.negY, WeierstrassCurve.Affine.addX, WeierstrassCurve.Affine.slope,
    if_neg hx, mordell, mul_zero, zero_mul, add_zero, sub_zero, Option.some.injEq]
  convert flex_secant_ordinate hx hp hc using 1; ring

/-- The arithmetic equal-word condition after a torsion-family identification:
the three permuted marks are P, P+(0,m), and P+(0,-m) on the same short model. -/
def EqualFlexOrbit (L : Line) : Prop :=
  ∃ (π : Equiv.Perm (Fin 3)) (x y m : ℚ) (_ : x ≠ 0)
    (hm : m^2 = L.k) (h : y^2 = x^3+L.k),
      L.point (π 0) = shortPoint L.k L.k_ne_zero x y h ∧
      L.point (π 1) = shortPoint L.k L.k_ne_zero x y h +
        shortPoint L.k L.k_ne_zero 0 m (by simpa using hm) ∧
      L.point (π 2) = shortPoint L.k L.k_ne_zero x y h +
        shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])

theorem equalFlexOrbit_ordinates {L : Line} (h : EqualFlexOrbit L) :
    ThreeOrbitOrdinates L := by
  obtain ⟨π,x,y,m,hx,hm,hy,h0,h1,h2⟩ := h
  have hm0 : m ≠ 0 := fun hz => L.k_ne_zero (by simpa [hz] using hm.symm)
  have hc : x^3 = (y-m)*(y+m) := by nlinarith only [hy,hm]
  have hminus : y-m ≠ 0 := by
    intro hz
    rw [hz,zero_mul] at hc
    exact pow_ne_zero _ hx hc
  have hplus : y+m ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at hc
    exact pow_ne_zero _ hx hc
  have hmneg : (-m)^2 = L.k := by rw [neg_sq, hm]
  have hy1 := pointOrdinate_add_flex L.k_ne_zero hm hx hy
  have hy2 := pointOrdinate_add_flex L.k_ne_zero hmneg hx hy
  have hy0' := congrArg RankOne.pointOrdinate h0
  have hy1' := congrArg RankOne.pointOrdinate h1
  have hy2' := congrArg RankOne.pointOrdinate h2
  rw [L.pointOrdinate] at hy0'
  rw [L.pointOrdinate,hy1] at hy1'
  rw [L.pointOrdinate,hy2] at hy2'
  refine ⟨π,m,y/m,hm,?_,?_,?_,?_,?_⟩
  · intro hn
    field_simp at hn
    exact hplus (by linarith)
  · intro hn
    field_simp at hn
    exact hminus (by linarith)
  · have hh : L.ordinate (π 0) = y := Option.some.inj hy0'
    rw [hh]
    field_simp
  · rw [Option.some.inj hy1']
    apply Eq.symm
    rw [show (y/m+1) = (y+m)/m by field_simp]
    field_simp
  · rw [Option.some.inj hy2']
    rw [show y + -m = y-m by ring, show (y/m-1) = (y-m)/m by field_simp]
    rw [show -(y/m)-3 = (-y-3*m)/m by field_simp]
    field_simp [hm0,hminus]
    ring

theorem no_equalFlexOrbit {L : Line} (h : EqualFlexOrbit L) : False :=
  no_threeOrbit (equalFlexOrbit_ordinates h)

theorem Line.point_injective (L : Line) : Function.Injective L.point := by
  intro i j h
  by_contra hij
  obtain ⟨k, hik, hjk⟩ : ∃ k : Fin 3, i ≠ k ∧ j ≠ k := by
    fin_cases i <;> fin_cases j <;> first | contradiction | decide
  have ho : L.ordinate i = L.ordinate j := by
    simpa only [L.pointOrdinate, Option.some.injEq] using congrArg RankOne.pointOrdinate h
  have hci : (L.coeff i : ℚ)^3 = (L.coeff j : ℚ)^3 := by
    linarith only [L.ordinate_sum i j k hij hik hjk,
      L.ordinate_sum j i k (fun e => hij e.symm) hjk hik, ho]
  have hc : L.coeff i = L.coeff j := by
    exact_mod_cast (Odd.strictMono_pow (show Odd 3 by decide)).injective hci
  have hs := L.scalene
  fin_cases i <;> fin_cases j <;> simp_all [Line.coeff, ne_comm]

theorem CyclicPresentation.equalOffsets_injective {L : Line} (P : CyclicPresentation L)
    (hab : P.word.1 = P.word.2.1) (hac : P.word.1 = P.word.2.2) :
    Function.Injective P.offset := by
  have hword (i : Fin 3) : P.word.entry i = P.word.1 := by
    fin_cases i <;> simp [Word.entry, ← hab, ← hac]
  intro i j h
  apply P.order.injective
  apply L.point_injective
  rw [P.mark_eq i, P.mark_eq j, hword i, hword j, h]

theorem CyclicPresentation.no_equal_two_offsets {L : Line} (P : CyclicPresentation L)
    (hab : P.word.1 = P.word.2.1) (hac : P.word.1 = P.word.2.2)
    (T : MordellPoint L.k) (hT : ∀ i, P.offset i = 0 ∨ P.offset i = T) : False := by
  have H := P.equalOffsets_injective hab hac
  rcases hT 0 with h0 | h0 <;> rcases hT 1 with h1 | h1 <;> rcases hT 2 with h2 | h2
  all_goals
    first
    | exact (by decide : (0 : Fin 3) ≠ 1) (H (h0.trans h1.symm))
    | exact (by decide : (0 : Fin 3) ≠ 2) (H (h0.trans h2.symm))
    | exact (by decide : (1 : Fin 3) ≠ 2) (H (h1.trans h2.symm))

private theorem affineMark_cast {a b c d : ℚ} (h : packetDiscriminant a b c = d)
    (hd : 16*d ≠ 0) :
    cast (congrArg (fun e => MordellPoint (16*e)) h)
      (affineMark a b c (by rwa [h])) =
        shortPoint (16*d) hd (markX b c) (markY a b c) (by
          rw [← h]
          exact mark_on_curve a b c) := by
  subst d
  rfl

theorem Line.point_affine (L : Line) (i : Fin 3) :
    ∃ (x y : ℚ), x ≠ 0 ∧ ∃ h : y^2 = x^3+L.k,
      L.point i = shortPoint L.k L.k_ne_zero x y h := by
  have ha : (L.a : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.1
  have hb : (L.b : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.2.1
  have hc : (L.c : ℚ) ≠ 0 := by exact_mod_cast L.nonzero.2.2
  have nonzero (b c : ℚ) (hb : b ≠ 0) (hc : c ≠ 0) : markX b c ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) hb) hc
  fin_cases i
  · exact ⟨_, _, nonzero _ _ hb hc, mark_on_curve _ _ _, rfl⟩
  · have h := packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ)
    exact ⟨_, _, nonzero _ _ hc ha, by rw [Line.k, ← h]; exact mark_on_curve _ _ _,
      affineMark_cast h L.k_ne_zero⟩
  · have h := (packetDiscriminant_rotate (L.b : ℚ) (L.c : ℚ) (L.a : ℚ)).trans
      (packetDiscriminant_rotate (L.a : ℚ) (L.b : ℚ) (L.c : ℚ))
    exact ⟨_, _, nonzero _ _ ha hb, by rw [Line.k, ← h]; exact mark_on_curve _ _ _,
      affineMark_cast h L.k_ne_zero⟩

theorem CyclicPresentation.equalFlexOrbit_of_offsets {L : Line} (P : CyclicPresentation L)
    (hab : P.word.1 = P.word.2.1) (hac : P.word.1 = P.word.2.2)
    (m : ℚ) (hm : m^2 = L.k)
    (hT : ∀ i, P.offset i = 0 ∨
      P.offset i = shortPoint L.k L.k_ne_zero 0 m (by simpa using hm) ∨
      P.offset i = shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])) :
    EqualFlexOrbit L := by
  let T : Fin 3 → MordellPoint L.k :=
    ![0, shortPoint L.k L.k_ne_zero 0 m (by simpa using hm),
      shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm])]
  have h (i : Fin 3) : ∃ j, P.offset i = T j := by
    rcases hT i with h0 | h1 | h2
    · exact ⟨0,h0⟩
    · exact ⟨1,h1⟩
    · exact ⟨2,h2⟩
  choose f hf using h
  have hf_injective : Function.Injective f := by
    intro i j e
    apply P.equalOffsets_injective hab hac
    rw [hf i,hf j,e]
  let π := (Equiv.ofBijective f hf_injective.bijective_of_finite).symm
  have hmark (i : Fin 3) :
      L.point (P.order (π i)) = P.word.1 • P.generator + T i := by
    have hword (j : Fin 3) : P.word.entry j = P.word.1 := by
      fin_cases j <;> simp [Word.entry, ← hab, ← hac]
    rw [P.mark_eq, hword, hf]
    change P.word.1 • P.generator + T (π.symm (π i)) = _
    rw [Equiv.symm_apply_apply]
  obtain ⟨x,y,hx,he,hp⟩ := L.point_affine (P.order (π 0))
  have hbase : P.word.1 • P.generator = shortPoint L.k L.k_ne_zero x y he := by
    simpa [T] using (hmark 0).symm.trans hp
  refine ⟨π.trans P.order,x,y,m,hx,hm,he,hp,?_,?_⟩
  · change L.point (P.order (π 1)) = shortPoint L.k L.k_ne_zero x y he + T 1
    rw [hmark, hbase]
  · change L.point (P.order (π 2)) = shortPoint L.k L.k_ne_zero x y he + T 2
    rw [hmark, hbase]

#print axioms pointOrdinate_add_flex
#print axioms no_equalFlexOrbit
#print axioms CyclicPresentation.no_equal_two_offsets
#print axioms CyclicPresentation.equalFlexOrbit_of_offsets


/-- Elementary arithmetic and finite obligations still unproved for rational
packets. See PROOF.md for their sources and the kernel-checked substeps. -/
structure RankOneElementaryUnproved where
  unprovedMordellTorsionFamily : ∀ (L : Line) (P : CyclicPresentation L),
    (∃ T : MordellPoint L.k, ∀ i, P.offset i = 0 ∨ P.offset i = T) ∨
    (∃ (m : ℚ) (hm : m^2 = L.k), ∀ i, P.offset i = 0 ∨
      P.offset i = shortPoint L.k L.k_ne_zero 0 m (by simpa using hm) ∨
      P.offset i = shortPoint L.k L.k_ne_zero 0 (-m) (by nlinarith only [hm]))
  unprovedPureWords : ∀ (L : Line) (P : CyclicPresentation L), P.word ∈ certifiedWords →
    (∀ i, P.offset i = 0) → ExceptionalOrdinates L
  unprovedSmallShifted : ∀ (L : Line) (P : CyclicPresentation L), P.word ∈ certifiedWords →
    wordIndex P.word ≤ 6 → (∃ i, P.offset i ≠ 0) → False
  unprovedLargeShifted : ∀ (L : Line) (P : CyclicPresentation L), P.word ∈ certifiedWords →
    7 ≤ wordIndex P.word → (∃ i, P.offset i ≠ 0) → False

/-- The arithmetic classification with the named height and elimination inputs. -/
theorem rankOne_scalene (deep : RankOneDeepInputs) (elimination : RankOneElementaryUnproved)
    (L : Line) (P : CyclicPresentation L) : Exceptional L := by
  rcases presentation_in_certificate deep P with ⟨hab,hac⟩ | hw
  · rcases elimination.unprovedMordellTorsionFamily L P with ⟨T,hT⟩ | ⟨m,hm,hT⟩
    · exact (P.no_equal_two_offsets hab hac T hT).elim
    · exact (no_equalFlexOrbit (P.equalFlexOrbit_of_offsets hab hac m hm hT)).elim
  · by_cases ht : ∀ i, P.offset i = 0
    · exact exceptional_of_ordinates (elimination.unprovedPureWords L P hw ht)
    · have hshift : ∃ i, P.offset i ≠ 0 := not_forall.mp ht
      by_cases hi : wordIndex P.word ≤ 6
      · exact (elimination.unprovedSmallShifted L P hw hi hshift).elim
      · exact (elimination.unprovedLargeShifted L P hw (by omega) hshift).elim

#print axioms Line.ordinate_sum
#print axioms exceptional_of_ordinates
#print axioms presentation_in_certificate
#print axioms rankOne_scalene

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

private def swap01 : Equiv.Perm (Fin 3) := Equiv.swap 0 1
private def swap02 : Equiv.Perm (Fin 3) := Equiv.swap 0 2
private def swap12 : Equiv.Perm (Fin 3) := Equiv.swap 1 2

def Word.reorder (w : Word) (π : Equiv.Perm (Fin 3)) (e : ℤ) : Word :=
  (e*w.entry (π 0), e*w.entry (π 1), e*w.entry (π 2))

theorem reorder_entry (w : Word) (π : Equiv.Perm (Fin 3)) (e : ℤ) (i : Fin 3) :
    (w.reorder π e).entry i = e*w.entry (π i) := by
  fin_cases i <;> rfl

theorem normalize_indices (w : Word) (h : ∀ i, w.entry i ≠ 0) :
    ∃ (π : Equiv.Perm (Fin 3)) (e : ℤ), (e = 1 ∨ e = -1) ∧ (w.reorder π e).Normal := by
  rcases w with ⟨a,b,c⟩
  have ha := h 0
  have hb := h 1
  have hc := h 2
  change a ≠ 0 at ha
  change b ≠ 0 at hb
  change c ≠ 0 at hc
  have hcandidates :
      Word.Normal (a,b,c) ∨ Word.Normal (a,c,b) ∨ Word.Normal (b,a,c) ∨
      Word.Normal (b,c,a) ∨ Word.Normal (c,a,b) ∨ Word.Normal (c,b,a) ∨
      Word.Normal (-a,-b,-c) ∨ Word.Normal (-a,-c,-b) ∨ Word.Normal (-b,-a,-c) ∨
      Word.Normal (-b,-c,-a) ∨ Word.Normal (-c,-a,-b) ∨ Word.Normal (-c,-b,-a) := by
    unfold Word.Normal
    dsimp
    by_cases hpa : 0 < a <;> by_cases hpb : 0 < b <;> by_cases hpc : 0 < c <;> omega
  rcases hcandidates with h|h|h|h|h|h|h|h|h|h|h|h
  all_goals first
    | exact ⟨Equiv.refl _, 1, Or.inl rfl, by simpa [Word.reorder, Word.entry] using h⟩
    | exact ⟨swap12, 1, Or.inl rfl, by simpa [swap12, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01, 1, Or.inl rfl, by simpa [swap01, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01.trans swap02, 1, Or.inl rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02.trans swap01, 1, Or.inl rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02, 1, Or.inl rfl, by simpa [swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨Equiv.refl _, -1, Or.inr rfl, by simpa [Word.reorder, Word.entry] using h⟩
    | exact ⟨swap12, -1, Or.inr rfl, by simpa [swap12, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01, -1, Or.inr rfl, by simpa [swap01, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap01.trans swap02, -1, Or.inr rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02.trans swap01, -1, Or.inr rfl, by
        simpa [swap01, swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩
    | exact ⟨swap02, -1, Or.inr rfl, by simpa [swap02, Equiv.swap_apply_def, Word.reorder, Word.entry] using h⟩

/-- A rank-one rational span is expressed as multiples of a common nontorsion
point, with torsion offsets. No order is imposed on the three indices. -/
def CyclicSpan (L : Line) : Prop :=
  ∃ (G : MordellPoint L.k) (w : Word) (T : Fin 3 → MordellPoint L.k),
    ¬ IsTorsion G ∧ (∀ i, IsTorsion (T i)) ∧ ∀ i, L.point i = w.entry i • G + T i

theorem cyclicSpan_presentation {L : Line} (h : CyclicSpan L)
    (nontorsion : ∀ i, ¬ IsTorsion (L.point i)) : Nonempty (CyclicPresentation L) := by
  obtain ⟨G,w,T,hG,hT,heq⟩ := h
  have hw (i : Fin 3) : w.entry i ≠ 0 := by
    intro hi
    have hh := heq i
    rw [hi, zero_zsmul, zero_add] at hh
    exact nontorsion i (hh ▸ hT i)
  obtain ⟨π,e,he,hn⟩ := normalize_indices w hw
  rcases he with rfl|rfl
  · refine ⟨⟨π,G,hG,w.reorder π 1,hn,T ∘ π, fun i => hT (π i), ?_⟩⟩
    intro i
    simpa [reorder_entry] using heq (π i)
  · have hnG : ¬ IsTorsion (-G) := by
      rintro ⟨n,hn,hzero⟩
      exact hG ⟨n,hn,by simpa using hzero⟩
    refine ⟨⟨π,-G,hnG,w.reorder π (-1),hn,T ∘ π, fun i => hT (π i), ?_⟩⟩
    intro i
    simpa [reorder_entry] using heq (π i)

theorem rankOne_scalene_line (deep : RankOneDeepInputs) (elimination : RankOneElementaryUnproved)
    (L : Line) (nontorsion : ∀ i, ¬ IsTorsion (L.point i)) (h : CyclicSpan L) :
    Exceptional L := by
  obtain ⟨P⟩ := cyclicSpan_presentation h nontorsion
  exact rankOne_scalene deep elimination L P

#print axioms normalize_indices
#print axioms cyclicSpan_presentation
#print axioms rankOne_scalene_line

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

private def wordUpper (a b c : ℤ) := max (b*c-a^2) (max (a*c-b^2) (a*b-c^2))
private def wordLower (a b c : ℤ) := max (-2*b*c-a^2) (max (-2*a*c-b^2) (-2*a*b-c^2))

set_option maxRecDepth 8192 in
theorem large_word_cap_certificate :
    (certifiedWords.filter (fun w => wordIndex w ≥ 7)).all
      (fun (a,b,c) => decide (5 ≤ wordUpper a b c ∨ 13 ≤ wordLower a b c)) = true := by
  decide +kernel

theorem large_word_height_cap {a b c : ℤ} {g : ℝ} (hg : 37/500 ≤ g)
    (hw : (a,b,c) ∈ certifiedWords) (hindex : 7 ≤ wordIndex (a,b,c))
    (hupper : (wordUpper a b c : ℝ)*g ≤ 1897672/1000000)
    (hlower : (wordLower a b c : ℝ)*g ≤ 5009966/1000000) :
    g ≤ 385382/1000000 := by
  have hm : (a,b,c) ∈ certifiedWords.filter (fun w => wordIndex w ≥ 7) :=
    List.mem_filter.mpr ⟨hw, decide_eq_true hindex⟩
  rcases of_decide_eq_true (List.all_eq_true.mp large_word_cap_certificate _ hm) with hu|hl
  · have hu' : (5 : ℝ) ≤ (wordUpper a b c : ℝ) := by exact_mod_cast hu
    have := mul_le_mul_of_nonneg_right hu' (show 0 ≤ g by linarith)
    linarith
  · have hl' : (13 : ℝ) ≤ (wordLower a b c : ℝ) := by exact_mod_cast hl
    have := mul_le_mul_of_nonneg_right hl' (show 0 ≤ g by linarith)
    linarith

/-- The second iterate of order-three translation on the normalized ordinate. -/
theorem orderThreeIterates (y : ℚ) (hp : y+1 ≠ 0) (hm : y-1 ≠ 0) :
    let f := fun z : ℚ => (z-3)/(z+1)
    f (f y) = (-y-3)/(y-1) ∧ f ((-y-3)/(y-1)) = y := by
  dsimp
  have h1 : (y-3)/(y+1)+1 ≠ 0 := by
    intro hz
    field_simp at hz
    exact hm (by linarith)
  have h2 : (-y-3)/(y-1)+1 ≠ 0 := by
    intro hz
    field_simp at hz
    linarith
  constructor
  · apply (div_eq_iff h1).mpr
    field_simp
    ring
  · apply (div_eq_iff h2).mpr
    field_simp
    ring

#print axioms no_threeOrbit
#print axioms large_word_cap_certificate
#print axioms large_word_height_cap
#print axioms orderThreeIterates

end EffectiveHeights.RankOne


namespace EffectiveHeights.RankOne

/-- All rational Mordell generators with parameter t admit the same short model
after a rational scale change. The three equalities specify the scaled x, y and k. -/
theorem normalize_generator_coordinates {x y k : ℚ} (hk : k ≠ 0) (hx : x ≠ 0)
    (hy : y ≠ 0) (h : y^2 = x^3+k) :
    let t := x^3/k
    ∃ scale : ℚ, scale ≠ 0 ∧
      scale^2*x = t*(t+1) ∧ scale^3*y = t*(t+1)^2 ∧ scale^6*k = t^2*(t+1)^3 := by
  dsimp only
  set t := x^3/k with ht
  have hx3 : x^3 = k*t := by rw [ht]; field_simp
  have hy2 : y^2 = k*(t+1) := by rw [h,hx3]; ring
  have h1 : t+1 ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at hy2
    exact pow_ne_zero _ hy hy2
  refine ⟨(t+1)*x/y, div_ne_zero (mul_ne_zero h1 hx) hy, ?_, ?_, ?_⟩
  · calc
      ((t+1)*x/y)^2*x = ((t+1)^2*x^3)/y^2 := by field_simp
      _ = t*(t+1) := by rw [hy2,hx3]; field_simp
  · calc
      ((t+1)*x/y)^3*y = ((t+1)^3*x^3)/y^2 := by field_simp
      _ = t*(t+1)^2 := by rw [hy2,hx3]; field_simp
  · have hy6 : y^6 = (y^2)^3 := by ring
    have hx6 : x^6 = (x^3)^2 := by ring
    calc
      ((t+1)*x/y)^6*k = ((t+1)^6*x^6*k)/y^6 := by field_simp
      _ = t^2*(t+1)^3 := by
        rw [hy6,hy2,hx6,hx3]
        field_simp

theorem order_two_parameter {x k e : ℚ} (hk : k ≠ 0) (he : e^3 = -k) :
    x^3/k = (-x/e)^3 := by
  have hne : e ≠ 0 := by
    intro hz
    rw [hz, zero_pow (by decide : (3 : ℕ) ≠ 0)] at he
    exact hk (by linarith)
  field_simp
  rw [he]
  ring

theorem order_three_parameter {x y k m : ℚ} (hm : m ≠ 0)
    (hk : m^2 = k) (h : y^2 = x^3+k) :
    x^3/k = (y/m)^2 - 1 := by
  rw [← hk] at h ⊢
  field_simp
  linarith


#print axioms normalize_generator_coordinates
#print axioms order_two_parameter
#print axioms order_three_parameter
#print axioms flex_secant_ordinate

end EffectiveHeights.RankOne
