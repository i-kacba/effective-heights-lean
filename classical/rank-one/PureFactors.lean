import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Projective rational-root certificates for the exact factors of all
184 certified pure words with distinct absolute indices. -/

namespace EffectiveHeights.RankOne.PureFactors

def evalRat (x : ℚ) : List ℤ → ℚ
  | [] => 0
  | c::cs => (c : ℚ) + x * evalRat x cs

private def homogeneous {R : Type*} [Ring R] (u v : R) : List ℤ → R
  | [] => 0
  | c::cs => (c : R) * v^cs.length + u * homogeneous u v cs

private theorem map_homogeneous {R S : Type*} [Ring R] [Ring S] (f : R →+* S) (u v : R)
    (cs : List ℤ) :
    f (homogeneous u v cs) = homogeneous (f u) (f v) cs := by
  induction cs with
  | nil => simp [homogeneous]
  | cons c cs ih => simp [homogeneous,ih]

private theorem homogeneous_eval (u v : ℚ) (hv : v ≠ 0) (c : ℤ) (cs : List ℤ) :
    homogeneous u v (c::cs) = v^cs.length * evalRat (u/v) (c::cs) := by
  induction cs generalizing c with
  | nil => simp [homogeneous,evalRat]
  | cons b tail ih =>
    change (c : ℚ)*v^(b::tail).length + u*homogeneous u v (b::tail) =
      v^(b::tail).length*((c : ℚ)+(u/v)*evalRat (u/v) (b::tail))
    rw [ih b]
    simp only [List.length_cons, pow_succ]
    field_simp

/-- A projective root test over a residue field excludes rational roots.
Using homogeneous coordinates also checks roots whose denominator vanishes
at the tested prime. -/
private theorem no_rational_root_of_test {p : ℕ} (hp : 1 < p) (c : ℤ) (cs : List ℤ)
    (test : ∀ u v : ZMod p, u ≠ 0 ∨ v ≠ 0 → homogeneous u v (c::cs) ≠ 0)
    (q : ℚ) : evalRat q (c::cs) ≠ 0 := by
  intro h
  have hd : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_nz
  have hz : homogeneous (q.num : ℤ) (q.den : ℤ) (c::cs) = 0 := by
    have H := map_homogeneous (Int.castRingHom ℚ) q.num (q.den : ℤ) (c::cs)
    simp only [Int.coe_castRingHom, Int.cast_natCast, homogeneous_eval _ _ hd,
      Rat.num_div_den, h, mul_zero] at H
    exact_mod_cast H
  have hnonzero : (q.num : ZMod p) ≠ 0 ∨ (q.den : ZMod p) ≠ 0 := by
    by_contra! hz'
    have hnum := (ZMod.intCast_zmod_eq_zero_iff_dvd q.num p).mp hz'.1
    have hden := (ZMod.natCast_eq_zero_iff q.den p).mp hz'.2
    have h := Nat.dvd_gcd (Int.natCast_dvd.mp hnum) hden
    have ha : p ∣ 1 := q.reduced.gcd_eq_one ▸ h
    exact (Nat.ne_of_gt hp) (Nat.dvd_one.mp ha)
  apply test _ _ hnonzero
  simpa only [hz,map_zero,Int.coe_castRingHom,Int.cast_natCast] using
    (map_homogeneous (Int.castRingHom (ZMod p)) q.num (q.den : ℤ) (c::cs)).symm

abbrev Word := ℤ × ℤ × ℤ
abbrev Factor := ℕ × List ℤ
abbrev Row := Word × List ℤ × List Factor

/- This elaborator only loads integers. Every root test below is a kernel
computation on the loaded coefficient lists. -/
open Lean Elab Term in
elab "pureRows%" : term => do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / "pure-factors.txt")
  let parse (field : String) : TermElabM (List Int) :=
    field.splitOn " " |>.filterMapM fun s => do
      if s.isEmpty then return none
      let some i := s.toInt? | throwError "expected integral pure certificate coefficient"
      return some i
  let mut batches : Array (List Row) := #[]
  let mut batch : List Row := []
  for line in contents.splitOn "\n" do
    if line.isEmpty then continue
    let wordField :: rootField :: factorFields := line.splitOn "|"
      | throwError "expected word, roots, and factor fields"
    let [a,b,c] ← parse wordField | throwError "expected three signed indices"
    let roots ← parse rootField
    let factors ← factorFields.mapM fun field => do
      let p :: cs ← parse field | throwError "expected a test prime and a polynomial"
      unless 1 < p do throwError "invalid test modulus"
      return (p.toNat,cs)
    batch := ((a,b,c),roots,factors) :: batch
    if batch.length = 8 then
      batches := batches.push batch.reverse
      batch := []
  unless batch.isEmpty do throwError "incomplete pure word batch"
  return toExpr batches

open Lean Elab Term in
elab "wordRows%" : term <= expected => do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / "words.data")
  let term ← ofExcept (Parser.runParserCategory (← getEnv) (Name.mkSimple "term") contents)
  elabTerm term expected

set_option maxRecDepth 65536 in
def rows : Array (List Row) := pureRows%
set_option maxRecDepth 8192 in
def certifiedRows : List (List Word) := wordRows%
def pureWords : List Word := certifiedRows.flatten.filter fun (a,b,c) =>
  a.natAbs != b.natAbs && a.natAbs != c.natAbs && b.natAbs != c.natAbs

private def evalCoeffs {R : Type*} [Ring R] (u : R) : List ℤ → R
  | [] => 0
  | c::cs => (c : R) + u * evalCoeffs u cs

private theorem evalCoeffs_rat (t : ℚ) (cs : List ℤ) :
    evalCoeffs t cs = evalRat t cs := by
  induction cs <;> simp [evalCoeffs, evalRat, *]

private theorem cast_evalCoeffs {R : Type*} [Ring R] (u : ℤ) (cs : List ℤ) :
    (↑(evalCoeffs u cs) : R) = evalCoeffs (u : R) cs := by
  induction cs with
  | nil => simp [evalCoeffs]
  | cons c cs ih => simp [evalCoeffs, ih]

private theorem homogeneous_finite {F : Type*} [Field F] (u v : F) (hv : v ≠ 0)
    (c : ℤ) (cs : List ℤ) :
    homogeneous u v (c::cs) = v^cs.length * evalCoeffs (u/v) (c::cs) := by
  induction cs generalizing c with
  | nil => simp [homogeneous, evalCoeffs]
  | cons b tail ih =>
    change (c : F)*v^(b::tail).length + u*homogeneous u v (b::tail) =
      v^(b::tail).length*((c : F)+(u/v)*evalCoeffs (u/v) (b::tail))
    rw [ih b]
    simp only [List.length_cons, pow_succ]
    field_simp

private theorem homogeneous_infinity {F : Type*} [Field F] (u : F) (c : ℤ) (cs : List ℤ) :
    homogeneous u 0 (c::cs) = ((c::cs).getLast?.getD 0 : ℤ) * u^cs.length := by
  induction cs generalizing c with
  | nil => simp [homogeneous]
  | cons b tail ih =>
    change (c : F)*0^(b::tail).length + u*homogeneous u 0 (b::tail) =
      ((c::b::tail).getLast?.getD 0 : ℤ) * u^(b::tail).length
    rw [ih b]
    simp [pow_succ]
    ring

def checkFactor (factor : Factor) : Bool :=
  let (p,cs) := factor
  decide p.Prime && (cs.getLast?.getD 0 % p != 0) &&
    (List.range p).all fun u => evalCoeffs (u : ℤ) cs % p != 0

set_option linter.style.haveILetI false in
/-- The projective point at infinity is checked by the leading coefficient.
Other projective points are checked in the chart with second coordinate 1. -/
theorem noRoot_of_check {p : ℕ} {cs : List ℤ} (h : checkFactor (p,cs) = true) (q : ℚ) :
    evalRat q cs ≠ 0 := by
  simp only [checkFactor, Bool.and_eq_true, decide_eq_true_eq, bne_iff_ne] at h
  obtain ⟨⟨hp, hl⟩, ha⟩ := h
  haveI : Fact p.Prime := ⟨hp⟩
  haveI : NeZero p := ⟨hp.ne_zero⟩
  have hc : ((cs.getLast?.getD 0 : ℤ) : ZMod p) ≠ 0 := by
    intro hz
    exact hl (Int.dvd_iff_emod_eq_zero.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hz))
  have he (u : ZMod p) : evalCoeffs u cs ≠ 0 := by
    obtain ⟨a, rfl⟩ := ZMod.natCast_zmod_surjective u
    let r := a % p
    have hr : r ∈ List.range p := List.mem_range.mpr (Nat.mod_lt _ hp.pos)
    rw [← ZMod.natCast_mod a p, ← Int.cast_natCast, ← cast_evalCoeffs]
    intro hz
    have hb := List.all_eq_true.mp ha r hr
    exact (bne_iff_ne.mp hb)
      (Int.dvd_iff_emod_eq_zero.mp ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hz))
  cases cs with
  | nil => simp at hc
  | cons c cs =>
    apply no_rational_root_of_test hp.one_lt
    intro u v huv
    by_cases hv : v = 0
    · subst v
      rw [homogeneous_infinity]
      exact mul_ne_zero hc (pow_ne_zero _ (huv.resolve_right (fun h => h rfl)))
    · rw [homogeneous_finite _ _ hv]
      exact mul_ne_zero (pow_ne_zero _ hv) (he _)

def checkRow (row : Row) : Bool :=
  let (w,roots,factors) := row
  roots.all (fun r => r == 0 || r == 8 || (r == 2 && w == (1,2,3))) &&
    factors.all checkFactor

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem checkedBatch (i : Fin 23) :
    (rows[i.val]?.getD []).all checkRow = true := by
  fin_cases i <;> decide +kernel

def productAt (row : Row) (q : ℚ) : ℚ :=
  (row.2.1.map (fun (r : ℤ) => q-(r : ℚ))).prod *
    (row.2.2.map (fun f => evalRat q f.2)).prod

/-- A zero of the recorded factor product at a regular parameter is the
exceptional word. The polynomial identity identifying this product with the
trace numerator is a separate statement. -/
theorem checkedRow_root {i : Fin 23} {row : Row} (hm : row ∈ rows[i.val]?.getD [])
    {q : ℚ} (h0 : q ≠ 0) (h8 : q ≠ 8) (hz : productAt row q = 0) :
    q = 2 ∧ row.1 = (1,2,3) := by
  have hrow := List.all_eq_true.mp (checkedBatch i) row hm
  obtain ⟨w, rs, fs⟩ := row
  simp only [checkRow, Bool.and_eq_true] at hrow
  have hnonzero :
      ∀ as : List Factor, as.all checkFactor = true →
        (as.map (fun f => evalRat q f.2)).prod ≠ 0 := by
    intro as
    induction as with
    | nil => simp
    | cons f tail ih =>
      intro hall
      rw [List.all_cons, Bool.and_eq_true] at hall
      exact mul_ne_zero (noRoot_of_check hall.1 q) (ih hall.2)
  have hl : (rs.map (fun (r : ℤ) => q-(r : ℚ))).prod = 0 := by
    change (rs.map (fun (r : ℤ) => q-(r : ℚ))).prod * _ = 0 at hz
    exact (mul_eq_zero.mp hz).resolve_right (hnonzero _ hrow.2)
  have hroot :
      ∀ as : List ℤ, (as.map (fun (r : ℤ) => q-(r : ℚ))).prod = 0 → ∃ r ∈ as, q = (r : ℚ) := by
    intro as
    induction as with
    | nil => simp
    | cons a tail ih =>
      intro hzero
      rcases mul_eq_zero.mp hzero with ha | hb
      · exact ⟨a, List.mem_cons_self, sub_eq_zero.mp ha⟩
      · obtain ⟨r, hr, hq⟩ := ih hb
        exact ⟨r, List.mem_cons_of_mem _ hr, hq⟩
  obtain ⟨r,hr,hq⟩ := hroot _ hl
  have hr' := List.all_eq_true.mp hrow.1 r hr
  simp only [Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hr'
  rcases hr' with (rfl | rfl) | ⟨rfl,hw⟩
  · exact (h0 (by simpa using hq)).elim
  · exact (h8 (by simpa using hq)).elim
  · exact ⟨by simpa using hq, hw⟩

#print axioms noRoot_of_check
#print axioms checkedBatch
#print axioms checkedRow_root

/-! Polynomial identity checker. Using a base greater than the coefficient
one-norm makes evaluation injective at zero. The convolution below is in
the proof only. The kernel checks the integer evaluation of the expression. -/

namespace Identity

private def pAdd : List ℤ → List ℤ → List ℤ
  | [], r => r
  | l, [] => l
  | a::l, b::r => (a+b)::pAdd l r

private def pScale (a : ℤ) (l : List ℤ) : List ℤ := l.map (a*·)

private def pMul : List ℤ → List ℤ → List ℤ
  | [], _ => []
  | a::l, r => pAdd (pScale a r) (0::pMul l r)

private def weight : List ℤ → ℕ
  | [] => 0
  | a::l => a.natAbs + weight l

private theorem eval_add {R : Type*} [CommRing R] (x : R) (a b : List ℤ) :
    evalCoeffs x (pAdd a b) = evalCoeffs x a + evalCoeffs x b := by
  induction a generalizing b with
  | nil => simp [pAdd, evalCoeffs]
  | cons c a ih =>
    cases b with
    | nil => simp [pAdd, evalCoeffs]
    | cons d b =>
      simp only [pAdd, evalCoeffs, Int.cast_add, ih]
      ring

private theorem eval_scale {R : Type*} [CommRing R] (x : R) (a : ℤ) (l : List ℤ) :
    evalCoeffs x (pScale a l) = (a : R)*evalCoeffs x l := by
  induction l with
  | nil => simp [pScale, evalCoeffs]
  | cons c l ih =>
    simp only [pScale, List.map_cons, evalCoeffs, Int.cast_mul] at ih ⊢
    rw [ih]
    ring

private theorem eval_mul {R : Type*} [CommRing R] (x : R) (a b : List ℤ) :
    evalCoeffs x (pMul a b) = evalCoeffs x a * evalCoeffs x b := by
  induction a with
  | nil => simp [pMul, evalCoeffs]
  | cons c a ih =>
    simp only [pMul, eval_add, eval_scale, evalCoeffs, Int.cast_zero, zero_add, ih]
    ring

private theorem weight_add (a b : List ℤ) : weight (pAdd a b) ≤ weight a + weight b := by
  induction a generalizing b with
  | nil => simp [pAdd, weight]
  | cons c a ih =>
    cases b with
    | nil => simp [pAdd, weight]
    | cons d b =>
      simp only [pAdd, weight]
      have h := Int.natAbs_add_le c d
      have h' := ih b
      omega

private theorem weight_scale (a : ℤ) (l : List ℤ) :
    weight (pScale a l) = a.natAbs * weight l := by
  induction l with
  | nil => simp [pScale, weight]
  | cons c l ih =>
    simp only [pScale, List.map_cons, weight, Int.natAbs_mul] at ih ⊢
    rw [ih, Nat.mul_add]

private theorem weight_mul (a b : List ℤ) : weight (pMul a b) ≤ weight a * weight b := by
  induction a with
  | nil => simp [pMul, weight]
  | cons c a ih =>
    simp only [pMul, weight, Nat.add_mul]
    refine (weight_add _ _).trans ?_
    simpa [weight_scale, weight] using Nat.add_le_add_left ih (c.natAbs * weight b)

private theorem evaluation_zero {B : ℕ} (a : List ℤ) (hw : weight a < B)
    (hz : evalCoeffs (B : ℤ) a = 0) {R : Type*} [CommRing R] (t : R) :
    evalCoeffs t a = 0 := by
  induction a with
  | nil => rfl
  | cons c a ih =>
    have hd : (B : ℤ) ∣ c := ⟨-evalCoeffs (B : ℤ) a, by
      change c + (B : ℤ) * evalCoeffs (B : ℤ) a = 0 at hz
      linarith⟩
    have hc : c = 0 :=
      Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd (by simp [weight] at hw ⊢; omega)
    simp only [hc, evalCoeffs, Int.cast_zero, zero_add] at hz ⊢
    have hw' : weight a < B := by simp [weight, hc] at hw; exact hw
    have hB : (B : ℤ) ≠ 0 := by omega
    rw [ih hw' ((mul_eq_zero.mp hz).resolve_left hB), mul_zero]

inductive Expr
  | coefficients (cs : List ℤ)
  | add (a b : Expr)
  | mul (a b : Expr)
  | neg (a : Expr)

instance : Add Expr := ⟨Expr.add⟩
instance : Mul Expr := ⟨Expr.mul⟩
instance : Neg Expr := ⟨Expr.neg⟩
instance : Sub Expr := ⟨fun a b => a + -b⟩

def Expr.eval {R : Type*} [Ring R] (t : R) : Expr → R
  | .coefficients cs => evalCoeffs t cs
  | .add a b => a.eval t + b.eval t
  | .mul a b => a.eval t * b.eval t
  | .neg a => -(a.eval t)

def Expr.bound : Expr → ℕ
  | .coefficients cs => weight cs
  | .add a b => a.bound+b.bound
  | .mul a b => a.bound*b.bound
  | .neg a => a.bound

private def Expr.expand : Expr → List ℤ
  | .coefficients cs => cs
  | .add a b => pAdd a.expand b.expand
  | .mul a b => pMul a.expand b.expand
  | .neg a => pScale (-1) a.expand

private theorem Expr.eval_expand {R : Type*} [CommRing R] (t : R) (e : Expr) :
    evalCoeffs t e.expand = e.eval t := by
  induction e <;> simp_all [Expr.expand, Expr.eval, eval_add, eval_mul, eval_scale]

private theorem Expr.weight_expand (e : Expr) : weight e.expand ≤ e.bound := by
  induction e with
  | coefficients => exact le_rfl
  | add a b ha hb => exact (weight_add _ _).trans (Nat.add_le_add ha hb)
  | mul a b ha hb => exact (weight_mul _ _).trans (Nat.mul_le_mul ha hb)
  | neg a ha => simpa [Expr.expand, Expr.bound, weight_scale] using ha

def checkZero (e : Expr) : Bool := e.eval ((e.bound+1 : ℕ) : ℤ) == 0

theorem checkZero_sound {R : Type*} [CommRing R] {e : Expr} (h : checkZero e = true) (t : R) :
    e.eval t = 0 := by
  rw [← Expr.eval_expand]
  apply evaluation_zero e.expand (Nat.lt_succ_of_le e.weight_expand)
  rw [Expr.eval_expand]
  exact beq_iff_eq.mp h

#print axioms checkZero_sound

end Identity

/-! Certificates relating the reduced multiplication fractions and factor lists
to the raw chord-law recurrence. The cancellation polynomial for a fraction
is checked on both its numerator and denominator. -/

namespace Trace

open Identity

abbrev MultipleEntry := List ℤ × List ℤ × List ℤ × List ℤ × List ℤ × List ℤ
abbrev TraceEntry := ℤ × List ℤ × List ℤ

open Lean Elab Term in
private def readFields (file : String) : TermElabM (List (List (List Int))) := do
  let source := System.FilePath.mk (← getFileName)
  let contents ← IO.FS.readFile (source.parent.getD "." / file)
  let lines := (contents.splitOn "\n").filter (!·.isEmpty)
  lines.mapM fun line => (line.splitOn "|").mapM fun field =>
    (field.splitOn " ").filterMapM fun text => do
      if text.isEmpty then return none
      let some i := text.toInt? | throwError "expected integral polynomial coefficient"
      return some i

open Lean Elab Term in
elab "multipleData%" : term => do
  let fields ← readFields "pure-multiples.txt"
  let entries ← fields.mapM fun fields => do
    let [a,b,c,d,qu,qv] := fields | throwError "invalid multiple entry"
    return (a,b,c,d,qu,qv)
  return toExpr (entries.toArray : Array MultipleEntry)

open Lean Elab Term in
elab "traceData%" : term => do
  let fields ← readFields "pure-identities.txt"
  let mut batches : Array (List TraceEntry) := #[]
  let mut batch : List TraceEntry := []
  for fields in fields do
    let [[s],den,quot] := fields | throwError "invalid trace entry"
    batch := (s,den,quot) :: batch
    if batch.length = 8 then
      batches := batches.push batch.reverse
      batch := []
  unless batch.isEmpty do throwError "incomplete trace batch"
  return toExpr batches

set_option maxRecDepth 65536 in
set_option maxHeartbeats 2000000 in
def multipleData : Array MultipleEntry := multipleData%

set_option maxRecDepth 65536 in
def traceData : Array (List TraceEntry) := traceData%

def multiple (n : ℕ) : MultipleEntry :=
  multipleData[n]?.getD ([],[],[],[],[],[])

private def P := Expr.coefficients
private def T := P [0,1]
private def One := P [1]

@[simp] private theorem eval_P {R : Type*} [Ring R] (t : R) (cs : List ℤ) :
    (P cs).eval t = evalCoeffs t cs := rfl
@[simp] private theorem eval_T {R : Type*} [Ring R] (t : R) : T.eval t = t := by
  simp [T,evalCoeffs]
@[simp] private theorem eval_One {R : Type*} [Ring R] (t : R) : One.eval t = 1 := by
  simp [One,evalCoeffs]
@[simp] private theorem eval_add {R : Type*} [Ring R] (t : R) (a b : Expr) :
    (a+b).eval t = a.eval t + b.eval t := rfl
@[simp] private theorem eval_mul {R : Type*} [Ring R] (t : R) (a b : Expr) :
    (a*b).eval t = a.eval t * b.eval t := rfl
@[simp] private theorem eval_sub {R : Type*} [Ring R] (t : R) (a b : Expr) :
    (a-b).eval t = a.eval t - b.eval t := by rw [sub_eq_add_neg]; rfl

def checkMultiplication (n : ℕ) : Bool :=
  let (a,b,c,d,_,_) := multiple n
  let (a',b',c',d',qu,qv) := multiple (n+1)
  let L := if n=0 then P [0,3] else (P c-P d)*P b
  let M := if n=0 then P [2,2] else (P a-P b)*P d
  let xDen := T*M*M*P b
  let xNum := (T+One)*L*L*P b - T*M*M*(P a+P b)
  let yDen := M*P b'
  let yNum := L*(P b'-P a')-yDen
  checkZero (xNum - P qu * P a') && checkZero (xDen - P qu * P b') &&
    checkZero (yNum - P qv * P c') && checkZero (yDen - P qv * P d')

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem checkedMultiplication (n : Fin 16) : checkMultiplication n.val = true := by
  fin_cases n <;> decide +kernel

/-- Rational ratios (x([(n+1)]G)/x(G), y([(n+1)]G)/y(G)), following the
recurrence in PureMultiples. -/
def ratios (t : ℚ) : ℕ → ℚ × ℚ
  | 0 => (1,1)
  | n+1 =>
    let (u,v) := ratios t n
    let s := if n = 0 then 3*t/(2*(t+1)) else (v-1)/(u-1)
    let u' := (t+1)/t*s^2-u-1
    (u',s*(1-u')-1)

private theorem quotient_from_identity {N D N' D' Q : ℚ}
    (hN : N = Q*N') (hD : D = Q*D') (hn : D ≠ 0) : D' ≠ 0 ∧ N'/D' = N/D := by
  rw [hD] at hn
  have hd := (mul_ne_zero_iff.mp hn).2
  refine ⟨hd, ?_⟩
  rw [hN,hD]
  exact (mul_div_mul_left _ _ (mul_ne_zero_iff.mp hn).1).symm

private theorem raw_x_ratio (t L M A B : ℚ) (ht : t ≠ 0) (hM : M ≠ 0) (hB : B ≠ 0) :
    ((t+1)*L*L*B-t*M*M*(A+B))/(t*M*M*B) = (t+1)/t*(L/M)^2-A/B-1 := by
  field_simp
  ring

/-- The two reduced denominators are nonzero and the ordinate tables evaluate
to the normalized chord-law recurrence on its regular domain. -/
theorem evaluate_multiple (t : ℚ) (ht : t ≠ 0) (h1 : t+1 ≠ 0)
    (hvertical : ∀ i, 0 < i → (ratios t i).1 ≠ 1)
    (n : ℕ) (hn : n < 17) :
    let (a,b,c,d,_,_) := multiple n
    let u := evalCoeffs t a
    let v := evalCoeffs t c
    let X := evalCoeffs t b
    let Y := evalCoeffs t d
    X ≠ 0 ∧ Y ≠ 0 ∧ (ratios t n) = (u/X,v/Y) := by
  induction n with
  | zero =>
    change (evalCoeffs t [1] ≠ 0) ∧ (evalCoeffs t [1] ≠ 0) ∧
      (1,1) = (evalCoeffs t [1]/evalCoeffs t [1],evalCoeffs t [1]/evalCoeffs t [1])
    norm_num [evalCoeffs]
  | succ n ih =>
    have H := checkedMultiplication ⟨n,by omega⟩
    rcases en : multiple n with ⟨a,b,c,d,qu,qv⟩
    rcases ep : multiple (n+1) with ⟨ap,bp,cp,dp,qup,qvp⟩
    simp only [en] at ih ⊢
    obtain ⟨hB,hD,hr⟩ := ih (by omega)
    let A := evalCoeffs t a
    let B := evalCoeffs t b
    let C := evalCoeffs t c
    let D := evalCoeffs t d
    let Ap := evalCoeffs t ap
    let Bp := evalCoeffs t bp
    let Cp := evalCoeffs t cp
    let Dp := evalCoeffs t dp
    let L := if n=0 then 3*t else (C-D)*B
    let M := if n=0 then 2*(t+1) else (A-B)*D
    let S := if n=0 then 3*t/(2*(t+1)) else (C/D-1)/(A/B-1)
    have hAB : n ≠ 0 → A-B ≠ 0 := by
      intro hn' hz
      have hv := hvertical n (Nat.pos_of_ne_zero hn')
      rw [hr] at hv
      apply hv
      change A/B = 1
      exact (div_eq_iff hB).mpr (by simpa using sub_eq_zero.mp hz)
    have hM : M ≠ 0 := by
      by_cases h : n = 0
      · exact by simpa [M,h] using h1
      · exact by simpa only [M, if_neg h] using mul_ne_zero (hAB h) hD
    have hS : L/M = S := by
      by_cases h : n=0
      · simp [L,M,S,h]
      · simp only [L,M,S,if_neg h]
        have hB' : B ≠ 0 := hB
        have hD' : D ≠ 0 := hD
        rw [div_sub_one hB', div_sub_one hD', div_div_eq_mul_div, div_mul_eq_mul_div₀,
          ← div_mul_eq_div_div, mul_comm D (A-B)]
    simp only [checkMultiplication, en, ep, Bool.and_eq_true] at H
    obtain ⟨⟨⟨Hax,Hbx⟩,Hay⟩,Hby⟩ := H
    have ea := checkZero_sound Hax t
    have eb := checkZero_sound Hbx t
    have ec := checkZero_sound Hay t
    have ed := checkZero_sound Hby t
    have eL : (if n=0 then P [0,3] else (P c-P d)*P b).eval t = L := by
      split <;> simp_all [L,C,D,B,evalCoeffs] <;> ring
    have eM : (if n=0 then P [2,2] else (P a-P b)*P d).eval t = M := by
      split <;> simp_all [M,A,B,D,evalCoeffs] <;> ring
    simp only [eval_sub,sub_eq_zero,eval_mul,eval_add,eL,eM,eval_T,eval_One,eval_P] at ea eb ec ed
    have ex : (t+1)*L*L*B-t*M*M*(A+B)=evalCoeffs t qup * Ap := ea
    have ey : t*M*M*B=evalCoeffs t qup * Bp := eb
    have ⟨hBp,hx⟩ := quotient_from_identity ex ey
      (mul_ne_zero (mul_ne_zero (mul_ne_zero ht hM) hM) hB)
    have hX : Ap/Bp = (t+1)/t*S^2-A/B-1 := by
      rw [hx, ← hS]
      exact raw_x_ratio t L M A B ht hM hB
    have ez : L*(Bp-Ap)-M*Bp=evalCoeffs t qvp * Cp := ec
    have ew : M*Bp=evalCoeffs t qvp * Dp := ed
    have ⟨hDp,hy⟩ := quotient_from_identity ez ew (mul_ne_zero hM hBp)
    have hY : Cp/Dp = S*(1-Ap/Bp)-1 := by
      rw [hy, ← hS]
      field_simp [hM,hBp] <;> ring
    refine ⟨hBp,hDp,?_⟩
    change (ratios t (n+1)) = (Ap/Bp,Cp/Dp)
    rw [hY,hX]
    simp only [ratios,hr,S,A,B,C,D]

#print axioms checkedMultiplication
#print axioms evaluate_multiple

private def product (a : List Expr) : Expr := a.foldr (·*·) One

private theorem eval_product (t : ℚ) (a : List Expr) :
    (product a).eval t = (a.map (Expr.eval t)).prod := by
  induction a with
  | nil => simp [product]
  | cons p a ih =>
    change (p * product a).eval t = p.eval t * (a.map (Expr.eval t)).prod
    rw [eval_mul, ih]

private def factorExpr (row : Row) : Expr :=
  product (row.2.1.map (fun r => T - P [r])) *
    product (row.2.2.map (fun f => P f.2))

private theorem eval_factorExpr (t : ℚ) (row : Row) :
    (factorExpr row).eval t = productAt row t := by
  simp only [factorExpr,productAt,eval_mul,eval_product,List.map_map,Function.comp_def,
    eval_sub,eval_T,eval_P,evalCoeffs,mul_zero,add_zero,evalCoeffs_rat]

private def ordinateNum (n : ℤ) := P (multiple (n.natAbs-1)).2.2.1
private def ordinateDen (n : ℤ) := P (multiple (n.natAbs-1)).2.2.2.1

def checkTrace (row : Row) (cert : TraceEntry) : Bool :=
  let (a,b,c) := row.1
  let (f,den,g) := cert
  let A := ordinateNum a
  let B := P [Int.sign (a*b)] * ordinateNum b
  let C := P [Int.sign (a*c)] * ordinateNum c
  let DA := ordinateDen a
  let DB := ordinateDen b
  let DC := ordinateDen c
  let closedDen := DA*DB*DC
  let closedNum := closedDen+(T+One)*(A*B*DC+A*C*DB+B*C*DA)
  decide (0 < a.natAbs ∧ a.natAbs ≤ 17 ∧ 0 < b.natAbs ∧ b.natAbs ≤ 17 ∧
    0 < c.natAbs ∧ c.natAbs ≤ 17 ∧ f ≠ 0) &&
    checkZero (closedNum - P [f] * factorExpr row * P g) &&
    checkZero (closedDen - P den * P g)

def rowAt (i : Fin 23) (j : Fin 8) : Option Row :=
  (rows[i.val]?.getD [])[j.val]?

def checkTraceAt (i : Fin 23) (j : ℕ) : Bool :=
  match (rows[i.val]?.getD [])[j]?, (traceData[i.val]?.getD [])[j]? with
  | some row, some cert => checkTrace row cert
  | _, _ => false

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem checkedTraceBatch (i : Fin 23) :
    (List.range 8).all (checkTraceAt i) = true := by
  fin_cases i <;> decide +kernel

private def signedTrace (a b c : ℤ) (A B C t : ℚ) : ℚ :=
  let e := (Int.sign (a*b) : ℚ)
  let h := (Int.sign (a*c) : ℚ)
  1+(t+1)*(A*(e*B)+A*(h*C)+(e*B)*(h*C))

def normalizedTrace (t : ℚ) (w : Word) : ℚ :=
  let (a,b,c) := w
  signedTrace a b c (ratios t (a.natAbs-1)).2
    (ratios t (b.natAbs-1)).2 (ratios t (c.natAbs-1)).2 t

private theorem traceProduct_zero {row : Row} {cert : TraceEntry} (hcheck : checkTrace row cert = true)
    (t : ℚ) (h0 : t ≠ 0) (h1 : t+1 ≠ 0)
    (hvertical : ∀ i, 0 < i → (ratios t i).1 ≠ 1)
    (hz : normalizedTrace t row.1 = 0) : productAt row t = 0 := by
  rcases row with ⟨⟨a,b,c⟩, roots, factors⟩
  rcases cert with ⟨f,den,g⟩
  simp only [checkTrace, Bool.and_eq_true, decide_eq_true_eq] at hcheck
  obtain ⟨⟨⟨ha, ha', hb, hb', hc, hc', hf⟩, hnum⟩, hden⟩ := hcheck
  have hn := checkZero_sound hnum t
  have hd := checkZero_sound hden t
  simp only [eval_sub, sub_eq_zero] at hn hd
  have heA := evaluate_multiple t h0 h1 hvertical (a.natAbs-1) (by omega)
  have heB := evaluate_multiple t h0 h1 hvertical (b.natAbs-1) (by omega)
  have heC := evaluate_multiple t h0 h1 hvertical (c.natAbs-1) (by omega)
  let av := (multiple (a.natAbs-1)).2.2.1
  let ad := (multiple (a.natAbs-1)).2.2.2.1
  let bv := (multiple (b.natAbs-1)).2.2.1
  let bd := (multiple (b.natAbs-1)).2.2.2.1
  let cv := (multiple (c.natAbs-1)).2.2.1
  let cd := (multiple (c.natAbs-1)).2.2.2.1
  let A := evalCoeffs t av
  let B := evalCoeffs t bv
  let C := evalCoeffs t cv
  let DA := evalCoeffs t ad
  let DB := evalCoeffs t bd
  let DC := evalCoeffs t cd
  obtain ⟨hDA,hrA⟩ : DA ≠ 0 ∧ (ratios t (a.natAbs-1)).2 = A/DA := by
    obtain ⟨u,v,w,x,y,z⟩ := multiple (a.natAbs-1)
    exact ⟨heA.2.1, congrArg Prod.snd heA.2.2⟩
  obtain ⟨hDB,hrB⟩ : DB ≠ 0 ∧ (ratios t (b.natAbs-1)).2 = B/DB := by
    obtain ⟨u,v,w,x,y,z⟩ := multiple (b.natAbs-1)
    exact ⟨heB.2.1, congrArg Prod.snd heB.2.2⟩
  obtain ⟨hDC,hrC⟩ : DC ≠ 0 ∧ (ratios t (c.natAbs-1)).2 = C/DC := by
    obtain ⟨u,v,w,x,y,z⟩ := multiple (c.natAbs-1)
    exact ⟨heC.2.1, congrArg Prod.snd heC.2.2⟩
  have hD : DA*DB*DC = evalCoeffs t den * evalCoeffs t g := by
    simpa only [ordinateDen,eval_mul,eval_P] using hd
  have hg : evalCoeffs t g ≠ 0 :=
    (mul_ne_zero_iff.mp (hD ▸ mul_ne_zero (mul_ne_zero hDA hDB) hDC)).2
  let e := (Int.sign (a*b) : ℚ)
  let h := (Int.sign (a*c) : ℚ)
  have hF : DA*DB*DC + (t+1)*(A*(e*B)*DC+A*(h*C)*DB+(e*B)*(h*C)*DA) =
      (f : ℚ) * productAt ((a,b,c),roots,factors) t * evalCoeffs t g := by
    simpa only [ordinateNum,ordinateDen,eval_mul,eval_add,eval_T,eval_One,eval_P,
      eval_factorExpr,evalCoeffs,mul_zero,add_zero] using hn
  change signedTrace a b c _ _ _ t = 0 at hz
  rw [hrA,hrB,hrC] at hz
  have cleared_zero : DA*DB*DC + (t+1)*(A*(e*B)*DC+A*(h*C)*DB+(e*B)*(h*C)*DA) = 0 := by
    have H : DA*DB*DC * signedTrace a b c (A/DA) (B/DB) (C/DC) t =
        DA*DB*DC + (t+1)*(A*(e*B)*DC+A*(h*C)*DB+(e*B)*(h*C)*DA) := by
      unfold signedTrace
      dsimp [e,h]
      field_simp [hDA,hDB,hDC]
    rw [hz,mul_zero] at H
    exact H.symm
  rw [cleared_zero] at hF
  exact ((mul_eq_zero.mp hF.symm).resolve_right hg |> mul_eq_zero.mp).resolve_left (by exact_mod_cast hf)

set_option maxRecDepth 8192 in
theorem indexedWords :
    ((List.finRange 23).flatMap fun i => (List.finRange 8).filterMap fun j =>
      (rowAt i j).map Prod.fst) = pureWords := by
  decide +kernel

theorem normalizedTrace_complete {w : Word} (hw : w ∈ pureWords)
    (t : ℚ) (h0 : t ≠ 0) (h1 : t+1 ≠ 0) (h8 : t ≠ 8)
    (hvertical : ∀ i, 0 < i → (ratios t i).1 ≠ 1)
    (hz : normalizedTrace t w = 0) : w = (1,2,3) ∧ t = 2 := by
  rw [← indexedWords] at hw
  obtain ⟨i,_,hi⟩ := List.mem_flatMap.mp hw
  obtain ⟨j,_,hj⟩ := List.mem_filterMap.mp hi
  cases hR : rowAt i j with
  | none => simp [hR] at hj
  | some row =>
    have hword : row.1 = w := by simpa [hR] using hj
    have hrow : row ∈ rows[i.val]?.getD [] := List.mem_of_getElem? (by simpa [rowAt] using hR)
    have hcheck := List.all_eq_true.mp (checkedTraceBatch i) j.val (List.mem_range.mpr j.isLt)
    change (match rowAt i j, (traceData[i.val]?.getD [])[j.val]? with
      | some row, some cert => checkTrace row cert
      | _, _ => false) = true at hcheck
    rw [hR] at hcheck
    cases hc : (traceData[i.val]?.getD [])[j.val]? with
    | none => simp [hc] at hcheck
    | some cert =>
      rw [hc] at hcheck
      have hprod := traceProduct_zero hcheck t h0 h1 hvertical (hword ▸ hz)
      obtain ⟨ht2,hw123⟩ := checkedRow_root hrow h0 h8 hprod
      exact ⟨hword.symm.trans hw123, ht2⟩

#print axioms checkedTraceBatch
#print axioms indexedWords
#print axioms normalizedTrace_complete

end Trace

end EffectiveHeights.RankOne.PureFactors
