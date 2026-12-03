import EffectiveHeights.RankOne.InfinityReduction
import Mathlib.Data.ZMod.Basic

/-! Polynomial seeds of the two normalized Mordell families. -/

namespace EffectiveHeights.RankOne.Sieve

open ClearedReduction

def seedParameter {F : Type*} [Ring F] (order : ℕ) (q : F) : F :=
  if order = 2 then q^3 else q*q-1

def seedCoefficient {F : Type*} [Ring F] (order : ℕ) (q : F) : F :=
  let t := seedParameter order q
  t^2*(t+1)^3

def generatorXY {F : Type*} [Ring F] (order : ℕ) (q : F) : F × F :=
  let t := seedParameter order q
  (t*(t+1),t*(t+1)^2)

def torsionXY {F : Type*} [Ring F] (order : ℕ) (q : F) : F × F :=
  let t := seedParameter order q
  if order = 2 then (-q^2*(t+1),0) else (0,t*q^3)

structure ShiftedSeeds {F : Type*} [Field F] (order : ℕ) (q : F) where
  generatorSmooth : (shortCurve 0 (seedCoefficient order q)).Nonsingular
    (generatorXY order q).1 (generatorXY order q).2
  torsionSmooth : (shortCurve 0 (seedCoefficient order q)).Nonsingular
    (torsionXY order q).1 (torsionXY order q).2

def ShiftedSeeds.generator {F : Type*} [Field F] {order : ℕ} {q : F}
    (P : ShiftedSeeds order q) : (shortCurve 0 (seedCoefficient order q)).Point :=
  .some _ _ P.generatorSmooth

def ShiftedSeeds.torsion {F : Type*} [Field F] {order : ℕ} {q : F}
    (P : ShiftedSeeds order q) : (shortCurve 0 (seedCoefficient order q)).Point :=
  .some _ _ P.torsionSmooth

private theorem mordell_smooth {F : Type*} [Field F] {k x y : F}
    (h₂ : (2 : F) ≠ 0) (h₃ : (3 : F) ≠ 0) (hk : k ≠ 0) (he : y^2=x^3+k) :
    (shortCurve 0 k).Nonsingular x y := by
  rw [WeierstrassCurve.Affine.nonsingular_iff']
  refine ⟨?_,?_⟩
  · rw [WeierstrassCurve.Affine.equation_iff]
    simpa [shortCurve] using he
  · simp only [shortCurve,zero_mul,mul_zero,zero_add,add_zero,zero_sub,neg_ne_zero]
    by_cases hz : x = 0
    · right
      apply mul_ne_zero h₂
      intro hy
      exact hk (by simpa [hz,hy] using he.symm)
    · exact Or.inl (mul_ne_zero h₃ (pow_ne_zero _ hz))

def ShiftedSeeds.of_good {F : Type*} [Field F] {order : ℕ} {q : F}
    (ho : order=2 ∨ order=3) (h₂ : (2 : F) ≠ 0) (h₃ : (3 : F) ≠ 0)
    (hk : seedCoefficient order q ≠ 0) : ShiftedSeeds order q where
  generatorSmooth := mordell_smooth h₂ h₃ hk (by simp only [generatorXY,seedCoefficient]; ring)
  torsionSmooth := mordell_smooth h₂ h₃ hk (by
    rcases ho with rfl | rfl <;> simp [torsionXY,seedCoefficient,seedParameter] <;> ring)

theorem seed_residues {F : Type*} [Field F] {q : ℚ} {r : F} {order : ℕ}
    (h : HasResidue q r) (P : ShiftedSeeds order q) (Q : ShiftedSeeds order r) :
    HasResidue (seedCoefficient order q) (seedCoefficient order r) ∧
      AffineResidue P.generator Q.generator ∧ AffineResidue P.torsion Q.torsion := by
  have h₁ : HasResidue (1 : ℚ) (1 : F) := by simpa using residue_int F 1
  have h₀ : HasResidue (0 : ℚ) (0 : F) := by simpa using residue_int F 0
  have hq₂ := h.times h
  have hq₃ := hq₂.times h
  have ht : HasResidue (seedParameter order q) (seedParameter order r) := by
    by_cases h₂ : order = 2
    · simpa [seedParameter,h₂,pow_succ] using hq₃
    · simpa [seedParameter,h₂] using hq₂.minus h₁
  have ht₁ := ht.plus h₁
  refine ⟨?_,⟨?_,?_⟩,?_⟩
  · simpa [seedCoefficient,pow_succ] using (ht.times ht).times ((ht₁.times ht₁).times ht₁)
  · exact ht.times ht₁
  · simpa [generatorXY,pow_two] using ht.times (ht₁.times ht₁)
  · change HasResidue (torsionXY order q).1 (torsionXY order r).1 ∧
      HasResidue (torsionXY order q).2 (torsionXY order r).2
    by_cases h₂ : order = 2
    · exact ⟨by simpa [torsionXY,h₂,pow_two] using hq₂.negative.times ht₁,
        by simpa [torsionXY,h₂] using h₀⟩
    · exact ⟨by simpa [torsionXY,h₂] using h₀,
        by simpa [torsionXY,h₂,pow_succ] using ht.times hq₃⟩

#print axioms seed_residues

end EffectiveHeights.RankOne.Sieve
