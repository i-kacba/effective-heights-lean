import Mathlib.Algebra.Field.Rat
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Specialization of cleared polynomial identities in affine curve charts.
The statements take the nonvanishing denominators as hypotheses. They apply
to the Mordell chart and the short Weierstrass chart with a linear term. -/

namespace EffectiveHeights.ClearedReduction

structure Fraction where
  num : ℤ
  den : ℤ

def Fraction.val {F : Type*} [Field F] (r : Fraction) : F :=
  (r.num : F) / (r.den : F)

def Fraction.add (a b : Fraction) : Fraction :=
  ⟨a.num*b.den+b.num*a.den,a.den*b.den⟩

def Fraction.mul (a b : Fraction) : Fraction :=
  ⟨a.num*b.num,a.den*b.den⟩

def Fraction.neg (a : Fraction) : Fraction := ⟨-a.num,a.den⟩

inductive Formula (ι : Type*)
  | var (i : ι)
  | integer (z : ℤ)
  | add (a b : Formula ι)
  | mul (a b : Formula ι)
  | neg (a : Formula ι)

instance {ι : Type*} : Add (Formula ι) := ⟨Formula.add⟩
instance {ι : Type*} : Mul (Formula ι) := ⟨Formula.mul⟩
instance {ι : Type*} : Neg (Formula ι) := ⟨Formula.neg⟩
instance {ι : Type*} : Sub (Formula ι) := ⟨fun a b => a + -b⟩
instance {ι : Type*} : OfNat (Formula ι) n := ⟨Formula.integer n⟩

def Formula.clear {ι : Type*} (f : ι → Fraction) : Formula ι → Fraction
  | .var i => f i
  | .integer z => ⟨z,1⟩
  | .add a b => (a.clear f).add (b.clear f)
  | .mul a b => (a.clear f).mul (b.clear f)
  | .neg a => (a.clear f).neg

def Formula.eval {ι F : Type*} [Ring F] (f : ι → F) : Formula ι → F
  | .var i => f i
  | .integer z => z
  | .add a b => a.eval f+b.eval f
  | .mul a b => a.eval f*b.eval f
  | .neg a => -a.eval f

@[simp] theorem eval_add {ι F : Type*} [Ring F] (f : ι → F) (a b : Formula ι) :
    (a+b).eval f = a.eval f+b.eval f := rfl
@[simp] theorem eval_mul {ι F : Type*} [Ring F] (f : ι → F) (a b : Formula ι) :
    (a*b).eval f = a.eval f*b.eval f := rfl
@[simp] theorem eval_sub {ι F : Type*} [Ring F] (f : ι → F) (a b : Formula ι) :
    (a-b).eval f = a.eval f-b.eval f := by rw [sub_eq_add_neg]; rfl

@[simp] theorem eval_var {ι F : Type*} [Ring F] (f : ι → F) (i : ι) :
    (Formula.var i).eval f = f i := rfl
@[simp] theorem eval_ofNat {ι F : Type*} [Ring F] (f : ι → F) (n : ℕ) [n.AtLeastTwo] :
    (ofNat(n) : Formula ι).eval f = (ofNat(n) : F) := by
  change (((n : ℤ) : F)) = (n : F)
  simp

private theorem cleared_den_ne {ι F : Type*} [Field F] (r : ι → Fraction)
    (h : ∀ i, ((r i).den : F) ≠ 0) (e : Formula ι) : ((e.clear r).den : F) ≠ 0 := by
  induction e with
  | var => exact h _
  | integer => simp [Formula.clear]
  | add _ _ h₁ h₂ =>
    simpa [Formula.clear,Fraction.add,Int.cast_mul] using mul_ne_zero h₁ h₂
  | mul _ _ h₁ h₂ =>
    simpa [Formula.clear,Fraction.mul,Int.cast_mul] using mul_ne_zero h₁ h₂
  | neg _ ih => exact ih

private theorem val_add {F : Type*} [Field F] (a b : Fraction)
    (ha : (a.den : F) ≠ 0) (hb : (b.den : F) ≠ 0) :
    (a.add b).val = (a.val : F)+b.val := by
  simp only [Fraction.add,Fraction.val,Int.cast_add,Int.cast_mul]
  field_simp

private theorem val_mul {F : Type*} [Field F] (a b : Fraction) :
    (a.mul b).val = (a.val : F)*b.val := by
  simp only [Fraction.mul,Fraction.val,Int.cast_mul]
  exact mul_div_mul_comm ..

/-- A rational value and its residue represented by a fraction whose
denominator is nonzero in the residue field. -/
def HasResidue {F : Type*} [Field F] (x : ℚ) (u : F) : Prop :=
  ∃ r : Fraction, (r.val : ℚ) = x ∧ (r.den : F) ≠ 0 ∧ (r.val : F) = u

namespace HasResidue

private theorem rat_den_ne {F : Type*} [Field F] {r : Fraction}
    (h : (r.den : F) ≠ 0) : (r.den : ℚ) ≠ 0 := by
  intro he
  have hh : r.den = 0 := by exact_mod_cast he
  exact h (by simp [hh])

theorem rational_ne_zero {F : Type*} [Field F] {x : ℚ} {u : F}
    (h : HasResidue x u) (hu : u ≠ 0) : x ≠ 0 := by
  obtain ⟨r,rfl,hd,rfl⟩ := h
  intro hz
  change (r.num : ℚ)/(r.den : ℚ) = 0 at hz
  have hn := (div_eq_zero_iff.mp hz).resolve_right (rat_den_ne hd)
  have hn' : r.num = 0 := by exact_mod_cast hn
  exact hu (by simp [Fraction.val,hn'])

theorem plus {F : Type*} [Field F] {x y : ℚ} {u v : F}
    (hx : HasResidue x u) (hy : HasResidue y v) : HasResidue (x+y) (u+v) := by
  obtain ⟨a,rfl,ha,rfl⟩ := hx
  obtain ⟨b,rfl,hb,rfl⟩ := hy
  exact ⟨a.add b,val_add _ _ (rat_den_ne ha) (rat_den_ne hb),
    by simpa [Fraction.add] using mul_ne_zero ha hb,val_add _ _ ha hb⟩

theorem times {F : Type*} [Field F] {x y : ℚ} {u v : F}
    (hx : HasResidue x u) (hy : HasResidue y v) : HasResidue (x*y) (u*v) := by
  obtain ⟨a,rfl,ha,rfl⟩ := hx
  obtain ⟨b,rfl,hb,rfl⟩ := hy
  exact ⟨a.mul b,val_mul _ _,by simpa [Fraction.mul] using mul_ne_zero ha hb,val_mul _ _⟩

theorem negative {F : Type*} [Field F] {x : ℚ} {u : F}
    (hx : HasResidue x u) : HasResidue (-x) (-u) := by
  obtain ⟨a,rfl,ha,rfl⟩ := hx
  exact ⟨a.neg,by simp [Fraction.neg,Fraction.val,neg_div],ha,
    by simp [Fraction.neg,Fraction.val,neg_div]⟩

theorem minus {F : Type*} [Field F] {x y : ℚ} {u v : F}
    (hx : HasResidue x u) (hy : HasResidue y v) : HasResidue (x-y) (u-v) := by
  simpa only [sub_eq_add_neg] using hx.plus hy.negative

theorem quotient {F : Type*} [Field F] {x y : ℚ} {u v : F}
    (hx : HasResidue x u) (hy : HasResidue y v) (hv : v ≠ 0) : HasResidue (x/y) (u/v) := by
  obtain ⟨b,rfl,hb,rfl⟩ := hy
  have hn : (b.num : F) ≠ 0 := (div_ne_zero_iff.mp hv).1
  have hi : HasResidue ((b.val : ℚ)⁻¹) ((b.val : F)⁻¹) :=
    ⟨⟨b.den,b.num⟩,by simp [Fraction.val],hn,by simp [Fraction.val]⟩
  simpa only [div_eq_mul_inv] using hx.times hi

end HasResidue

/-- A regular secant chart specializes together with its output coordinates
when the two abscissae are distinct in the residue field. -/
theorem secant_affine_residues {F : Type*} [Field F]
    {x₁ y₁ x₂ y₂ : ℚ} {u₁ v₁ u₂ v₂ : F}
    (hx₁ : HasResidue x₁ u₁) (hy₁ : HasResidue y₁ v₁)
    (hx₂ : HasResidue x₂ u₂) (hy₂ : HasResidue y₂ v₂)
    (hx : u₂-u₁ ≠ 0) :
    let s := (y₂-y₁)/(x₂-x₁)
    let t := (v₂-v₁)/(u₂-u₁)
    let x := s*s-x₁-x₂
    let u := t*t-u₁-u₂
    HasResidue x u ∧ HasResidue (s*(x₁-x)-y₁) (t*(u₁-u)-v₁) := by
  have hs := (hy₂.minus hy₁).quotient (hx₂.minus hx₁) hx
  have hu := ((hs.times hs).minus hx₁).minus hx₂
  exact ⟨hu,(hs.times (hx₁.minus hu)).minus hy₁⟩

/-- A regular tangent chart on a short Weierstrass model specializes when
the ordinate doubled is nonzero in the residue field. -/
theorem tangent_affine_residues {F : Type*} [Field F]
    {x y a₄ : ℚ} {u v b₄ : F}
    (hx : HasResidue x u) (hy : HasResidue y v) (ha : HasResidue a₄ b₄)
    (hv : 2*v ≠ 0) :
    let s := (3*x*x+a₄)/(2*y)
    let t := (3*u*u+b₄)/(2*v)
    let X := s*s-2*x
    let U := t*t-2*u
    HasResidue X U ∧ HasResidue (s*(x-X)-y) (t*(u-U)-v) := by
  have h₂ : HasResidue (2 : ℚ) (2 : F) := ⟨⟨2,1⟩,by norm_num [Fraction.val],
    by simp,by simp [Fraction.val]⟩
  have h₃ : HasResidue (3 : ℚ) (3 : F) := ⟨⟨3,1⟩,by norm_num [Fraction.val],
    by simp,by simp [Fraction.val]⟩
  have hs := (((h₃.times hx).times hx).plus ha).quotient (h₂.times hy) hv
  have hu := (hs.times hs).minus (h₂.times hx)
  exact ⟨hu,(hs.times (hx.minus hu)).minus hy⟩

/-- Distinct affine lifts of the same regular affine residue use a secant
over ℚ and the tangent in the residue field. The alternate slope denominator
is the sum of the two ordinates. -/
theorem secant_at_coincident_residues {F : Type*} [Field F]
    {x₁ y₁ x₂ y₂ a₄ a₆ : ℚ} {u v b₄ : F}
    (he₁ : y₁^2 = x₁^3+a₄*x₁+a₆) (he₂ : y₂^2 = x₂^3+a₄*x₂+a₆)
    (hx : x₂ ≠ x₁) (hx₁ : HasResidue x₁ u) (hx₂ : HasResidue x₂ u)
    (hy₁ : HasResidue y₁ v) (hy₂ : HasResidue y₂ v) (ha : HasResidue a₄ b₄)
    (hv : 2*v ≠ 0) :
    let s := (y₂-y₁)/(x₂-x₁)
    let t := (3*u*u+b₄)/(2*v)
    let X := s*s-x₁-x₂
    let U := t*t-2*u
    HasResidue X U ∧ HasResidue (s*(x₁-X)-y₁) (t*(u-U)-v) := by
  have hden : HasResidue (y₂+y₁) (2*v) := by simpa [two_mul] using hy₂.plus hy₁
  have hnum : HasResidue (x₂*x₂+x₁*x₂+x₁*x₁+a₄) (3*u*u+b₄) := by
    convert (((hx₂.times hx₂).plus (hx₁.times hx₂)).plus (hx₁.times hx₁)).plus ha using 1
    ring
  have hSlope : (y₂-y₁)/(x₂-x₁) = (x₂*x₂+x₁*x₂+x₁*x₁+a₄)/(y₂+y₁) := by
    apply (div_eq_div_iff (sub_ne_zero.mpr hx) (hden.rational_ne_zero hv)).mpr
    calc
      (y₂-y₁)*(y₂+y₁) = y₂^2-y₁^2 := by ring
      _ = (x₂*x₂+x₁*x₂+x₁*x₁+a₄)*(x₂-x₁) := by rw [he₂,he₁]; ring
  let t := (3*u*u+b₄)/(2*v)
  have hs : HasResidue ((y₂-y₁)/(x₂-x₁)) t := by
    rw [hSlope]
    exact hnum.quotient hden hv
  have hu := ((hs.times hs).minus hx₁).minus hx₂
  rw [show t*t-u-u = t*t-2*u by ring] at hu
  exact ⟨hu,(hs.times (hx₁.minus hu)).minus hy₁⟩

private theorem eval_clear {ι F : Type*} [Field F] (r : ι → Fraction)
    (hF : ∀ i, ((r i).den : F) ≠ 0) (e : Formula ι) :
    (e.clear r).val = e.eval (fun i => (r i).val : ι → F) := by
  induction e with
  | var => rfl
  | integer => simp [Formula.clear,Formula.eval,Fraction.val]
  | add a b ha hb =>
    change ((a.clear r).add (b.clear r)).val = _
    rw [val_add _ _ (cleared_den_ne r hF a) (cleared_den_ne r hF b),ha,hb]
    rfl
  | mul a b ha hb =>
    change ((a.clear r).mul (b.clear r)).val = _
    rw [val_mul,ha,hb]
    rfl
  | neg a ha =>
    change ((a.clear r).neg).val = -a.eval _
    rw [← ha]
    simp [Fraction.neg,Fraction.val,neg_div]

/-- A rational polynomial relation survives in any target field in which
each supplied fraction denominator is nonzero. -/
theorem specialize_zero {ι F : Type*} [Field F] (r : ι → Fraction)
    (hF : ∀ i, ((r i).den : F) ≠ 0) (e : Formula ι)
    (hz : e.eval (fun i => (r i).val : ι → ℚ) = 0) :
    e.eval (fun i => (r i).val : ι → F) = 0 := by
  have hRat (i : ι) : ((r i).den : ℚ) ≠ 0 := by
    intro he
    have hh : (r i).den = 0 := by exact_mod_cast he
    exact hF i (by simp [hh])
  have hfrac : ((e.clear r).val : ℚ) = 0 := (eval_clear r hRat e).trans hz
  have hnum : (e.clear r).num = 0 := by
    change ((e.clear r).num : ℚ) / (e.clear r).den = 0 at hfrac
    have h := (div_eq_zero_iff.mp hfrac).resolve_right (cleared_den_ne r hRat e)
    exact_mod_cast h
  rw [← eval_clear r hF e]
  simp [Fraction.val,hnum]

/-- Transfer a polynomial identity, with the same denominator hypotheses on
both sides. -/
theorem specialize_eq {ι F : Type*} [Field F] (r : ι → Fraction)
    (hF : ∀ i, ((r i).den : F) ≠ 0) (a b : Formula ι)
    (h : a.eval (fun i => (r i).val : ι → ℚ) = b.eval (fun i => (r i).val : ι → ℚ)) :
    a.eval (fun i => (r i).val : ι → F) = b.eval (fun i => (r i).val : ι → F) := by
  apply sub_eq_zero.mp
  rw [← eval_sub]
  exact specialize_zero r hF (a-b) (by simp [h])

private def markEquation : Formula (Fin 4) :=
  have y₀ := Formula.var 0
  have y₁ := Formula.var 1
  have y₂ := Formula.var 2
  y₀*y₁+y₀*y₂+y₁*y₂+Formula.var 3

theorem packet_specializes {F : Type*} [Field F] (r : Fin 4 → Fraction)
    (hF : ∀ i, ((r i).den : F) ≠ 0)
    (h : let y : Fin 4 → ℚ := fun i => (r i).val
      y 0*y 1+y 0*y 2+y 1*y 2+y 3 = 0) :
    let y : Fin 4 → F := fun i => (r i).val
    y 0*y 1+y 0*y 2+y 1*y 2+y 3 = 0 := by
  exact specialize_zero r hF markEquation h

/-- The integer ordinate test used by the sieve. The supplied residues can
come from any point specialization that preserves the four fractions. -/
theorem packet_residues {p : ℕ} [Fact p.Prime] (r : Fin 4 → Fraction)
    (hF : ∀ i, ((r i).den : ZMod p) ≠ 0) (a : Fin 4 → ℤ)
    (ha : ∀ i, (a i : ZMod p) = (r i).val)
    (h : let y : Fin 4 → ℚ := fun i => (r i).val
      y 0*y 1+y 0*y 2+y 1*y 2+y 3 = 0) :
    (a 0*a 1+a 0*a 2+a 1*a 2+a 3) % (p : ℤ) = 0 := by
  have hr := packet_specializes (F := ZMod p) r hF h
  dsimp only at hr
  have he : ((a 0*a 1+a 0*a 2+a 1*a 2+a 3 : ℤ) : ZMod p) = 0 := by
    simpa only [Int.cast_add,Int.cast_mul,ha] using hr
  exact Int.dvd_iff_emod_eq_zero.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp he)

/-- The point-level input needed by a residue ordinate lookup. A row marked
as a pole imposes no condition, since the sieve retains that case. -/
def SelectedOrdinatesSpecialize (p : ℕ) [Fact p.Prime] (y : Fin 3 → ℚ)
    (row : Fin 3 → Option ℤ) : Prop :=
  (∀ i, (row i).isSome) →
    ∀ i a, row i = some a →
      HasResidue (y i) (a : ZMod p)

def retains (p : ℕ) (k : ℤ) (row : Fin 3 → Option ℤ) : Prop :=
  match row 0,row 1,row 2 with
  | some a,some b,some c => (a*b+a*c+b*c+k) % (p : ℤ) = 0
  | _,_,_ => True

theorem retains_of_specialization {p : ℕ} [Fact p.Prime] (k : Fraction) (kmod : ℤ)
    (hk : (k.den : ZMod p) ≠ 0) (hkm : (k.val : ZMod p) = (kmod : ZMod p))
    (y : Fin 3 → ℚ) (row : Fin 3 → Option ℤ) (hrow : SelectedOrdinatesSpecialize p y row)
    (htrace : y 0*y 1+y 0*y 2+y 1*y 2+k.val = 0) :
    retains p kmod row := by
  unfold retains
  rcases h0 : row 0 with _ | a <;> rcases h1 : row 1 with _ | b <;>
    rcases h2 : row 2 with _ | c <;> try trivial
  have hfull (i : Fin 3) : (row i).isSome := by fin_cases i <;> simp [h0,h1,h2]
  obtain ⟨r₀,e₀,d₀,m₀⟩ := hrow hfull 0 a h0
  obtain ⟨r₁,e₁,d₁,m₁⟩ := hrow hfull 1 b h1
  obtain ⟨r₂,e₂,d₂,m₂⟩ := hrow hfull 2 c h2
  exact packet_residues ![r₀,r₁,r₂,k]
    (by intro i; fin_cases i <;> assumption)
    ![a,b,c,kmod] (by
      intro i
      fin_cases i
      · exact m₀.symm
      · exact m₁.symm
      · exact m₂.symm
      · exact hkm.symm)
    (by
      change (r₀.val : ℚ)*r₁.val+r₀.val*r₂.val+r₁.val*r₂.val+k.val = 0
      rwa [e₀,e₁,e₂])

/-- A cleared secant step. The entries are x₁, y₁, x₂, y₂, slope, x₃, y₃.
The three equations specialize without choosing a slope branch in the target. -/
theorem secant_graph_specializes {F : Type*} [Field F] (r : Fin 7 → Fraction)
    (hF : ∀ i, ((r i).den : F) ≠ 0)
    (h : let a : Fin 7 → ℚ := fun i => (r i).val
      a 4*(a 2-a 0) = a 3-a 1 ∧ a 5 = a 4*a 4-a 0-a 2 ∧
        a 6 = a 4*(a 0-a 5)-a 1) :
    let a : Fin 7 → F := fun i => (r i).val
    a 4*(a 2-a 0) = a 3-a 1 ∧ a 5 = a 4*a 4-a 0-a 2 ∧
      a 6 = a 4*(a 0-a 5)-a 1 := by
  let v : Fin 7 → Formula (Fin 7) := Formula.var
  refine ⟨?_,?_,?_⟩
  · simpa [v] using (specialize_eq r hF (v 4*(v 2-v 0)) (v 3-v 1) (by simpa [v] using h.1))
  · simpa [v] using (specialize_eq r hF (v 5) (v 4*v 4-v 0-v 2) (by simpa [v] using h.2.1))
  · simpa [v] using (specialize_eq r hF (v 6) (v 4*(v 0-v 5)-v 1) (by simpa [v] using h.2.2))

/-- Cleared tangent equations on y² = x³ + a₄ x + a₆. The entries are
x, y, a₄, slope, x₂, y₂. -/
theorem tangent_graph_specializes {F : Type*} [Field F] (r : Fin 6 → Fraction)
    (hF : ∀ i, ((r i).den : F) ≠ 0)
    (h : let a : Fin 6 → ℚ := fun i => (r i).val
      2*a 1*a 3 = 3*a 0*a 0+a 2 ∧ a 4 = a 3*a 3-2*a 0 ∧
        a 5 = a 3*(a 0-a 4)-a 1) :
    let a : Fin 6 → F := fun i => (r i).val
    2*a 1*a 3 = 3*a 0*a 0+a 2 ∧ a 4 = a 3*a 3-2*a 0 ∧
      a 5 = a 3*(a 0-a 4)-a 1 := by
  let v : Fin 6 → Formula (Fin 6) := Formula.var
  refine ⟨?_,?_,?_⟩
  · simpa [v] using (specialize_eq r hF (2*v 1*v 3) (3*v 0*v 0+v 2) (by simpa [v] using h.1))
  · simpa [v] using (specialize_eq r hF (v 4) (v 3*v 3-2*v 0) (by simpa [v] using h.2.1))
  · simpa [v] using (specialize_eq r hF (v 5) (v 3*(v 0-v 4)-v 1) (by simpa [v] using h.2.2))

#print axioms secant_at_coincident_residues
#print axioms secant_affine_residues
#print axioms tangent_affine_residues
#print axioms specialize_eq
#print axioms packet_specializes
#print axioms packet_residues
#print axioms retains_of_specialization
#print axioms secant_graph_specializes
#print axioms tangent_graph_specializes

end EffectiveHeights.ClearedReduction
