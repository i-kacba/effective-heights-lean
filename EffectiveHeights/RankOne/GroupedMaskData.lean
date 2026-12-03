import EffectiveHeights.RankOne.MaskArrayLookup

namespace EffectiveHeights.RankOne.Sieve

open Lean Elab Term in
elab "mask_buckets% " order:num col:num : term => do
  let src := System.FilePath.mk (← getFileName)
  let path := src.parent.getD "." / s!"mask-buckets-{order.getNat}-{col.getNat}.txt"
  let lines := (← IO.FS.readFile path).splitOn "\n"
  let mut entries : List Bucket := []
  for line in lines do
    if line.isEmpty then continue
    let n::j::b::idx := line.splitOn " " | throwError "expected mark, mask and positions"
    let some n := n.toInt? | throwError "invalid signed index"
    let some j := j.toNat? | throwError "invalid offset"
    let some b := b.toNat? | throwError "invalid mask"
    let positions ← idx.mapM fun i =>
      match i.toNat? with
      | some v => pure v
      | none => throwError "invalid position"
    entries := ((n,j),b,positions) :: entries
  return toExpr entries.reverse

open Lean Elab Term in
elab "grouped_coords% " order:num stage:num : term => do
  let src := System.FilePath.mk (← getFileName)
  let path := src.parent.getD "." / s!"coords-{order.getNat}.txt"
  let lines := (← IO.FS.readFile path).splitOn "\n"
  let some line := lines[stage.getNat]? | throwError "invalid stage"
  let _::digits := line.splitOn " " | throwError "expected prime and coordinates"
  let mut rows : Array Ordinates := #[]
  for d in digits do
    if d == "-" || d == "0" then
      rows := rows.push none
    else
      let some d := d.toNat? | throwError "invalid coordinate code"
      let k := (d % 128 : ℤ)-1
      let ys := (List.range (34*order.getNat)).map fun i =>
        (((d >>> (7*(i+1))) % 128 : ℕ) : ℤ)-1
      rows := rows.push (some (k,ys.toArray))
  return toExpr rows

/-- The ordinate data and saved mask are both checked by exact arithmetic.
Missing stored masks impose no condition. -/
def checkGroupedRow (order : ℕ) (stage : PackedStage) (r : ℕ)
    (coords : Ordinates) (x y z : List Bucket) : Bool :=
  match stage.2[r]?.join with
  | none => true
  | some bits =>
    coords == ordinateTable order stage.1 r && groupedMaskIndexed order stage.1 coords x y z == bits

theorem checkGroupedRow_sound {order : ℕ} {stage : PackedStage} {r : ℕ}
    {coords : Ordinates} {x y z : List Bucket}
    (hp : 0 < stage.1) (hinv : inverseCheck stage.1 = true)
    (hx : BucketsCover ((cases order).map Prod.fst) x)
    (hy : BucketsCover ((cases order).map (fun key => key.2.1)) y)
    (hz : BucketsCover ((cases order).map (fun key => key.2.2)) z)
    (h : checkGroupedRow order stage r coords x y z = true) :
    directMaskRowMatches order stage r = true := by
  cases hrow : stage.2[r]?.join with
  | none => simp [directMaskRowMatches,hrow]
  | some bits =>
    simp only [checkGroupedRow,hrow,Bool.and_eq_true,beq_iff_eq] at h
    obtain ⟨hcoords,hbits⟩ := h
    simp only [directMaskRowMatches,hrow,beq_iff_eq,← hcoords]
    rw [← groupedMask_eq order stage.1 coords x y z hx hy hz,
      ← groupedMaskFast_eq order stage.1 coords x y z hp hinv,
      ← groupedMaskIndexed_eq order stage.1 coords x y z hp,hbits]

def sieveStage (order i : ℕ) : PackedStage :=
  (if order = 2 then packedTwo else packedThree)[i]?.getD (0,#[])

def StageMaskChecked (order : ℕ) (stage : PackedStage) : Prop :=
  ∀ r b, stage.2[r]?.join = some b → directMaskRowMatches order stage r = true

theorem stageMaskChecked_of_rows {order p : ℕ} {stage : PackedStage}
    (hsize : stage.2.size = p)
    (hrows : ∀ r : Fin p, directMaskRowMatches order stage r.val = true) :
    StageMaskChecked order stage := by
  intro r b hrow
  apply hrows ⟨r,?_⟩
  by_contra! h
  have hn : stage.2[r]? = none := Array.getElem?_eq_none (by omega)
  simp [hn] at hrow

end EffectiveHeights.RankOne.Sieve
