import EffectiveHeights.SquaresRankTwo.Sieve

namespace EffectiveHeights.Squares22

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem run4_empty : run 4 smallStages = [] := by decide +kernel

theorem cover4 {q q' : Profile} (hq : q ∈ profiles 4) (hq' : q' ∈ profiles 4) :
    ∃ p ∈ smallStages, ∀ cfg ∈ families p, ¬ (Allowed 4 p cfg q = true ∧
      Allowed 4 p (swapSteps cfg) q' = true) :=
  cover_of_run_empty run4_empty hq hq'


end EffectiveHeights.Squares22
