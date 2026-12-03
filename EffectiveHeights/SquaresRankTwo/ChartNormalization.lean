module

public import EffectiveHeights.SquaresRankTwo.Assembly
public import EffectiveHeights.SquaresRankTwo.ChartTableCheck
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

@[expose] public section

namespace EffectiveHeights.Squares22

private theorem val_modN {p : ℕ} [NeZero p] (x : ℤ) :
    (x : ZMod p).val = modN x p := by
  unfold modN
  rw [← ZMod.val_intCast, Int.toNat_natCast]

private theorem rt_square {p : ℕ} [NeZero p] (h : rootTableCheck p = true) {x : ZMod p}
    (hx : IsSquare x) : (roots p)[x.val]!.isSome := by
  obtain ⟨a,rfl⟩ := hx
  rw [ZMod.val_mul]
  exact List.all_eq_true.mp h _ (List.mem_range.mpr (ZMod.val_lt a))

private theorem offset_reflected_mul (r : RelationRow) (i : Fin 3) (x : ℤ) :
    offset (reflectedIndex r i)*x = offset i*reflectedStep r x := by
  cases h : reverseEndpoints r
  · simp [reflectedIndex,reflectedStep,h]
  · fin_cases i <;> simp [reflectedIndex,reflectedStep,h,offset,Fin.rev]

private theorem raw_square {p : ℕ} (B : Board) (r t : RelationRow) (i j : Fin 3) :
    IsSquare (((B.m + offset i * reflectedStep r B.S +
      offset j * reflectedStep t B.D : ℤ) : ZMod p)) := by
  refine ⟨(B.root (reflectedIndex r i) (reflectedIndex t j) : ZMod p),?_⟩
  have e := B.square_eq (reflectedIndex r i) (reflectedIndex t j)
  have e' : B.root (reflectedIndex r i) (reflectedIndex t j) ^ 2 =
      B.m + offset i * reflectedStep r B.S + offset j * reflectedStep t B.D := by
    simpa [cell,middle,Board.m,offset_reflected_mul] using e
  rw [← Int.cast_mul, ← pow_two]
  exact congrArg (fun x : ℤ => (x : ZMod p)) e'.symm

private theorem val_mkChart_eq {p : ℕ} [NeZero p] (m d s : ℤ) (i j : Fin 3) :
    modN ((modN m p : ℤ) + offset i * modN s p + offset j * modN d p) p =
      ((m + offset i * s + offset j * d : ℤ) : ZMod p).val := by
  rw [← val_modN]
  congr 1
  push_cast
  simp only [← val_modN, ZMod.natCast_zmod_val]

private theorem raw_chart_mem {p : ℕ} [NeZero p] (B : Board) (r t : RelationRow)
    (hp1 : 1 < p) (hB : Primitive B.m B.D B.S) (h : rootTableCheck p = true) :
    (modN B.m p, modN (reflectedStep t B.D) p, modN (reflectedStep r B.S) p) ∈
      residueCharts p (roots p) := by
  let m := modN B.m p
  let d := modN (reflectedStep t B.D) p
  let s := modN (reflectedStep r B.S) p
  have ltmod (z : ℤ) : modN z p < p := by
    rw [← val_modN]
    exact ZMod.val_lt _
  have allCells (i j : Fin 3) : (roots p)[modN ((m : ℤ)+offset i*s+offset j*d) p]!.isSome := by
    simp only [m,d,s,val_mkChart_eq]
    exact rt_square h (raw_square B r t i j)
  have hmodm : modN (m : ℤ) p = m := by
    rw [← val_modN, Int.cast_natCast, ZMod.val_natCast, Nat.mod_eq_of_lt (ltmod B.m)]
  have hm : (roots p)[m]!.isSome := by simpa [offset,hmodm] using allCells 1 1
  have hD₁ : squareTest p (roots p) ((m : ℤ)+d) := by simpa [squareTest,offset] using allCells 1 2
  have hD₂ : squareTest p (roots p) ((m : ℤ)-d) := by
    simpa [squareTest,offset,sub_eq_add_neg] using allCells 1 0
  have hS₁ : squareTest p (roots p) ((m : ℤ)+s) := by simpa [squareTest,offset] using allCells 2 1
  have hS₂ : squareTest p (roots p) ((m : ℤ)-s) := by
    simpa [squareTest,offset,sub_eq_add_neg] using allCells 0 1
  have hxyz : ¬ (m = 0 ∧ d = 0 ∧ s = 0) := by
    rintro ⟨h₁,h₂,h₃⟩
    have zero_mod (x : ℤ) (hx : modN x p = 0) : (p : ℤ) ∣ x := by
      have hvan : (x : ZMod p) = 0 := by
        have hval : (x : ZMod p).val = 0 := (val_modN _).trans hx
        simpa [hval] using (ZMod.natCast_zmod_val (x : ZMod p)).symm
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hvan
    have hd := zero_mod _ h₂
    have hs := zero_mod _ h₃
    unfold reflectedStep at hd hs
    have hd' : (p : ℤ) ∣ B.D := by split at hd <;> simpa using hd
    have hs' : (p : ℤ) ∣ B.S := by split at hs <;> simpa using hs
    have eq := primitive_dvd hB p (zero_mod _ h₁) hd' hs'
    omega
  have hn : (m != 0 || d != 0 || s != 0) = true := by
    by_cases em : m = 0 <;> by_cases ed : d = 0 <;> by_cases es : s = 0 <;> simp_all
  have h9 : nineSquares p (roots p) m d s = true := by
    have e : offsets = (List.finRange 3).map offset := by decide
    unfold nineSquares
    simp only [e, List.all_map, List.all_eq_true, Function.comp_apply]
    exact fun i _ j _ => allCells i j
  unfold residueCharts
  refine List.mem_flatMap.mpr ⟨m, List.mem_filter.mpr ⟨List.mem_range.mpr (ltmod B.m),hm⟩,?_⟩
  refine List.mem_flatMap.mpr ⟨d,List.mem_filter.mpr ⟨List.mem_range.mpr (ltmod (reflectedStep t B.D)), by simp [hD₁,hD₂]⟩,?_⟩
  refine List.mem_filterMap.mpr ⟨s,List.mem_filter.mpr
    ⟨List.mem_range.mpr (ltmod (reflectedStep r B.S)), by simp [hS₁,hS₂]⟩,?_⟩
  change (if (m != 0 || d != 0 || s != 0) && nineSquares p (roots p) m d s then
    some (m,d,s) else none) = some (m,d,s)
  simp [hn,h9]

theorem normalize_chart (B : Board) (r t : RelationRow) {p : ℕ}
    (hB : Primitive B.m B.D B.S) (hp : 5 ≤ p)
    (checked : (rootTableCheck p && normalizedChartCheck p) = true) :
    ∃ cfg ∈ families p, ChartLift B r t p cfg := by
  let : NeZero p := ⟨by omega⟩
  obtain ⟨hroot,hcheck⟩ := Bool.and_eq_true_iff.mp checked
  let raw := (modN B.m p, modN (reflectedStep t B.D) p, modN (reflectedStep r B.S) p)
  have hmem : raw ∈ residueCharts p (roots p) := raw_chart_mem B r t (by omega) hB hroot
  obtain ⟨cfg,hcfg,hunit⟩ := List.any_eq_true.mp (List.all_eq_true.mp hcheck raw hmem)
  obtain ⟨u,hu,he⟩ := List.any_eq_true.mp hunit
  have hcop : Nat.gcd u p = 1 := by
    have hh := (List.mem_filter.mp hu).2
    simpa only [beq_iff_eq] using hh
  have he' : squareScale p u cfg = raw := beq_iff_eq.mp he
  have dv {x : ℤ} {y : ℕ} (ex : y % p = modN x p) : (p : ℤ) ∣ x-y := by
    have ex' := congrArg (fun z : ℕ => (z : ZMod p)) ex
    have hxy : (y : ZMod p) = (x : ZMod p) := by
      simpa only [ZMod.natCast_mod, ← val_modN, ZMod.natCast_zmod_val] using ex'
    exact (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp (by simpa only [Int.cast_natCast] using hxy)
  refine ⟨cfg,hcfg,⟨u,?_⟩⟩
  rw [show chartModulus p = p by simp [chartModulus, show p ≠ 2 by omega, show p ≠ 3 by omega]]
  refine ⟨by simpa using hcop,?_,?_,?_⟩
  · exact_mod_cast dv (congrArg Prod.fst he')
  · exact_mod_cast dv (congrArg (fun c : Chart => c.2.1) he')
  · exact_mod_cast dv (congrArg (fun c : Chart => c.2.2) he')

end EffectiveHeights.Squares22
