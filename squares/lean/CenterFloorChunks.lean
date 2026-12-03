import CenterFloor

namespace Squares22

private theorem hypotenuse_mem {e k h : ℕ} (hk : 0 < k) (hh : 0 < h) (he : e = k*h) :
    h ∈ hypotenuses e := by
  unfold hypotenuses
  rw [he]
  rcases Nat.le_sqrt_of_eq_mul (rfl : k*h = k*h) with ksmall | hsmall
  · refine List.mem_flatMap.mpr ⟨k,List.mem_range'_1.mpr ⟨by omega,by omega⟩,?_⟩
    simp [Nat.mul_mod_right,Nat.mul_div_cancel_left _ hk]
  · refine List.mem_flatMap.mpr ⟨h,List.mem_range'_1.mpr ⟨by omega,by omega⟩,?_⟩
    simp [Nat.mul_mod_left]

private theorem gapSearch_mem {k h U V : ℕ} (hVU : V < U) (sum : U^2+V^2 = h)
    (fuel u v : ℕ) (hu : U ≤ u) (hv : v ≤ V) (hf : u-v < fuel) :
    4*k^2*U*V*(U^2-V^2) ∈ gapSearch k h fuel u v := by
  induction fuel generalizing u v with
  | zero => omega
  | succ fuel ih =>
    have hlt : ¬ u ≤ v := by omega
    have huv : U^2 ≤ u^2 := Nat.pow_le_pow_left hu 2
    unfold gapSearch
    rw [if_neg hlt]
    by_cases hsm : u^2+v^2 < h
    · rw [if_pos hsm]
      have hnext : v+1 ≤ V := by
        by_contra! hbad
        have ev : v = V := by omega
        rw [ev] at hsm
        omega
      exact ih u (v+1) hu hnext (by omega)
    · rw [if_neg hsm]
      by_cases he : u = U
      · subst u
        have hv' : v = V := by
          by_contra! hvne
          have hlt : v^2 < V^2 := Nat.pow_lt_pow_left (by omega : v < V) (by decide)
          omega
        subst v
        simp [sum]
      · have hm : 4*k^2*U*V*(U^2-V^2) ∈ gapSearch k h fuel (u-1) v :=
          ih (u-1) v (by omega) hv (by omega)
        split <;> simp [hm]

theorem offsetsAt_mem {e g : ℤ} (he : 0 < e) (hg : 0 < g) (ho : IsOffset e g) :
    g.natAbs ∈ offsetsAt e.natAbs := by
  obtain ⟨k,u,v,hk,hv,hvu,hE,hG⟩ := offset_parameters he hg ho
  let h := u^2+v^2
  have hh : 0 < h := by dsimp [h]; positivity
  have hu : u ≤ h.sqrt := Nat.le_sqrt'.mpr (by dsimp [h]; omega)
  have hk' : e.natAbs / h = k := by rw [hE]; exact Nat.mul_div_cancel _ hh
  unfold offsetsAt
  refine List.mem_flatMap.mpr ⟨h,hypotenuse_mem hk hh hE,?_⟩
  rw [hG, hk']
  exact gapSearch_mem hvu rfl _ _ _ hu hv (by omega)

theorem center_chunk_of_check {start length : ℕ} (h : checkCenterChunk start length = true)
    (B : Board) (hlo : start ≤ B.e.natAbs) (hhi : B.e.natAbs < start+length) : False := by
  apply no_board_from_offsets B (values := offsetsAt B.e.natAbs)
  · exact fun _ => offsetsAt_mem B.center_pos
  · exact List.all_eq_true.mp h _ (List.mem_range'_1.mpr ⟨hlo,hhi⟩)

#print axioms offsetsAt_mem
#print axioms center_chunk_of_check

end Squares22
