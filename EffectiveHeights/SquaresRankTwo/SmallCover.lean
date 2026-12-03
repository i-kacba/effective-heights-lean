module

public import EffectiveHeights.SquaresRankTwo.Sieve
import all EffectiveHeights.SquaresRankTwo.Sieve
import all Init.Data.Range.Basic

public section

namespace EffectiveHeights.Squares22

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem run4_empty : run 4 smallStages = [] := by decide +kernel

theorem cover4 {q q' : Profile} (hq : q ∈ profiles 4) (hq' : q' ∈ profiles 4) :
    ∃ p ∈ smallStages, ∀ cfg ∈ families p, ¬ (Allowed 4 p cfg q = true ∧
      Allowed 4 p (swapSteps cfg) q' = true) :=
  cover_of_run_empty run4_empty hq hq'

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem run4_empty_at19 : run 4 [19] = [] := by decide +kernel

theorem cover4_at19 {q q' : Profile} (hq : q ∈ profiles 4) (hq' : q' ∈ profiles 4)
    {cfg : Chart} (hcfg : cfg ∈ families 19) :
    ¬ (Allowed 4 19 cfg q = true ∧ Allowed 4 19 (swapSteps cfg) q' = true) := by
  obtain ⟨p,hp,h⟩ := cover_of_run_empty run4_empty_at19 hq hq'
  have ep : p = 19 := List.mem_singleton.mp hp
  subst p
  exact h cfg hcfg

end EffectiveHeights.Squares22
