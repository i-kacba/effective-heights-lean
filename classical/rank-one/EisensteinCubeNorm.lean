module

public import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.Ring.Rat
import Mathlib.NumberTheory.NumberField.Cyclotomic.PID
import Mathlib.NumberTheory.NumberField.Cyclotomic.Three
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Euler's cube norm calculation in the Eisenstein integers. -/

namespace EffectiveHeights.RankOne

open NumberField

noncomputable section

local notation "EisField" => CyclotomicField 3 ℚ
local notation "R" => 𝓞 EisField
local instance : IsCyclotomicExtension {3} ℚ EisField := by
  let : NeZero ((3 : ℕ) : ℚ) := ⟨by norm_num⟩
  exact CyclotomicField.isCyclotomicExtension (n := 3) (K := ℚ)

local instance : IsCyclotomicExtension {3 ^ 1} ℚ EisField := by
  simpa only [pow_one] using (inferInstance : IsCyclotomicExtension {3} ℚ EisField)

private theorem hζ : IsPrimitiveRoot (IsCyclotomicExtension.zeta 3 ℚ EisField) (3 ^ 1) :=
  IsCyclotomicExtension.zeta_spec 3 ℚ EisField

local instance : NumberField EisField := IsCyclotomicExtension.numberField {3} ℚ EisField
local instance : IsPrincipalIdealRing R := IsCyclotomicExtension.Rat.three_pid EisField

private abbrev eta : R := hζ.toInteger
private abbrev delta : R := 2*eta+1

private theorem eta_sq : eta^2 = -eta-1 := by
  have h : IsPrimitiveRoot eta 3 := hζ.toInteger_isPrimitiveRoot
  have hc := h.pow_eq_one
  have hn := sub_ne_zero.mpr (h.ne_one (by decide))
  have he : (eta-1)*(eta^2+eta+1) = 0 := by linear_combination hc
  have H := (mul_eq_zero.mp he).resolve_left hn
  linear_combination H

private theorem delta_sq : delta^2 = -3 := by
  dsimp [delta]
  linear_combination 4*eta_sq

private def eb : Module.Basis (Fin 2) ℤ R :=
  hζ.integralPowerBasisOfPrimePow.basis.reindex (finCongr (by
    rw [IsPrimitiveRoot.integralPowerBasisOfPrimePow_dim]
    decide))

private theorem eb_zero : eb 0 = 1 := by
  simp [eb]

private theorem eb_one : eb 1 = eta := by
  simp [eb]

private def coords (a b : ℤ) : R := (a : R)+(b : R)*eta

private theorem coords_basis (a b : ℤ) : coords a b = a • eb 0 + b • eb 1 := by
  rw [eb_zero, eb_one]
  simp [coords, zsmul_eq_mul]

private theorem coords_exists (z : R) : ∃ a b : ℤ, z = coords a b := by
  refine ⟨eb.repr z 0, eb.repr z 1, ?_⟩
  rw [coords_basis]
  simpa only [Fin.sum_univ_two] using (eb.sum_repr z).symm

private theorem coords_inj {a b c d : ℤ} (h : coords a b = coords c d) : a = c ∧ b = d := by
  simp only [coords_basis, ← eb.repr.injective.eq_iff, map_add, map_smul,
    Module.Basis.repr_self, Finsupp.smul_single, smul_eq_mul, mul_one] at h
  exact ⟨by simpa using congrArg (fun x : Fin 2 →₀ ℤ => x 0) h,
    by simpa using congrArg (fun x : Fin 2 →₀ ℤ => x 1) h⟩

private theorem eta_coords (a b : ℤ) : eta*coords a b = coords (-b) (a-b) := by
  unfold coords
  push_cast
  linear_combination (b : R)*eta_sq

private theorem eta_sq_coords (a b : ℤ) : eta^2*coords a b = coords (b-a) (-a) := by
  rw [pow_two, mul_assoc, eta_coords, eta_coords]
  congr 1 <;> ring

private theorem neg_coords (a b : ℤ) : -coords a b = coords (-a) (-b) := by
  simp [coords]
  ring

private theorem delta_coords (u v : ℤ) : (u : R)+(v : R)*delta = coords (u+v) (2*v) := by
  simp [coords, delta]
  ring

private theorem coords_even (a b : ℤ) (hb : b % 2 = 0) :
    ∃ e f : ℤ, coords a b = (e : R)+(f : R)*delta := by
  refine ⟨a-b/2,b/2,?_⟩
  rw [delta_coords]
  congr 1 <;> omega

private theorem cube_root_sqrt_basis (z : R) :
    ∃ e f : ℤ, z^3 = ((e : R)+(f : R)*delta)^3 := by
  have hη : eta^3 = 1 := hζ.toInteger_cube_eq_one
  obtain ⟨a,b,rfl⟩ := coords_exists z
  by_cases hb : b%2=0
  · obtain ⟨e,f,he⟩ := coords_even a b hb
    exact ⟨e,f,by rw [he]⟩
  by_cases ha : a%2=0
  · obtain ⟨e,f,he⟩ := coords_even (b-a) (-a) (by omega)
    rw [← eta_sq_coords] at he
    exact ⟨e,f,by rw [← he, mul_pow, ← pow_mul, mul_comm 2, pow_mul, hη, one_pow, one_mul]⟩
  · obtain ⟨e,f,he⟩ := coords_even (-b) (a-b) (by omega)
    rw [← eta_coords] at he
    exact ⟨e,f,by rw [← he, mul_pow, hη, one_mul]⟩

private theorem delta_cube (e f : ℤ) : ((e : R)+(f : R)*delta)^3 =
    ((e*(e^2-9*f^2) : ℤ) : R)+((3*f*(e^2-f^2) : ℤ) : R)*delta := by
  push_cast
  linear_combination ((3 : R)*e*f^2+f^3*delta)*delta_sq

private theorem norm_factors_coprime (u v : ℤ) (h : IsCoprime u v)
    (h₂ : (u+v)%2=1) (h₃ : ¬ (3 : ℤ) ∣ u) :
    IsCoprime ((u : R)+(v : R)*delta) ((u : R)-(v : R)*delta) := by
  let A : R := (u : R)+(v : R)*delta
  let B : R := (u : R)-(v : R)*delta
  change IsCoprime A B
  have hA₂ : IsCoprime A (2 : R) := by
    let n := (u+v)/2
    have H : ((u+v : ℤ) : R) = (2 : R)*n+1 := by
      exact_mod_cast (show u+v=2*n+1 by dsimp [n]; omega)
    push_cast at H
    refine ⟨1,-((n : R)+(v : R)*eta),?_⟩
    dsimp [A,delta]
    linear_combination H
  have hAδ : IsCoprime A delta := by
    obtain ⟨a,b,hab⟩ := (Int.prime_three.coprime_iff_not_dvd.mpr h₃).symm
    have H : (a : R)*u+(b : R)*3=1 := by exact_mod_cast hab
    refine ⟨a,-(a : R)*v-(b : R)*delta,?_⟩
    dsimp [A]
    linear_combination H - (b : R)*delta_sq
  have hA : A ≠ 0 := by
    intro H
    dsimp [A] at H
    rw [delta_coords, show (0 : R) = coords 0 0 by simp [coords]] at H
    have := (coords_inj H).1
    omega
  apply isCoprime_of_irreducible_dvd (fun H => hA H.1)
  intro p hp hpa hpb
  have hnp₂ (hp₂ : p ∣ (2 : R)) : False := hp.not_isUnit (hA₂.isUnit_of_dvd' hpa hp₂)
  have hnpδ (hpδ : p ∣ delta) : False := hp.not_isUnit (hAδ.isUnit_of_dvd' hpa hpδ)
  have hpu : p ∣ (u : R) := by
    have H := dvd_add hpa hpb
    rw [show A+B = 2*u by dsimp [A,B]; ring] at H
    exact (hp.prime.dvd_mul.mp H).resolve_left hnp₂
  have hpv : p ∣ (v : R) := by
    have H := dvd_sub hpa hpb
    rw [show A-B = 2*(v*delta) by dsimp [A,B]; ring] at H
    exact (hp.prime.dvd_mul.mp ((hp.prime.dvd_mul.mp H).resolve_left hnp₂)).resolve_right hnpδ
  exact hp.not_isUnit ((h.map (Int.castRingHom R)).isUnit_of_dvd' hpu hpv)

/-- A primitive cube norm, of odd norm and prime to the ramified factor, is
an actual cube in `ℤ[√-3]`. The proof uses the PID of Eisenstein integers. -/
public theorem eisenstein_cube_norm {u v w : ℤ} (h : u^2+3*v^2=w^3)
    (hc : IsCoprime u v) (h₂ : (u+v)%2=1) (h₃ : ¬ (3 : ℤ) ∣ u) :
    ∃ e f : ℤ, u=e*(e^2-9*f^2) ∧ v=3*f*(e^2-f^2) := by
  have H : ((u : R)+(v : R)*delta)*((u : R)-(v : R)*delta) = (w : R)^3 := by
    have h' : (u : R)^2+3*(v : R)^2=(w : R)^3 := by exact_mod_cast h
    linear_combination h' - (v : R)^2*delta_sq
  obtain ⟨z,unit,he⟩ := exists_associated_pow_of_mul_eq_pow'
    (norm_factors_coprime u v hc h₂ h₃) H
  obtain ⟨e,f,hz⟩ := cube_root_sqrt_basis z
  let U := e*(e^2-9*f^2)
  let V := 3*f*(e^2-f^2)
  have he' : (↑unit : R)*coords (U+V) (2*V) = coords (u+v) (2*v) := by
    rw [← delta_coords, ← delta_coords, ← delta_cube, ← hz, mul_comm]
    exact he
  have hu := IsCyclotomicExtension.Rat.Three.Units.mem
    (show IsPrimitiveRoot (IsCyclotomicExtension.zeta 3 ℚ EisField) 3 from hζ) unit
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hu
  rcases hu with hu | hu | hu | hu | hu | hu
  · rw [hu, Units.val_one, one_mul] at he'
    rcases coords_inj he' with ⟨hU,hV⟩
    exact ⟨e,f,by change u=U; omega,by change v=V; omega⟩
  · rw [hu, Units.val_neg, Units.val_one, neg_one_mul, neg_coords] at he'
    rcases coords_inj he' with ⟨hU,hV⟩
    refine ⟨-e,-f,?_,?_⟩
    · have h : u = -U := by omega
      rw [h]; dsimp [U]; ring
    · have h : v = -V := by omega
      rw [h]; dsimp [V]; ring
  · rw [hu] at he'
    change eta*coords (U+V) (2*V) = _ at he'
    rw [eta_coords] at he'
    have := (coords_inj he').1
    omega
  · rw [hu] at he'
    change (-eta)*coords (U+V) (2*V) = _ at he'
    rw [neg_mul, eta_coords, neg_coords] at he'
    have := (coords_inj he').1
    omega
  · rw [hu] at he'
    change eta^2*coords (U+V) (2*V) = _ at he'
    rw [eta_sq_coords] at he'
    rcases coords_inj he' with ⟨hU,hV⟩
    omega
  · rw [hu] at he'
    change (-(eta^2))*coords (U+V) (2*V) = _ at he'
    rw [neg_mul, eta_sq_coords, neg_coords] at he'
    rcases coords_inj he' with ⟨hU,hV⟩
    omega

#print axioms eisenstein_cube_norm

end
end EffectiveHeights.RankOne
