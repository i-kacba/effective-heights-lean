module

public import CongruentHeight
public import AbscissaSum
import QuarticLimit

public section

namespace EffectiveHeights.Squares22

/-- The first strict log-sum drop gives the strict upper estimate for
any height satisfying the ordinary doubling-limit identity. -/
theorem IsDoublingHeight.lt_log_abscissaSum {d : ℚ} (hd : d ≠ 0)
    {h : (congruentCurve d).Point → ℝ} (hh : IsDoublingHeight h)
    (P : (congruentCurve d).Point) (ha : (normalizedAbscissa P).1 ≠ 0)
    (hb : (normalizedAbscissa P).2 ≠ 0) :
    h P < Real.log (abscissaSum P)/2 := by
  exact doubling_limit_lt_log_sum abscissaSize_pos abscissaSize_le_sum
    (fun Q => (abscissaSum_double hd Q).1) ((abscissaSum_double hd P).2 ha hb)
    (hh.tendsto_normalized hd P)

end EffectiveHeights.Squares22

#print axioms EffectiveHeights.Squares22.IsDoublingHeight.lt_log_abscissaSum
