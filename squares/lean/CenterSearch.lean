import Mathlib.Data.Nat.Sqrt

namespace Squares22

def noStepPair (values : List ℕ) : Bool :=
  if values.length < 4 then true else
    values.all fun d => values.all fun s =>
      !(s > 0 && s < d && d != 2*s && values.contains (d+s) && values.contains (d-s))

/-- Both members of each divisor pair, stopping at the square root. -/
def hypotenuses (e : ℕ) : List ℕ :=
  (List.range' 1 e.sqrt).flatMap fun k => if e % k == 0 then [k,e/k] else []

/-- Search the circle from the upper left. Increasing `v` increases the
squared norm, and decreasing `u` decreases it. Each step shrinks `u-v`. -/
def gapSearch (k h : ℕ) : ℕ → ℕ → ℕ → List ℕ
  | 0, _, _ => []
  | fuel+1, u, v =>
    if u ≤ v then []
    else if u^2+v^2 < h then gapSearch k h fuel u (v+1)
    else
      let rest := gapSearch k h fuel (u-1) v
      if u^2+v^2 = h then (4*k^2*u*v*(u^2-v^2)) :: rest else rest

def offsetsAt (e : ℕ) : List ℕ :=
  (hypotenuses e).flatMap fun h => gapSearch (e/h) h (h.sqrt+1) h.sqrt 1

/-- Check the inclusive interval from `start` to `start + length - 1`. -/
def checkCenterChunk (start length : ℕ) : Bool :=
  (List.range' start length).all (fun e => noStepPair (offsetsAt e))

theorem check_center_chunk_append {start left right : ℕ}
    (hleft : checkCenterChunk start left = true)
    (hright : checkCenterChunk (start+left) right = true) :
    checkCenterChunk start (left+right) = true := by
  unfold checkCenterChunk at *
  rw [← List.range'_append_1, List.all_append, hleft, hright]
  rfl

end Squares22
