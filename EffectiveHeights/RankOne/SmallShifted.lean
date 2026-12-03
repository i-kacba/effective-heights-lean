import EffectiveHeights.RankOne.PureFactors
import Mathlib.Tactic.LinearCombination

/-! Exact certificates for shifted Heron packets of index at most six. -/

namespace EffectiveHeights.RankOne.SmallShifted

open PureFactors (certifiedRows checkFactor noRoot_of_check)
open PureFactors.Identity (Expr checkZero checkZero_sound)

abbrev Word := ℤ × ℤ × ℤ
abbrev Offsets := ℕ × ℕ × ℕ
abbrev Ordinate := List ℤ × List ℤ × List ℤ
abbrev Factor := ℕ × ℕ × List ℤ

structure Certificate where
  word : Word
  offsets : Offsets
  scalar : ℤ
  denominator : List ℤ
  cancellation : List ℤ
  roots : List (ℤ × ℕ)
  factors : List Factor
  deriving Lean.ToExpr

def poly := Expr.coefficients
def indeterminate := poly [0,1]
def one := poly [1]

def power (f : Expr) : ℕ → Expr
  | 0 => one
  | n+1 => f * power f n

def product (ps : List Expr) : Expr := ps.foldr (·*·) one

def parameter (order : ℕ) : Expr :=
  if order == 2 then power indeterminate 3 else power indeterminate 2 - one

def coefficient (order : ℕ) : Expr :=
  power (parameter order) 2 * power (parameter order + one) 3

def allowed (order : ℕ) (r : ℤ) : Bool :=
  if order == 2 then r == -1 || r == 0 || r == 2
  else r == -3 || r == -1 || r == 0 || r == 1 || r == 3

def slot (order : ℕ) (n : ℤ) (j : ℕ) : ℕ :=
  (if n < 0 then (n+6).toNat else (n+5).toNat) * order + j

def ordinateAt (order : ℕ) (table : Array Ordinate) (n : ℤ) (j : ℕ) : Ordinate :=
  table[slot order n j]?.getD ([],[],[])

def ordinateValue (entry : Ordinate) (q : ℚ) : ℚ :=
  (poly entry.1).eval q / (poly entry.2.1).eval q

def evaluateDenominator (entry : Ordinate) (q : ℚ) : ℚ := (poly entry.2.1).eval q

def factorProduct (cert : Certificate) : Expr :=
  product (cert.roots.map (fun (r,m) => power (indeterminate-poly [r]) m)) *
    product (cert.factors.map (fun (_,m,cs) => power (poly cs) m))

def rawTrace (order : ℕ) (table : Array Ordinate) (w : Word) (o : Offsets) : Expr × Expr :=
  let (a,b,c) := w
  let (j₁,j₂,j₃) := o
  let (A,DA,_) := ordinateAt order table a j₁
  let (B,DB,_) := ordinateAt order table b j₂
  let (C,DC,_) := ordinateAt order table c j₃
  let Q := coefficient order * poly DA * poly DB * poly DC
  (Q + poly A*poly B*poly DC + poly A*poly C*poly DB + poly B*poly C*poly DA, Q)

def check (order : ℕ) (table : Array Ordinate) (cert : Certificate) : Bool :=
  let (P,Q) := rawTrace order table cert.word cert.offsets
  (cert.scalar != 0) && cert.roots.all (fun r => allowed order r.1) &&
    cert.factors.all (fun f => checkFactor (f.1,f.2.2)) &&
    checkZero (P - poly [cert.scalar] * factorProduct cert * poly cert.cancellation) &&
    checkZero (Q - poly cert.denominator * poly cert.cancellation)

def smallWords : List Word := certifiedRows.flatten.filter fun (a,b,c) =>
  max a.natAbs (max b.natAbs c.natAbs) ≤ 6

def offsetChoices (order : ℕ) : List Offsets :=
  (List.range order).flatMap fun i => (List.range order).flatMap fun j =>
    (List.range order).filterMap fun k => if (i,j,k) = (0,0,0) then none else some (i,j,k)

def expectedCases (order start count : ℕ) : List (Word × Offsets) :=
  ((smallWords.drop start).take count).flatMap fun w => (offsetChoices order).map (w,·)

def checkChunk (order start count : ℕ) (table : Array Ordinate) (cases : List Certificate) : Bool :=
  cases.map (fun c => (c.word,c.offsets)) == expectedCases order start count &&
    cases.all (check order table)

open Lean Elab Term in
private def readIntFields (file : String) : TermElabM (List (List (List Int))) := do
  let path := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (path.parent.getD "." / file)
  let lines := (contents.splitOn "\n").filter (!·.isEmpty)
  lines.mapM fun line => (line.splitOn "|").mapM fun field =>
    (field.splitOn " ").filterMapM fun text => do
      if text.isEmpty then return none
      let some i := text.toInt? | throwError "expected integral certificate coefficient"
      return some i

open Lean Elab Term in
elab "smallTable% " file:str : term => do
  let fields ← readIntFields file.getString
  let rows ← fields.mapM fun fields => do
    let [a,b,c] := fields | throwError "invalid shifted ordinate row"
    return (a,b,c)
  return toExpr (rows.toArray : Array Ordinate)

open Lean Elab Term in
elab "smallChunk% " file:str : term => do
  let rec parseRoots : List Int → TermElabM (List (Int × Nat))
    | [] => pure []
    | r::m::ls => return (r,m.toNat) :: (← parseRoots ls)
    | _ => throwError "invalid linear root list"
  let fields ← readIntFields file.getString
  let rows ← fields.mapM fun fields => do
    let [a,b,c]::[i,j,k]::[s]::den::cancel::rootFields::factorFields := fields
      | throwError "invalid shifted trace row"
    let roots ← parseRoots rootFields
    let factors ← factorFields.mapM fun fields => do
      let p::m::cs := fields | throwError "invalid nonlinear factor"
      return (p.toNat,m.toNat,cs)
    return (⟨(a,b,c),(i.toNat,j.toNat,k.toNat),s,den,cancel,roots,factors⟩ : Certificate)
  let groups := (List.range ((rows.length+7)/8)).map fun i => (rows.drop (8*i)).take 8
  return toExpr groups.toArray

set_option maxRecDepth 65536 in
def tableTwo : Array Ordinate := smallTable% "small-ordinates-2.txt"

set_option maxRecDepth 65536 in
def tableThree : Array Ordinate := smallTable% "small-ordinates-3.txt"

def table (order : ℕ) : Array Ordinate := if order = 2 then tableTwo else tableThree

@[simp] theorem eval_add (q : ℚ) (a b : Expr) : (a+b).eval q = a.eval q+b.eval q := rfl
@[simp] theorem eval_mul (q : ℚ) (a b : Expr) : (a*b).eval q = a.eval q*b.eval q := rfl
@[simp] theorem eval_sub (q : ℚ) (a b : Expr) : (a-b).eval q = a.eval q-b.eval q := by
  rw [sub_eq_add_neg]
  rfl

@[simp] theorem eval_poly (q : ℚ) (cs : List ℤ) :
    (poly cs).eval q = PureFactors.evalRat q cs := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    change (c : ℚ)+q*(poly cs).eval q = (c : ℚ)+q*PureFactors.evalRat q cs
    rw [ih]

@[simp] theorem eval_one (q : ℚ) : one.eval q = 1 := by simp [one,PureFactors.evalRat]
@[simp] theorem eval_variable (q : ℚ) : indeterminate.eval q = q := by simp [indeterminate,PureFactors.evalRat]
@[simp] theorem eval_constant (q : ℚ) (c : ℤ) : (poly [c]).eval q = c := by simp [PureFactors.evalRat]

@[simp] theorem eval_power (q : ℚ) (a : Expr) (n : ℕ) : (power a n).eval q = (a.eval q)^n := by
  induction n with
  | zero => simp [power]
  | succ n ih => simp [power,ih,pow_succ']

theorem eval_product_ne (q : ℚ) (ps : List Expr) (h : ∀ a ∈ ps, a.eval q ≠ 0) :
    (product ps).eval q ≠ 0 := by
  induction ps with
  | nil => simp [product]
  | cons a ps ih =>
    exact mul_ne_zero (h a List.mem_cons_self) (ih (fun a ha => h a (List.mem_cons_of_mem _ ha)))

def parameterValue (order : ℕ) (q : ℚ) : ℚ := if order == 2 then q^3 else q^2-1

theorem eval_coefficient (order : ℕ) (q : ℚ) :
    (coefficient order).eval q = (parameterValue order q)^2 * (parameterValue order q+1)^3 := by
  by_cases h : order=2 <;> simp [coefficient,parameter,parameterValue,h]

/-- At a regular parameter, the certified trace is nonzero whenever the three
saved ordinate fractions have nonzero denominators. -/
theorem checked_trace_ne {order : ℕ} {table : Array Ordinate} {cert : Certificate}
    (hcheck : check order table cert = true) (q : ℚ)
    (hregular : ∀ r : ℤ, allowed order r = true → q ≠ r)
    (hk : (coefficient order).eval q ≠ 0)
    (ha : evaluateDenominator (ordinateAt order table cert.word.1 cert.offsets.1) q ≠ 0)
    (hb : evaluateDenominator (ordinateAt order table cert.word.2.1 cert.offsets.2.1) q ≠ 0)
    (hc : evaluateDenominator (ordinateAt order table cert.word.2.2 cert.offsets.2.2) q ≠ 0) :
    let a := ordinateValue (ordinateAt order table cert.word.1 cert.offsets.1) q
    let b := ordinateValue (ordinateAt order table cert.word.2.1 cert.offsets.2.1) q
    let c := ordinateValue (ordinateAt order table cert.word.2.2 cert.offsets.2.2) q
    (coefficient order).eval q+a*b+a*c+b*c ≠ 0 := by
  rcases cert with ⟨⟨a,b,c⟩,⟨i,j,k⟩,s,d,g,rs,fs⟩
  rcases hA : ordinateAt order table a i with ⟨A,DA,GA⟩
  rcases hB : ordinateAt order table b j with ⟨B,DB,GB⟩
  rcases hC : ordinateAt order table c k with ⟨C,DC,GC⟩
  simp only [check,rawTrace,hA,hB,hC,Bool.and_eq_true,bne_iff_ne] at hcheck
  obtain ⟨⟨⟨⟨hs,hrs⟩,hfs⟩,hp⟩,hd⟩ := hcheck
  have hn := checkZero_sound hp q
  have hD := checkZero_sound hd q
  simp only [eval_sub, sub_eq_zero,eval_mul,eval_add] at hn hD
  have hprod :
      (factorProduct ⟨(a,b,c),(i,j,k),s,d,g,rs,fs⟩).eval q ≠ 0 := by
    unfold factorProduct
    rw [eval_mul]
    apply mul_ne_zero <;> apply eval_product_ne
    · intro p hp
      obtain ⟨⟨r,m⟩,hr,rfl⟩ := List.mem_map.mp hp
      rw [eval_power,eval_sub,eval_variable,eval_constant]
      exact pow_ne_zero m (sub_ne_zero.mpr (hregular _ (List.all_eq_true.mp hrs _ hr)))
    · intro p hp
      obtain ⟨⟨p,m,f⟩,hf,rfl⟩ := List.mem_map.mp hp
      rw [eval_power,eval_poly]
      exact pow_ne_zero m (noRoot_of_check (List.all_eq_true.mp hfs _ hf) q)
  simp only [hA,hB,hC,evaluateDenominator] at ha hb hc
  have hcancel : (poly g).eval q ≠ 0 :=
    (mul_ne_zero_iff.mp (hD ▸ mul_ne_zero (mul_ne_zero (mul_ne_zero hk ha) hb) hc)).2
  have hNum : ((coefficient order).eval q * (poly DA).eval q * (poly DB).eval q * (poly DC).eval q +
        (poly A).eval q*(poly B).eval q*(poly DC).eval q +
        (poly A).eval q*(poly C).eval q*(poly DB).eval q +
        (poly B).eval q*(poly C).eval q*(poly DA).eval q) ≠ 0 := by
    rw [hn,eval_constant]
    exact mul_ne_zero (mul_ne_zero (by exact_mod_cast hs) hprod) hcancel
  simp only [hA,hB,hC,ordinateValue]
  intro hz
  apply hNum
  field_simp [ha,hb,hc] at hz
  linear_combination hz

/-- A checked chunk covers exactly its prescribed words and nonzero offset
patterns. Consequently any prescribed case has a checked certificate. -/
theorem checked_case_of_mem {order start count : ℕ} {table : Array Ordinate}
    {cases : List Certificate} (h : checkChunk order start count table cases = true)
    {w : Word} {o : Offsets} (hm : (w,o) ∈ expectedCases order start count) :
    ∃ c ∈ cases, c.word = w ∧ c.offsets = o ∧ check order table c = true := by
  simp only [checkChunk,Bool.and_eq_true,beq_iff_eq] at h
  rw [← h.1] at hm
  obtain ⟨c,hc,he⟩ := List.mem_map.mp hm
  exact ⟨c,hc,congrArg Prod.fst he,congrArg Prod.snd he,List.all_eq_true.mp h.2 _ hc⟩

theorem checkChunk_batches {order start count : ℕ} {tab : Array Ordinate}
    {data : Array (List Certificate)} {n : ℕ}
    (hlen : data.size = n)
    (hkeys : data.toList.flatten.map (fun c => (c.word,c.offsets)) =
      expectedCases order start count)
    (hrows : ∀ i : Fin n, (data[i.val]?.getD []).all (check order tab) = true) :
    checkChunk order start count tab data.toList.flatten = true := by
  simp only [checkChunk, Bool.and_eq_true,beq_iff_eq]
  refine ⟨hkeys,List.all_eq_true.mpr ?_⟩
  intro c hc
  obtain ⟨l,hl,hcl⟩ := List.mem_flatten.mp hc
  obtain ⟨i,hi,he⟩ := List.mem_iff_getElem.mp hl
  have hi' : i < n := by simpa [hlen] using hi
  have he' : data[i]?.getD [] = l := by
    rw [Array.getElem?_eq_getElem (by simpa using hi), Option.getD_some]
    exact he
  exact List.all_eq_true.mp (hrows ⟨i,hi'⟩) c (he'.symm ▸ hcl)

#print axioms checked_trace_ne
#print axioms checked_case_of_mem

end EffectiveHeights.RankOne.SmallShifted
