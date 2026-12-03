import Mathlib.LinearAlgebra.FreeModule.Finite.CardQuotient
import Mathlib.LinearAlgebra.Pi
import Mathlib.RingTheory.Ideal.Int
import Mathlib.Tactic

namespace EffectiveHeights.ProgrammeB

open Module

private def zeroHead (n : ℕ) : (Fin n → ℤ) →ₗ[ℤ] (Fin (n + 1) → ℤ) :=
  LinearMap.pi (Fin.cases 0 (fun i => LinearMap.proj i))

private def tailMap (n : ℕ) : (Fin (n + 1) → ℤ) →ₗ[ℤ] (Fin n → ℤ) :=
  LinearMap.pi fun i => LinearMap.proj i.succ

@[simp] private theorem zeroHead_zero {n : ℕ} (x : Fin n → ℤ) : zeroHead n x 0 = 0 := rfl
@[simp] private theorem zeroHead_succ {n : ℕ} (x : Fin n → ℤ) (i : Fin n) :
    zeroHead n x i.succ = x i := rfl
@[simp] private theorem tailMap_apply {n : ℕ} (x : Fin (n + 1) → ℤ) (i : Fin n) :
    tailMap n x i = x i.succ := rfl

private theorem zeroHead_tail {n : ℕ} {x : Fin (n + 1) → ℤ} (hx : x 0 = 0) :
    zeroHead n (tailMap n x) = x := by
  funext i
  exact Fin.cases (by simpa using hx.symm) (fun _ => rfl) i

/-- A lower triangular column basis with positive diagonal and reduced entries
below it. Each vector has a representative modulo the lattice in its residue box. -/
structure ColumnHermiteBasis {n : ℕ} (L : Submodule ℤ (Fin n → ℤ)) where
  basis : Basis (Fin n) ℤ L
  diagonal_pos : ∀ i, 0 < (basis i : Fin n → ℤ) i
  above_zero : ∀ i j, i < j → (basis j : Fin n → ℤ) i = 0
  below_reduced : ∀ i j, j < i → 0 ≤ (basis j : Fin n → ℤ) i ∧
    (basis j : Fin n → ℤ) i < (basis i : Fin n → ℤ) i
  reduce : ∀ x : Fin n → ℤ, ∃ l : L,
    ∀ i, 0 ≤ x i - l.val i ∧ x i - l.val i < (basis i : Fin n → ℤ) i

/-- Construct the column basis by taking a positive generator of the leading
coordinate and applying induction to the sublattice with leading coordinate zero. -/
theorem exists_column_hermite_basis {n : ℕ} (L : Submodule ℤ (Fin n → ℤ))
    (m : ℤ) (hm : 0 < m) (hL : ∀ x : Fin n → ℤ, m • x ∈ L) : Nonempty (ColumnHermiteBasis L) := by
  induction n with
  | zero =>
    let b : Basis (Fin 0) ℤ L := Basis.ofEquivFun (LinearEquiv.ofSubsingleton _ _)
    refine ⟨⟨b, ?_, ?_, ?_, fun _ => ⟨0, fun i => i.elim0⟩⟩⟩
    · intro i; exact i.elim0
    · intro i; exact i.elim0
    · intro i; exact i.elim0
  | succ n ih =>
    let head : (Fin (n + 1) → ℤ) →ₗ[ℤ] ℤ := LinearMap.proj 0
    let I : Ideal ℤ := L.map head
    obtain ⟨g, hg⟩ := Submodule.IsPrincipal.principal I
    let d := |g|
    have hId (z : ℤ) : z ∈ I ↔ d ∣ z := by
      change z ∈ I ↔ |g| ∣ z
      rw [hg, abs_dvd]
      exact Ideal.mem_span_singleton
    have hmI : m ∈ I := by
      refine Submodule.mem_map.mpr ⟨m • (fun _ : Fin (n + 1) => (1 : ℤ)), hL _, ?_⟩
      change m * 1 = m
      ring
    have hd : 0 < d := by
      apply abs_pos.mpr
      intro h
      have hzero := (hId m).mp hmI
      simp [d, h, hm.ne'] at hzero
    obtain ⟨v, hv, hv₀⟩ := Submodule.mem_map.mp ((hId d).mpr dvd_rfl)
    change v 0 = d at hv₀
    let L' := L.comap (zeroHead n)
    have hL' (x : Fin n → ℤ) : m • x ∈ L' := by
      change zeroHead n (m • x) ∈ L
      rw [map_smul]
      exact hL _
    obtain ⟨H⟩ := ih L' hL'
    let lift : L' →ₗ[ℤ] L :=
      ((zeroHead n).comp L'.subtype).codRestrict L fun z => z.property
    have lift_zero (z : L') : (lift z).val 0 = 0 := rfl
    have lift_succ (z : L') (i : Fin n) : (lift z).val i.succ = z.val i := rfl
    obtain ⟨u, hu⟩ := H.reduce (tailMap n v)
    let w : L := ⟨v, hv⟩ - lift u
    have hw₀ : w.val 0 = d := by simp [w, hv₀, lift_zero]
    have hw' (i : Fin n) : 0 ≤ w.val i.succ ∧ w.val i.succ < (H.basis i).val i := by
      simpa [w, lift_succ] using hu i
    let f : (Fin (n + 1) → ℤ) →ₗ[ℤ] L :=
      head.smulRight w + lift.comp (H.basis.equivFun.symm.toLinearMap.comp (tailMap n))
    have hf (x : Fin (n + 1) → ℤ) :
        f x = x 0 • w + lift (H.basis.equivFun.symm (tailMap n x)) := rfl
    have hf₀ (x : Fin (n + 1) → ℤ) : (f x).val 0 = x 0 * d := by
      rw [hf]
      simp [hw₀, lift_zero]
    have hfinj : Function.Injective f := by
      apply LinearMap.ker_eq_bot.mp
      apply LinearMap.ker_eq_bot'.mpr
      intro x hx
      have hxd : x 0 * d = 0 := by
        rw [← hf₀, hx]
        rfl
      have hx₀ := (mul_eq_zero.mp hxd).resolve_right (ne_of_gt hd)
      have hxt (i : Fin n) :
          (H.basis.equivFun.symm (tailMap n x)).val i = 0 := by
        have h := congrArg (fun z : L => z.val i.succ) hx
        rw [hf, hx₀, zero_smul, zero_add, lift_succ] at h
        exact h
      have htail : tailMap n x = 0 := by
        apply H.basis.equivFun.symm.injective
        rw [map_zero]
        exact Subtype.ext (funext hxt)
      funext i
      exact Fin.cases hx₀ (fun j => congrFun htail j) i
    have embedTail (z : L) (hz : z.val 0 = 0) : tailMap n z.val ∈ L' := by
      change zeroHead n (tailMap n z.val) ∈ L
      rw [zeroHead_tail hz]
      exact z.property
    have hfsurj : Function.Surjective f := by
      intro z
      have hzI : z.val 0 ∈ I := Submodule.mem_map.mpr ⟨z.val, z.property, rfl⟩
      obtain ⟨q, hq⟩ := (hId _).mp hzI
      let rem : L := z - q • w
      have hrem : rem.val 0 = 0 := by simp [rem, hw₀, hq, mul_comm]
      let y : L' := ⟨tailMap n rem.val, embedTail rem hrem⟩
      have hy : lift y = rem := Subtype.ext (zeroHead_tail hrem)
      refine ⟨Fin.cons q (H.basis.equivFun y), ?_⟩
      rw [hf]
      have htail : tailMap n (Fin.cons q (H.basis.equivFun y)) = H.basis.equivFun y := rfl
      rw [Fin.cons_zero, htail, LinearEquiv.symm_apply_apply, hy]
      dsimp only [rem]
      abel
    let e := LinearEquiv.ofBijective f ⟨hfinj, hfsurj⟩
    let b : Basis (Fin (n + 1)) ℤ L := Basis.ofEquivFun e.symm
    have hb (i : Fin (n + 1)) : b i = f (Pi.single i 1) := by
      simp only [b, Basis.coe_ofEquivFun, LinearEquiv.symm_symm]
      rfl
    have hb₀ : b 0 = w := by
      rw [hb, hf, Pi.single_eq_same]
      have htail : tailMap n (Pi.single 0 (1 : ℤ)) = 0 := by ext i; simp
      simp [htail]
    have hbs (i : Fin n) : b i.succ = lift (H.basis i) := by
      rw [hb, hf, Pi.single_eq_of_ne (Fin.succ_ne_zero i).symm, zero_smul, zero_add]
      have htail : tailMap n (Pi.single i.succ (1 : ℤ)) = Pi.single i 1 := by
        ext j
        simp [Pi.single_apply]
      rw [htail]
      simp [Basis.equivFun_symm_apply, Pi.single_apply, Finset.sum_ite_eq']
    refine ⟨⟨b, ?_, ?_, ?_, ?_⟩⟩
    · intro i
      induction i using Fin.cases with
      | zero => simpa [hb₀, hw₀] using hd
      | succ i => simpa [hbs, lift_succ] using H.diagonal_pos i
    · intro i j hij
      induction j using Fin.cases with
      | zero => exact (Fin.not_lt_zero _ hij).elim
      | succ j =>
        induction i using Fin.cases with
        | zero => simp [hbs, lift_zero]
        | succ i => simpa [hbs, lift_succ] using H.above_zero i j (Fin.succ_lt_succ_iff.mp hij)
    · intro i j hij
      induction i using Fin.cases with
      | zero => exact (Fin.not_lt_zero _ hij).elim
      | succ i =>
        induction j using Fin.cases with
        | zero => simpa [hb₀, hbs, lift_succ] using hw' i
        | succ j => simpa [hbs, lift_succ] using H.below_reduced i j (Fin.succ_lt_succ_iff.mp hij)
    · intro x
      let q := x 0 / d
      let rem : Fin (n + 1) → ℤ := x - q • w.val
      obtain ⟨y, hy⟩ := H.reduce (tailMap n rem)
      refine ⟨q • w + lift y, ?_⟩
      intro i
      induction i using Fin.cases with
      | zero =>
        have hmod : x 0 - q * d = x 0 % d := by
          dsimp only [q]
          linear_combination -(Int.emod_add_ediv_mul (x 0) d)
        simpa [hb₀, hw₀, lift_zero, smul_eq_mul, hmod] using
          (And.intro (Int.emod_nonneg (x 0) (ne_of_gt hd)) (Int.emod_lt_of_pos (x 0) hd))
      | succ i =>
        have h : x i.succ - (q • w + lift y).val i.succ = rem i.succ - y.val i := by
          simp [rem, lift_succ]
          ring
        rw [h, hbs, lift_succ]
        exact hy i

private theorem one_add_sum_sub_le_prod {ι : Type*} (s : Finset ι) (d : ι → ℤ)
    (hd : ∀ i, 1 ≤ d i) : 1 + ∑ i ∈ s, (d i - 1) ≤ ∏ i ∈ s, d i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.sum_insert hi, Finset.prod_insert hi]
    have hsum : 0 ≤ ∑ j ∈ s, (d j - 1) := Finset.sum_nonneg fun j _ => sub_nonneg.mpr (hd j)
    calc
      _ = d i + ∑ j ∈ s, (d j - 1) := by ring
      _ ≤ d i * (1 + ∑ j ∈ s, (d j - 1)) := by
        nlinarith only [mul_nonneg (sub_nonneg.mpr (hd i)) hsum]
      _ ≤ _ := mul_le_mul_of_nonneg_left ih (by linarith [hd i])

/-- Every column has ℓ¹ norm at most the lattice index. Mathlib's determinant
formula for the quotient cardinal identifies the product of the diagonal entries
with that index. -/
theorem ColumnHermiteBasis.column_sum_le_index {n : ℕ} {L : Submodule ℤ (Fin n → ℤ)}
    (H : ColumnHermiteBasis L) (j : Fin n) :
    ∑ i, |(H.basis j).val i| ≤ (Nat.card ((Fin n → ℤ) ⧸ L) : ℤ) := by
  let d (i : Fin n) := (H.basis i).val i
  have hd (i : Fin n) : 1 ≤ d i := H.diagonal_pos i
  let M : Matrix (Fin n) (Fin n) ℤ := fun i k => (H.basis k).val i
  have ht : M.IsLowerTriangular := fun _ _ h => H.above_zero _ _ h
  have hM : (Pi.basisFun ℤ (Fin n)).toMatrix ((↑) ∘ H.basis) = M := by
    ext i k
    simp [Basis.toMatrix_apply, M]
  have hdet := L.natAbs_det_basis_change (Pi.basisFun ℤ (Fin n)) H.basis
  rw [Basis.det_apply, hM, Matrix.det_of_isLowerTriangular M ht] at hdet
  have hindex : (Nat.card ((Fin n → ℤ) ⧸ L) : ℤ) = ∏ i, d i := by
    rw [← hdet, Int.natCast_natAbs, abs_of_nonneg (Finset.prod_nonneg fun i _ => (H.diagonal_pos i).le)]
  calc
    _ ≤ ∑ i : Fin n, ((if i = j then 1 else 0) + (d i - 1)) := by
      apply Finset.sum_le_sum
      intro i _
      rcases lt_trichotomy i j with hij | rfl | hji
      · simpa [H.above_zero i j hij, hij.ne] using hd i
      · simp [d, abs_of_pos (H.diagonal_pos i)]
      · obtain ⟨h₁, h₂⟩ := H.below_reduced i j hji
        simp only [hji.ne.symm, ite_false, zero_add, abs_of_nonneg h₁, d]
        omega
    _ = 1 + ∑ i, (d i - 1) := by simp [Finset.sum_add_distrib]
    _ ≤ _ := hindex ▸ one_add_sum_sub_le_prod Finset.univ d hd

open Matrix

/-- The relation map of a rectangular integer matrix with a chosen square pivot
block and the remaining columns to its right. -/
def pivotRelationMap {r k : ℕ} (A : Matrix (Fin r) (Fin r) ℤ) (B : Matrix (Fin r) (Fin k) ℤ) :
    ((Fin r → ℤ) × (Fin k → ℤ)) →ₗ[ℤ] (Fin r → ℤ) :=
  A.mulVecLin.comp (LinearMap.fst ℤ _ _) + B.mulVecLin.comp (LinearMap.snd ℤ _ _)

/-- A maximal nonsingular pivot minor bounds a full integer basis of the kernel
in the sup norm. `hmax` asks only for the comparisons with minors that replace
one pivot column, which are the Cramer determinants. -/
theorem saturated_kernel_basis_bound {r k : ℕ} (A : Matrix (Fin r) (Fin r) ℤ)
    (B : Matrix (Fin r) (Fin k) ℤ) (hA : A.det ≠ 0)
    (hmax : ∀ i j, |(A.cramer (fun t => B t j)) i| ≤ |A.det|) :
    ∃ basis : Basis (Fin k) ℤ (pivotRelationMap A B).ker,
      (∀ j i, |(basis j).val.1 i| ≤ |A.det|) ∧ (∀ j i, |(basis j).val.2 i| ≤ |A.det|) := by
  classical
  let AR := A.mulVecLin.range
  let L := AR.comap B.mulVecLin
  have hAA : Function.Injective A.mulVecLin := mulVec_injective_of_det_ne_zero hA
  let eA : (Fin r → ℤ) ≃ₗ[ℤ] AR := LinearEquiv.ofBijective A.mulVecLin.rangeRestrict
    ⟨fun _ _ h => hAA (congrArg Subtype.val h), fun z => by
      obtain ⟨x, hx⟩ := z.property
      exact ⟨x, Subtype.ext hx⟩⟩
  have hcard : Nat.card ((Fin r → ℤ) ⧸ AR) = A.det.natAbs := by
    have h := Submodule.natAbs_det_equiv AR eA
    change (LinearMap.det A.mulVecLin).natAbs = _ at h
    rw [← Matrix.toLin'_apply', LinearMap.det_toLin'] at h
    exact h.symm
  have : Finite ((Fin r → ℤ) ⧸ AR) := Nat.finite_of_card_ne_zero (by simpa [hcard] using hA)
  let qmap := L.mapQ AR B.mulVecLin le_rfl
  have hqinj : Function.Injective qmap := by
    intro x y heq
    obtain ⟨x, rfl⟩ := L.mkQ_surjective x
    obtain ⟨y, rfl⟩ := L.mkQ_surjective y
    change (Submodule.Quotient.mk x : _ ⧸ L) = Submodule.Quotient.mk y
    apply (Submodule.Quotient.eq L).mpr
    change (Submodule.Quotient.mk (B.mulVecLin x) : _ ⧸ AR) = Submodule.Quotient.mk (B.mulVecLin y) at heq
    exact (by rw [map_sub]; exact (Submodule.Quotient.eq AR).mp heq : B.mulVecLin (x - y) ∈ AR)
  have hindex : (Nat.card ((Fin k → ℤ) ⧸ L) : ℤ) ≤ |A.det| := by
    have h := Nat.card_le_card_of_injective qmap hqinj
    rw [hcard] at h
    rw [← Int.natCast_natAbs]
    exact_mod_cast h
  have hmod (y : Fin k → ℤ) : A.det • y ∈ L := by
    change B.mulVecLin (A.det • y) ∈ AR
    rw [map_smul]
    exact ⟨A.cramer (B *ᵥ y), A.mulVec_cramer (B *ᵥ y)⟩
  have mpos : 0 < |A.det| := abs_pos.mpr hA
  obtain ⟨H⟩ := exists_column_hermite_basis L |A.det| mpos fun y => by
    by_cases h : 0 ≤ A.det
    · rw [abs_of_nonneg h]
      exact hmod y
    · rw [abs_of_neg (lt_of_not_ge h), neg_smul]
      exact L.neg_mem (hmod y)
  let F := pivotRelationMap A B
  let readPivot : L →ₗ[ℤ] (Fin r → ℤ) := eA.symm.toLinearMap.comp
    ((B.mulVecLin.comp L.subtype).codRestrict AR fun y => y.property)
  have hread (y : L) : A *ᵥ readPivot y = B *ᵥ y.val := by
    exact congrArg Subtype.val (eA.apply_symm_apply ⟨B *ᵥ y.val, y.property⟩)
  let insert : L →ₗ[ℤ] F.ker := ((-readPivot).prod L.subtype).codRestrict F.ker fun y => by
    change A *ᵥ (-readPivot y) + B *ᵥ y.val = 0
    rw [Matrix.mulVec_neg, hread, neg_add_cancel]
  have hinsert (y : L) : (insert y).val = (-readPivot y, y.val) := rfl
  have hbij : Function.Bijective insert := by
    constructor
    · intro x y h
      exact Subtype.ext (congrArg (fun z : F.ker => z.val.2) h)
    · intro z
      have hz : A *ᵥ z.val.1 + B *ᵥ z.val.2 = 0 := z.property
      have hn : A *ᵥ (-z.val.1) = B *ᵥ z.val.2 := by rw [Matrix.mulVec_neg, neg_eq_iff_add_eq_zero]; exact hz
      let y : L := ⟨z.val.2, ⟨-z.val.1, hn⟩⟩
      have he : readPivot y = -z.val.1 := hAA ((hread y).trans hn.symm)
      exact ⟨y, Subtype.ext (by rw [hinsert, he, neg_neg])⟩
  let basis : Basis (Fin k) ℤ F.ker := H.basis.map (LinearEquiv.ofBijective insert hbij)
  have hb (j : Fin k) : (basis j).val = (-readPivot (H.basis j), (H.basis j).val) := rfl
  have h₁ (y : L) (i : Fin r) : |readPivot y i| ≤ ∑ j, |y.val j| := by
    let C := A.adjugate * B
    have hC (i : Fin r) (j : Fin k) : |C i j| ≤ |A.det| := by
      simpa [C, Matrix.cramer_eq_adjugate_mulVec, Matrix.mul_apply, Matrix.mulVec, dotProduct] using hmax i j
    have he : C *ᵥ y.val = A.det • readPivot y := by
      dsimp only [C]
      rw [← Matrix.mulVec_mulVec, ← hread, Matrix.mulVec_mulVec, Matrix.adjugate_mul,
        Matrix.smul_mulVec, Matrix.one_mulVec]
    have hei := congrFun he i
    change ∑ j, C i j * y.val j = A.det * readPivot y i at hei
    apply le_of_mul_le_mul_left _ mpos
    calc
      |A.det| * |readPivot y i| = |∑ j, C i j * y.val j| := by rw [← abs_mul, ← hei]
      _ ≤ ∑ j, |C i j * y.val j| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ j, |A.det| * |y.val j| := Finset.sum_le_sum fun j _ => by
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_right (hC i j) (abs_nonneg _)
      _ = _ := (Finset.mul_sum _ _ _).symm
  refine ⟨basis, ?_, ?_⟩
  · intro j i
    change |(basis j).val.1 i| ≤ |A.det|
    rw [hb]
    change |-readPivot (H.basis j) i| ≤ |A.det|
    rw [abs_neg]
    exact (h₁ _ _).trans ((H.column_sum_le_index j).trans hindex)
  · intro j i
    change |(basis j).val.2 i| ≤ |A.det|
    rw [hb]
    exact (Finset.single_le_sum (fun k _ => abs_nonneg ((H.basis j).val k))
      (Finset.mem_univ i)).trans ((H.column_sum_le_index j).trans hindex)

/-- The integer kernel is saturated because the codomain has no integer torsion. -/
theorem pivot_kernel_saturated {r k : ℕ} (A : Matrix (Fin r) (Fin r) ℤ)
    (B : Matrix (Fin r) (Fin k) ℤ) {m : ℤ} (hm : m ≠ 0)
    (x : (Fin r → ℤ) × (Fin k → ℤ)) (hx : m • x ∈ (pivotRelationMap A B).ker) :
    x ∈ (pivotRelationMap A B).ker := by
  rw [LinearMap.mem_ker, map_smul] at hx
  rw [LinearMap.mem_ker]
  funext i
  have h := congrFun hx i
  exact (mul_eq_zero.mp h).resolve_left hm

end EffectiveHeights.ProgrammeB
