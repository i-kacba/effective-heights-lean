import EffectiveHeights.RankOne.GroupedMask

/-! In a fixed pair of ordinates the trace is linear in the third. The
nonzero slopes use the checked inverse of their residue. -/

namespace EffectiveHeights.RankOne.Sieve

def inverseCheck (p : ℕ) : Bool :=
  (List.range p).all fun (i : ℕ) => i == 0 || (i * i^(p-2)) % p == 1

def traceLookup (p : ℕ) (k a b : ℤ) : ℤ → Bool :=
  if a == -1 || b == -1 then fun _ => true else
    let s := (a+b) % (p : ℤ)
    let t := a*b+k
    if s = 0 then fun c => c == -1 || t % p == 0
    else
      let root := (-t * s^(p-2)) % (p : ℤ)
      fun c => c == -1 || c % (p : ℤ) == root

private theorem int_emod_zero {p : ℕ} (a : ℤ) : a % (p : ℤ) = 0 ↔ (a : ZMod p) = 0 :=
  Int.dvd_iff_emod_eq_zero.symm.trans (ZMod.intCast_zmod_eq_zero_iff_dvd a p).symm

theorem traceLookup_eq {p : ℕ} (hp : 0 < p) (hinv : inverseCheck p = true)
    (k a b c : ℤ) : traceLookup p k a b c = traceTest p k a b c := by
  by_cases ha : a = -1
  · simp [traceLookup,traceTest,ha]
  by_cases hb : b = -1
  · simp [traceLookup,traceTest,hb]
  let s := (a+b) % (p : ℤ)
  let t := a*b+k
  have ha' : (a == -1) = false := beq_eq_false_iff_ne.mpr ha
  have hb' : (b == -1) = false := beq_eq_false_iff_ne.mpr hb
  have hlookup : traceLookup p k a b c =
      (if s = 0 then c == -1 || t % p == 0 else
        c == -1 || c % (p : ℤ) == (-t*s^(p-2)) % p) := by
    by_cases hz : (a+b) % (p : ℤ) = 0 <;> simp [traceLookup,ha,hb,s,t,hz]
  rw [hlookup]
  by_cases hc : c = -1
  · simp [traceTest,hc]
  have hc' : (c == -1) = false := beq_eq_false_iff_ne.mpr hc
  simp only [traceTest,ha',hb',hc',Bool.false_or]
  have hsZ : (s : ZMod p) = (a : ZMod p)+(b : ZMod p) := by
    dsimp [s]
    simp [ZMod.intCast_mod]
  have htrace : ((a*b+a*c+b*c+k : ℤ) : ZMod p) =
      (s : ZMod p)*(c : ZMod p) + (t : ZMod p) := by
    rw [hsZ]
    dsimp [t]
    push_cast
    ring
  apply Bool.eq_iff_iff.mpr
  by_cases hs : s = 0
  · rw [if_pos hs]
    simp only [beq_iff_eq,int_emod_zero,htrace,hs,Int.cast_zero,zero_mul,zero_add]
  · have hs₀ : 0 ≤ s := Int.emod_nonneg _ (by omega)
    have hsp : s < (p : ℤ) := Int.emod_lt_of_pos _ (by omega)
    have hn : (s.toNat : ℤ) = s := Int.toNat_of_nonneg hs₀
    have hstep := List.all_eq_true.mp hinv s.toNat (List.mem_range.mpr (by omega))
    have hnat : s.toNat ≠ 0 := by omega
    have hstep' : (s.toNat * s.toNat^(p-2)) % p = 1 := by simpa [hnat] using hstep
    have hint : (s * s^(p-2)) % (p : ℤ) = 1 := by
      rw [← hn]
      exact_mod_cast hstep'
    have hunit : (s : ZMod p) * (s : ZMod p)^(p-2) = 1 := by
      simpa [ZMod.intCast_mod] using congrArg (fun z : ℤ => (z : ZMod p)) hint
    rw [if_neg hs]
    simp only [beq_iff_eq,← ZMod.intCast_eq_intCast_iff',int_emod_zero,htrace,
      Int.cast_mul,Int.cast_neg,Int.cast_pow]
    constructor
    · intro he
      calc
        (s : ZMod p)*(c : ZMod p)+(t : ZMod p) =
            -(t : ZMod p)*((s : ZMod p)*(s : ZMod p)^(p-2))+(t : ZMod p) := by rw [he]; ring
        _ = 0 := by rw [hunit]; ring
    · intro he
      calc
        (c : ZMod p) = ((s : ZMod p)*(c : ZMod p)+(t : ZMod p))*(s : ZMod p)^(p-2) -
            (t : ZMod p)*(s : ZMod p)^(p-2) := by
          calc
            _ = (c : ZMod p)*((s : ZMod p)*(s : ZMod p)^(p-2)) := by rw [hunit,mul_one]
            _ = _ := by ring
        _ = _ := by rw [he]; ring

def groupedMaskFast (order p : ℕ) (coords : Ordinates) (x y z : List Bucket) : ℕ :=
  match coords with
  | none => 2^(cases order).length-1
  | some (k,ys) =>
      combineWith (traceLookup p k) (mergeOrdinates order p ys x) (mergeOrdinates order p ys y)
        (mergeOrdinates order p ys z)

theorem groupedMaskFast_eq (order p : ℕ) (coords : Ordinates) (x y z : List Bucket)
    (hp : 0 < p) (hinv : inverseCheck p = true) :
    groupedMaskFast order p coords x y z = groupedMask order p coords x y z := by
  have e (k : ℤ) : traceLookup p k = traceTest p k := by
    funext a b c
    exact traceLookup_eq hp hinv k a b c
  cases coords with
  | none => rfl
  | some kv =>
    rcases kv with ⟨k,ys⟩
    simp [groupedMaskFast,groupedMask,combineMasks,e]

#print axioms traceLookup_eq

end EffectiveHeights.RankOne.Sieve
