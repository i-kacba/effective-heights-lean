module

public import EffectiveHeights.SquaresRankTwo.Sieve

@[expose] public section

namespace EffectiveHeights.Squares22

def squareTest (p : ℕ) (rt : Array (Option ℕ)) (x : ℤ) : Bool :=
  rt[modN x p]!.isSome

/-- The unit-centre shortcuts also filter the raw charts, with the centre
allowed to range over every square residue. -/
def residueCharts (p : ℕ) (rt : Array (Option ℕ)) : List Chart :=
  ((List.range p).filter (fun m => rt[m]!.isSome)).flatMap fun (m : ℕ) =>
    let steps := (List.range p).filter fun (f : ℕ) =>
      squareTest p rt ((m : ℤ)+f) && squareTest p rt ((m : ℤ)-f)
    steps.flatMap fun (d : ℕ) => steps.filterMap fun (s : ℕ) =>
      if (m != 0 || d != 0 || s != 0) && nineSquares p rt m d s then some (m,d,s) else none

def squareScale (p u : ℕ) (cfg : Chart) : Chart :=
  let (m,d,s) := cfg
  (u^2*m % p,u^2*d % p,u^2*s % p)

def normalizedChartCheck (p : ℕ) : Bool :=
  let rt := roots p
  let charts := families p rt
  let units := (List.range p).filter fun u => Nat.gcd u p == 1
  (residueCharts p rt).all fun raw =>
    charts.any fun cfg => units.any fun u => squareScale p u cfg == raw

def rootTableCheck (p : ℕ) : Bool :=
  let rt := roots p
  (List.range p).all fun x => rt[x*x%p]!.isSome

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
theorem checked19 : (rootTableCheck 19 && normalizedChartCheck 19) = true := by
  decide +kernel

/-- The sole norm-four stage has smooth middles on both axes. -/
theorem charts19_smooth {cfg : Chart} (h : cfg ∈ families 19) :
    singularIndex 19 cfg = none ∧ swapSteps cfg ∈ families 19 := by
  have check : (families 19).all (fun c =>
      (singularIndex 19 c).isNone && (families 19).contains (swapSteps c)) = true := by
    decide +kernel
  simpa using List.all_eq_true.mp check cfg h

end EffectiveHeights.Squares22
