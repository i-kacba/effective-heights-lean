module

public import Mathlib.NumberTheory.Zsqrtd.QuadraticReciprocity
public import Mathlib.RingTheory.PrincipalIdealDomain

public section

namespace EffectiveHeights.Squares22

theorem gaussianFactorization : UniqueFactorizationMonoid GaussianInt := inferInstance

theorem gaussian_prime_iff {p : ℕ} (hp : p.Prime) : Prime (p : GaussianInt) ↔ p % 4 = 3 := by
  let _ : Fact p.Prime := ⟨hp⟩
  exact GaussianInt.prime_iff_mod_four_eq_three_of_nat_prime p

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.gaussianFactorization
#print axioms EffectiveHeights.Squares22.gaussian_prime_iff
