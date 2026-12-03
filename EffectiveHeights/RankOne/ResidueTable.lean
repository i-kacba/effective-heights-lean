import EffectiveHeights.RankOne.ShiftedSeeds
import EffectiveHeights.RankOne.ResidueAddition

/-! Interpretation of the table's nonnegative multiples and torsion translates. -/

namespace EffectiveHeights.RankOne.Sieve

open ClearedReduction WeierstrassCurve.Affine

private theorem scan_encodes {p : ℕ} [Fact p.Prime] {k : ZMod p}
    {r : ResiduePoint} {P : (shortCurve 0 k).Point} (h : ResidueEncoding r P)
    {n N : ℕ} (hn : n ≤ N) :
    ∃ s, (List.scanl (reduceAdd p) none (List.replicate N r))[n]? = some s ∧
      ResidueEncoding s (n • P) := by
  induction n with
  | zero =>
    exact ⟨none,by rw [List.getElem?_scanl_zero],by rw [zero_nsmul]; trivial⟩
  | succ n ih =>
    obtain ⟨s,hs,hP⟩ := ih (by omega)
    refine ⟨reduceAdd p s r,?_,?_⟩
    · rw [List.getElem?_succ_scanl,hs,List.getElem?_replicate_of_lt (by omega)]
      rfl
    · rw [succ_nsmul]
      exact reduceAdd_encodes hP h

private theorem get_flatMap_blocks {α β γ : Type*} (f : α → β → γ)
    (xs : List α) (ys : List β) {i j : ℕ} {a : α} {b : β}
    (hi : xs[i]? = some a) (hj : ys[j]? = some b) :
    (xs.flatMap fun x => ys.map (f x))[i*ys.length+j]? = some (f a b) := by
  induction xs generalizing i with
  | nil => simp at hi
  | cons x xs ih =>
    have hj' : j < ys.length := (List.getElem?_eq_some_iff.mp hj).1
    cases i with
    | zero =>
      simp only [List.getElem?_cons_zero,Option.some.injEq] at hi
      subst x
      simp only [Nat.zero_mul,Nat.zero_add,List.flatMap_cons]
      rw [List.getElem?_append_left (by simpa using hj'),List.getElem?_map,hj]
      rfl
    | succ i =>
      simp only [List.getElem?_cons_succ] at hi
      rw [List.flatMap_cons,List.getElem?_append_right (by simp [Nat.succ_mul]; omega)]
      simpa only [List.length_map,Nat.succ_mul,Nat.add_right_comm,Nat.add_sub_cancel] using ih hi

private def rawY : ResiduePoint → ℤ
  | none => -1
  | some (_,y) => y

private theorem rawY_encodes {p : ℕ} [Fact p.Prime] {k : ZMod p}
    {s : ResiduePoint} {P : (shortCurve 0 k).Point} (h : ResidueEncoding s P) :
    (rawY s = -1 ∧ affineOrdinate P = none) ∨
      (0 ≤ rawY s ∧ affineOrdinate P = some (rawY s : ZMod p)) := by
  cases s with
  | none =>
    cases P
    · exact Or.inl ⟨rfl,rfl⟩
    · exact h.elim
  | some s =>
    rcases s with ⟨x,y⟩
    cases P
    · exact h.elim
    · exact Or.inr ⟨h.2.1.1, congrArg some h.2.2.2.symm⟩

private theorem encode_seed_pair {p : ℕ} [Fact p.Prime] {k : ZMod p} {x y : ℤ}
    {u v : ZMod p} {h : (shortCurve 0 k).Nonsingular u v}
    (hx : (x : ZMod p) = u) (hy : (y : ZMod p) = v) :
    ResidueEncoding (some (x % (p : ℤ),y % (p : ℤ))) (.some u v h) := by
  subst u v
  exact encoding_mod h

/-- A nonnegative multiple and offset select the ordinate of the point sum.
A value of `-1` denotes the identity. -/
theorem table_entry_ordinate {p order : ℕ} [Fact p.Prime] {r kmod : ℤ} {ys : Array ℤ}
    (ho : 0 < order) (g : ShiftedSeeds order (r : ZMod p))
    (hrow : ordinateTable order p r = some (kmod,ys))
    {i j : ℕ} (h₁ : i < 34) (hj : j < order) :
    ∃ v : ℤ, ys[i*order+j]? = some v ∧
      ((v = -1 ∧ affineOrdinate ((i+1) • g.generator + j • g.torsion) = none) ∨
        (0 ≤ v ∧ affineOrdinate ((i+1) • g.generator + j • g.torsion) = some (v : ZMod p))) := by
  let t := (if order = 2 then r^3 else r*r-1) % (p : ℤ)
  let k := (t*t*(t+1)^3) % (p : ℤ)
  let G : ResiduePoint := some (t*(t+1) % (p : ℤ),t*(t+1)^2 % (p : ℤ))
  let T : ResiduePoint := if order = 2 then some ((-r^2*(t+1)) % (p : ℤ),0) else
    some (0,(t*r^3) % (p : ℤ))
  let X := (List.scanl (reduceAdd p) none (List.replicate 34 G)).drop 1
  let Y := List.scanl (reduceAdd p) none (List.replicate (order-1) T)
  change (if k = 0 then none else
    some (k,(X.flatMap fun nG => Y.map (fun jT => rawY (reduceAdd p nG jT))).toArray)) =
      some (kmod,ys) at hrow
  have he : ys = (X.flatMap fun nG => Y.map (fun jT => rawY (reduceAdd p nG jT))).toArray := by
    split at hrow
    · cases hrow
    · exact (Prod.mk.inj (Option.some.inj hrow)).2.symm
  have ht : (t : ZMod p) = seedParameter order (r : ZMod p) := by
    by_cases h : order = 2 <;> simp [t,seedParameter,h,ZMod.intCast_mod]
  have hG : ResidueEncoding G g.generator := by
    apply encode_seed_pair <;> simp [ShiftedSeeds.generator,generatorXY,Int.cast_mul,Int.cast_pow,ht]
  have hT : ResidueEncoding T g.torsion := by
    by_cases h : order = 2
    · have hT' := encode_seed_pair (h := g.torsionSmooth) (x := -r^2*(t+1)) (y := 0)
          (by simp [torsionXY,h,ht]) (by simp [torsionXY,h])
      simpa [T,h,ShiftedSeeds.torsion] using hT'
    · have hT' := encode_seed_pair (h := g.torsionSmooth) (x := 0) (y := t*r^3)
          (by simp [torsionXY,h]) (by simp [torsionXY,h,ht])
      simpa [T,h,ShiftedSeeds.torsion] using hT'
  obtain ⟨nG,hnG,hnG'⟩ := scan_encodes hG (show i+1 ≤ 34 by omega)
  obtain ⟨jT,hjT,hjT'⟩ := scan_encodes hT (show j ≤ order-1 by omega)
  have hX : X[i]? = some nG := by simpa [X,List.getElem?_drop,Nat.add_comm] using hnG
  have hY : Y.length = order := by simp [Y,List.length_scanl]; omega
  have H := get_flatMap_blocks (fun a b => rawY (reduceAdd p a b)) X Y hX hjT
  rw [hY] at H
  exact ⟨rawY (reduceAdd p nG jT),by simpa [he] using H,
    rawY_encodes (reduceAdd_encodes hnG' hjT')⟩

#print axioms table_entry_ordinate

private theorem affineOrdinate_neg {F : Type*} [Field F] {k : F}
    (P : (shortCurve 0 k).Point) :
    affineOrdinate (-P) = (affineOrdinate P).map Neg.neg := by
  cases P
  · rfl
  · rw [Point.neg_some]
    simp [affineOrdinate,shortCurve,WeierstrassCurve.Affine.negY]

theorem torsion_seed_order {F : Type*} [Field F] [DecidableEq F] {q : F} {order : ℕ}
    (ho : order = 2 ∨ order = 3) (g : ShiftedSeeds order q)
    (h₂ : (2 : F) ≠ 0) (hk : seedCoefficient order q ≠ 0) : order • g.torsion = 0 := by
  rcases ho with rfl | rfl
  · rw [two_nsmul]
    apply Point.add_self_of_Y_eq
    simp [torsionXY,shortCurve,WeierstrassCurve.Affine.negY]
  · let m := seedParameter 3 q*q^3
    have hP : (shortCurve 0 (seedCoefficient 3 q)).Nonsingular 0 m := by
      simpa [torsionXY,m] using g.torsionSmooth
    have hd : 2*m ≠ 0 := by
      apply mul_ne_zero h₂
      intro hz
      have he := hP.1
      rw [WeierstrassCurve.Affine.equation_iff] at he
      exact hk (by simpa [hz,shortCurve] using he.symm)
    let T := Point.some 0 m hP
    have ht : g.torsion = T := by
      simp [ShiftedSeeds.torsion,T,torsionXY,m]
    have hN : m ≠ (shortCurve 0 (seedCoefficient 3 q)).negY 0 m := by
      simp [shortCurve,WeierstrassCurve.Affine.negY]
      intro e
      exact hd (by linear_combination e)
    have hadd : T + T = -T := by
      dsimp only [T]
      rw [Point.add_self_of_Y_ne hN,Point.neg_some]
      simp only [Point.some.injEq,short_slope_tangent hd,addX_short,addY_short]
      simp [shortCurve,WeierstrassCurve.Affine.negY]
    rw [ht,show (3 : ℕ) • T = 2 • T + T from succ_nsmul T 2,two_nsmul,hadd,neg_add_cancel]

/-- Every selected affine ordinate of a nonzero signed word is the ordinate
of the indicated residue-field point sum. -/
theorem shiftedY_ordinate {p order : ℕ} [Fact p.Prime] {r kmod : ℤ} {ys : Array ℤ}
    (ho : order = 2 ∨ order = 3) (g : ShiftedSeeds order (r : ZMod p))
    (h₂ : (2 : ZMod p) ≠ 0) (hk : seedCoefficient order (r : ZMod p) ≠ 0)
    (hrow : ordinateTable order p r = some (kmod,ys))
    {n : ℤ} {j : ℕ} (hn : n ≠ 0) (hb : n.natAbs ≤ 34) (hj : j < order)
    (hY : shiftedY order p ys (n,j) ≠ -1) :
    affineOrdinate (n • g.generator + j • g.torsion) =
      some (shiftedY order p ys (n,j) : ZMod p) := by
  have ho' : 0 < order := by omega
  have hna : n.natAbs - 1 + 1 = n.natAbs := by omega
  have hi : n.natAbs-1 < 34 := by omega
  by_cases hn' : 0 < n
  · obtain ⟨v,hv,hv'⟩ := table_entry_ordinate ho' g hrow hi hj
    have he : shiftedY order p ys (n,j) = v := by simp [shiftedY,hn',hv]
    rw [he] at hY ⊢
    rw [← Int.natAbs_of_nonneg (le_of_lt hn'),natCast_zsmul]
    rw [hna] at hv'
    exact (hv'.resolve_left (fun h => hY h.1)).2
  · let d := (order-j)%order
    have hd : d < order := Nat.mod_lt _ ho'
    obtain ⟨v,hv,hv'⟩ := table_entry_ordinate ho' g hrow hi hd
    have he : shiftedY order p ys (n,j) = if v = -1 then -1 else (-v) % (p : ℤ) := by
      simp [shiftedY,hn',d,hv]
    have hvn : v ≠ -1 := fun hz => hY (by simp [he,hz])
    rw [he,if_neg hvn,ZMod.intCast_mod,Int.cast_neg]
    have hv'' := (hv'.resolve_left (fun h => hvn h.1)).2
    rw [hna] at hv''
    have ht := torsion_seed_order ho g h₂ hk
    have hJ : j • g.torsion = -(d • g.torsion) := by
      apply eq_neg_of_add_eq_zero_left
      rw [← add_nsmul]
      by_cases hjz : j = 0
      · simp [d,hjz]
      · have hJd : j+d = order := by
          dsimp [d]
          rw [Nat.mod_eq_of_lt (by omega)]
          omega
        rwa [hJd]
    have hnval : n = -(n.natAbs : ℤ) := by omega
    have hneg : n • g.generator + j • g.torsion =
        -(n.natAbs • g.generator + d • g.torsion) := by
      have hm := congrArg (fun z : ℤ => z • g.generator) hnval
      rw [neg_zsmul,natCast_zsmul] at hm
      rw [hm,hJ,neg_add_rev,add_comm]
    rw [hneg,affineOrdinate_neg,hv'']
    rfl

#print axioms shiftedY_ordinate

end EffectiveHeights.RankOne.Sieve
