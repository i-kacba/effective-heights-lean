import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Tactic.ByContra

namespace Squares22

abbrev Profile := ℕ × ℕ × ℕ
abbrev Chart := ℕ × ℕ × ℕ
abbrev ResiduePoint := Option (ℕ × ℕ)

def orientations (q : Profile) : List (ℤ × ℤ × ℤ) :=
  let (a, b, c) := q
  [(a, b, c), (-(a : ℤ), b, c), (a, b, -(c : ℤ)), (-(a : ℤ), b, -(c : ℤ))]

def signedSum (q : ℤ × ℤ × ℤ) : ℤ := q.1 + q.2.1 + q.2.2

def preliminary (q : Profile) : Bool :=
  (orientations q).any (fun u => signedSum u % 4 == 0) &&
  (orientations q).any (fun u => signedSum u % 3 == 0) &&
    !([(0, 1, 1), (1, 0, 1), (1, 1, 2), (1, 2, 1)] : List Profile).contains q

def profiles (bound : ℕ) : List Profile :=
  (List.range (bound + 1)).flatMap fun a =>
    (List.range (bound + 1)).flatMap fun b =>
      ((List.range (bound + 1)).filterMap fun c =>
        if a ≤ c && Nat.gcd (Nat.gcd a b) c == 1 && preliminary (a, b, c)
        then some (a, b, c) else none)

def modN (x : ℤ) (p : ℕ) : ℕ := (x % (p : ℤ)).toNat

def offsets : List ℤ := [-1, 0, 1]

/-- The table stores the least square root, when one exists. -/
def roots (p : ℕ) : Array (Option ℕ) := Id.run do
  let mut result := Array.replicate p none
  for r in (List.range p).reverse do
    result := result.set! (r * r % p) (some r)
  return result

def nineSquares (p : ℕ) (rt : Array (Option ℕ)) (m d s : ℕ) : Bool :=
  offsets.all fun i => offsets.all fun j =>
    rt[modN ((m : ℤ) + i * s + j * d) p]!.isSome

/-- The two small-prime charts use the stronger divisibility conditions of the
checker. At each odd prime from five onward, apply all nine square tests. -/
def families (p : ℕ) (rt : Array (Option ℕ) := roots p) : List Chart :=
  if p == 2 then
    (List.range 16).flatMap fun d => (List.range 16).map fun s => (1, 8 * d, 8 * s)
  else if p == 3 then
    (List.range 3).flatMap fun d => (List.range 3).map fun s => (1, 3 * d, 3 * s)
  else
    let steps := (List.range p).filter fun d => rt[(1 + d) % p]!.isSome && rt[(1 + p - d) % p]!.isSome
    let unit := steps.flatMap fun d => steps.filterMap fun s =>
      if nineSquares p rt 1 d s then some (1, d, s) else none
    if rt[p - 1]!.isSome then
      unit ++ (List.range p).filterMap (fun s =>
        if nineSquares p rt 0 1 s then some (0, 1, s) else none) ++ [(0, 0, 1)]
    else unit

private def inverse (x modulus : ℕ) : ℕ :=
  ((List.range modulus).find? fun r => x * r % modulus == 1).getD 0

private def cuspWeight (modulus rootMod d x : ℕ) : ℕ :=
  let ratio := x * inverse (modN ((x : ℤ)^2 - (d : ℤ)^2) rootMod) rootMod % rootMod
  ((List.range modulus).find? fun r =>
    r*r % rootMod == ratio || (r+modulus)*(r+modulus) % rootMod == ratio).getD 0



/-- A chart builds its fixed tables once, then tests many profiles. -/
structure ProfileTest where
  accepts : Profile → Bool

private def smallCusp (p d s : ℕ) : ProfileTest :=
  let (modulus, rootMod, align) := if p == 2 then (64, 128, 4) else (9, 9, 3)
  let t₀ := cuspWeight modulus rootMod d (modN (1 - (s : ℤ)) rootMod)
  let t₁ := cuspWeight modulus rootMod d 1
  let t₂ := cuspWeight modulus rootMod d ((1 + s) % rootMod)
  let orient := fun t => if t % align == t₁ % align then t else (modulus - t) % modulus
  let depth := Nat.gcd s rootMod
  let cmod := depth / (if p == 2 then 2 else 1)
  let dmod := depth / (if p == 2 then 4 else 1)
  ⟨fun q => (orientations q).any fun (a, b, c) =>
    let total := a + b + c
    (a * orient t₀ + b * t₁ + c * orient t₂) % modulus == 0 &&
      (if total == 0 then (c - a) % dmod == 0 else total % cmod == 0)⟩

private def rhs (p d x : ℕ) : ℕ := modN ((x : ℤ)^3 - (d : ℤ)^2 * x) p

private def fieldAdd (p d : ℕ) (inv : Array ℕ) (P Q : ResiduePoint) : ResiduePoint :=
  match P, Q with
  | none, Q => Q
  | P, none => P
  | some (x, y), some (u, v) =>
    if x == u && (y + v) % p == 0 then none
    else
      let (num, den) := if x == u then (modN (3 * (x : ℤ)^2 - (d : ℤ)^2) p, (2*y) % p)
                       else ((p + v - y) % p, (p + u - x) % p)
      let slope := num * inv[den]! % p
      let X := modN ((slope : ℤ)^2 - x - u) p
      some (X, modN ((slope : ℤ) * ((x : ℤ) - X) - y) p)

private def pointSign (p : ℕ) (a : ℤ) (P : ResiduePoint) : ResiduePoint :=
  if a < 0 then P.map (fun (x, y) => (x, (p - y) % p)) else P

private def doubleSize (p d : ℕ) (rt : Array (Option ℕ)) : ℕ :=
  (1 + (List.range p).foldl (fun n x =>
    let y := rhs p d x
    n + if y == 0 then 1 else if rt[y]!.isSome then 2 else 0) 0) / 4

def doubleSizes (p : ℕ) (rt : Array (Option ℕ) := roots p) : ℕ × ℕ :=
  let nonsquare := ((List.range p).find? fun x => x != 0 && rt[x]!.isNone).getD 1
  (doubleSize p 1 rt, doubleSize p nonsquare rt)

def singularTest (p : ℕ) (sizes : ℕ × ℕ) (a : ℕ) : Bool :=
  a % p == 0 || Nat.gcd a sizes.1 > 1 || Nat.gcd a sizes.2 > 1

private def multiples (p d : ℕ) (inv : Array ℕ) (P : ResiduePoint) (bound : ℕ) :
    Array ResiduePoint := Id.run do
  let mut points := #[none]
  let mut current := none
  for _ in [:bound] do
    current := fieldAdd p d inv current P
    points := points.push current
  return points

/-- Thresholds and sign choices match the independent first-place checker.
The third argument sizes the temporary multiple tables. -/
def condition (p : ℕ) (cfg : Chart) (bound : ℕ) (rt : Array (Option ℕ))
    (inv : Array ℕ) (sizes : ℕ × ℕ) : ProfileTest :=
  let (m, d, s) := cfg
  if p < 5 then smallCusp p d s
  else
    let x := modN ((m : ℤ) - s) p
    let z := (m + s) % p
    if d == 0 then
      if x == 0 then ⟨fun q => singularTest p sizes q.1⟩
      else if m == 0 then ⟨fun q => singularTest p sizes q.2.1⟩
      else if z == 0 then ⟨fun q => singularTest p sizes q.2.2⟩
      else if s == 0 then ⟨fun q => (orientations q).any fun (a,b,c) =>
        (a + b + c) % p == 0 && (a + b + c != 0 || (c - a) % p == 0)⟩
      else
        let weight := fun u => rt[inv[u]!]!.getD 0
        ⟨fun q => (orientations q).any fun (a,b,c) =>
          (a * weight x + b * weight m + c * weight z) % p == 0⟩
    else
      let point := fun x => some (x, rt[rhs p d x]!.getD 0)
      let P := point x
      let Q := point m
      let R := point z
      if s == 0 && (rt[rhs p d m]!.getD 0 != 0) then
        let M := multiples p d inv Q (3 * bound)
        ⟨fun q => (orientations q).any fun (a,b,c) =>
          let total := a + b + c
          (total != 0 || (c - a) % p == 0) && M[total.natAbs]!.isNone⟩
      else
        let A := multiples p d inv P bound
        let B := multiples p d inv Q bound
        let C := multiples p d inv R bound
        ⟨fun q =>
          let U := A[q.1]!
          let V := B[q.2.1]!
          let W := C[q.2.2]!
          (orientations q).any fun (a,_,c) =>
            (fieldAdd p d inv (fieldAdd p d inv (pointSign p a U) (pointSign p c W)) V).isNone⟩

private def inverses (p : ℕ) : Array ℕ := ((List.range p).map (inverse · p)).toArray

def Allowed (bound p : ℕ) (cfg : Chart) (q : Profile) : Bool :=
  let rt := roots p
  (condition p cfg bound rt (inverses p) (doubleSizes p rt)).accepts q

def profileCoeff (q : Profile) (i : Fin 3) : ℕ :=
  if i = 0 then q.1 else if i = 1 then q.2.1 else q.2.2

/-- The singular branch uses the first vanishing middle. On normalized
primitive odd-prime charts such a middle, when present, is unique. -/
def singularIndex (p : ℕ) (cfg : Chart) : Option (Fin 3) :=
  let (m,d,s) := cfg
  if p < 5 || d != 0 then none
  else if modN ((m : ℤ) - s) p == 0 then some 0
  else if m == 0 then some 1
  else if (m+s)%p == 0 then some 2
  else none

theorem singularIndex_data {p : ℕ} {cfg : Chart} {i : Fin 3}
    (hi : singularIndex p cfg = some i) :
    5 ≤ p ∧ cfg.2.1 = 0 ∧
      (p : ℤ) ∣ (cfg.1 : ℤ) + ((i.val : ℤ) - 1) * (cfg.2.2 : ℤ) := by
  obtain ⟨m,d,s⟩ := cfg
  unfold singularIndex at hi
  dsimp only at hi ⊢
  by_cases hp : p < 5
  · simp [hp] at hi
  by_cases hd : d = 0
  · subst d
    refine ⟨by omega,rfl,?_⟩
    by_cases h₀ : modN ((m : ℤ) - s) p = 0
    · have he : i = 0 := by simpa [hp,h₀] using hi.symm
      have hnonneg : 0 ≤ ((m : ℤ) - s) % (p : ℤ) := Int.emod_nonneg _ (by omega)
      unfold modN at h₀
      have h : ((m : ℤ) - s) % (p : ℤ) = 0 := by omega
      obtain ⟨k,hk⟩ := Int.dvd_of_emod_eq_zero h
      subst i
      exact ⟨k, by change (m : ℤ) + (0 - 1) * (s : ℤ) = _; omega⟩
    by_cases h₁ : m = 0
    · have h₀' : modN (-(s : ℤ)) p ≠ 0 := by simpa [h₁] using h₀
      have he : i = 1 := by simpa [hp,h₀',h₁] using hi.symm
      simp [he,h₁]
    by_cases h₂ : (m+s)%p = 0
    · have he : i = 2 := by simpa [hp,h₀,h₁,h₂] using hi.symm
      have h := Nat.dvd_of_mod_eq_zero h₂
      simpa [he] using (Int.ofNat_dvd.mpr h : (p : ℤ) ∣ ((m+s : ℕ) : ℤ))
    · simp [hp,h₀,h₁,h₂] at hi
  · simp [hp,hd] at hi

theorem allowed_of_singularTest {bound p : ℕ} {cfg : Chart} {i : Fin 3} {q : Profile}
    (hi : singularIndex p cfg = some i) (h : singularTest p (doubleSizes p) (profileCoeff q i) = true) :
    Allowed bound p cfg q = true := by
  obtain ⟨m,d,s⟩ := cfg
  unfold singularIndex at hi
  dsimp only at hi
  by_cases hp : p < 5
  · simp [hp] at hi
  by_cases hd : d = 0
  · subst d
    by_cases h₀ : modN ((m : ℤ) - s) p = 0
    · have he : i = 0 := by simpa [hp,h₀] using hi.symm
      subst i; simpa [Allowed,condition,hp,h₀,profileCoeff] using h
    by_cases h₁ : m = 0
    · have h₀' : modN (-(s : ℤ)) p ≠ 0 := by simpa [h₁] using h₀
      have he : i = 1 := by simpa [hp,h₀',h₁] using hi.symm
      subst i; simpa [Allowed,condition,hp,h₀',h₁,profileCoeff] using h
    by_cases h₂ : (m+s)%p = 0
    · have he : i = 2 := by simpa [hp,h₀,h₁,h₂] using hi.symm
      subst i; simpa [Allowed,condition,hp,h₀,h₁,h₂,profileCoeff] using h
    · simp [hp,h₀,h₁,h₂] at hi
  · simp [hp,hd] at hi

def swapSteps (cfg : Chart) : Chart := (cfg.1, cfg.2.2, cfg.2.1)

def primeStages : List ℕ :=
  [2, 3, 5, 7, 11, 13, 19, 23, 29, 31, 37, 43, 47, 53, 59, 61, 67, 71, 79, 83,
    101, 103, 107, 109, 127, 131, 139, 149, 151, 157, 163, 173, 179, 181, 191,
    197, 199, 211, 227, 229, 251, 269, 277, 283, 293, 307, 317, 331, 347, 367,
    373, 379, 389, 397, 419, 443, 467, 491, 499, 523, 547, 563, 571, 587]

theorem prime_stages_prime {p : ℕ} (h : p ∈ primeStages) : p.Prime := by
  have check : primeStages.all (fun n => decide n.Prime) = true := by decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp check _ h)

private abbrev Rows := List (ℕ × ℕ)

private def encode (indices : List ℕ) (test : ℕ → Bool) : ℕ :=
  indices.foldl (fun acc i => if test i then acc ||| (1 <<< i) else acc) 0

private theorem encode_set {indices : List ℕ} {test : ℕ → Bool} {i : ℕ}
    (hi : i ∈ indices) (ht : test i = true) : (encode indices test).testBit i = true := by
  unfold encode
  suffices ∀ acc : ℕ, (i ∈ indices ∨ acc.testBit i = true) →
      (indices.foldl (fun acc k => if test k then acc ||| (1 <<< k) else acc) acc).testBit i = true by
    exact this 0 (Or.inl hi)
  clear hi
  induction indices with
  | nil => simp
  | cons k ks ih =>
    intro acc h
    simp only [List.foldl_cons]
    apply ih
    rcases h with h | h
    · rcases List.mem_cons.mp h with rfl | hk
      · exact Or.inr (by simp [ht])
      · exact Or.inl hk
    · exact Or.inr (by split <;> simp [h])

private def activeMask (rows : Rows) : ℕ :=
  rows.foldl (fun acc (i, bits) => if bits == 0 then acc else acc ||| bits ||| (1 <<< i)) 0

private theorem active_set {rows : Rows} {i bits j : ℕ}
    (hm : (i,bits) ∈ rows) (hb : bits.testBit j = true) :
    (activeMask rows).testBit i = true ∧ (activeMask rows).testBit j = true := by
  have hn : bits != 0 := by
    have : bits ≠ 0 := by intro h; simp [h] at hb
    simpa
  unfold activeMask
  suffices ∀ k acc : ℕ, ((i,bits) ∈ rows ∧ (k = i ∨ k = j) ∨ acc.testBit k = true) →
      (rows.foldl (fun acc (i,bits) => if bits == 0 then acc else acc ||| bits ||| (1 <<< i)) acc).testBit k = true by
    exact ⟨this i 0 (Or.inl ⟨hm, Or.inl rfl⟩), this j 0 (Or.inl ⟨hm, Or.inr rfl⟩)⟩
  clear hm
  induction rows with
  | nil => simp
  | cons row rest ih =>
    obtain ⟨u,b⟩ := row
    intro k acc h
    simp only [List.foldl_cons]
    apply ih
    rcases h with ⟨h, hk⟩ | h
    · rcases List.mem_cons.mp h with heq | hm
      · cases heq
        rcases hk with rfl | rfl
        · exact Or.inr (by simp_all)
        · exact Or.inr (by simp_all)
      · exact Or.inl ⟨hm,hk⟩
    · exact Or.inr (by split <;> simp [h])

private def retain (i live : ℕ) (masks : Rows) (seen : ℕ := 0) : ℕ :=
  if seen == live then live else
  match masks with
  | [] => seen
  | (a,b) :: rest => retain i live rest (if a.testBit i then seen ||| (live &&& b) else seen)

private theorem retain_set {i live j : ℕ} {masks : Rows} (hl : live.testBit j = true)
    (seen : ℕ) (h : seen.testBit j = true ∨
      ∃ a b, (a,b) ∈ masks ∧ a.testBit i = true ∧ b.testBit j = true) :
    (retain i live masks seen).testBit j = true := by
  induction masks generalizing seen with
  | nil =>
    rw [retain]
    split
    · exact hl
    · simpa using h
  | cons row rest ih =>
    obtain ⟨u,v⟩ := row
    rw [retain]
    split
    · exact hl
    · apply ih
      rcases h with h | ⟨a,b,hm,ha,hb⟩
      · left; split <;> simp [h]
      · rcases List.mem_cons.mp hm with heq | hm
        · cases heq; left; simp [ha,hb,hl]
        · exact Or.inr ⟨a,b,hm,ha,hb⟩

private def stage (bound p : ℕ) (qs : Array Profile) (live : Rows) : Rows :=
  let rt := roots p
  let iv := inverses p
  let sz := doubleSizes p rt
  let active := activeMask live
  let indices := (List.range qs.size).filter active.testBit
  let mask : Chart → ℕ := fun cfg =>
    let test := condition p cfg bound rt iv sz
    encode indices (fun i => test.accepts qs[i]!)
  let masks := (families p rt).map fun cfg => (mask cfg, mask (swapSteps cfg))
  live.filterMap fun (i, bits) =>
    let next := retain i bits masks
    if next == 0 then none else some (i, next)

private def Live (rows : Rows) (i j : ℕ) : Prop := ∃ bits, (i,bits) ∈ rows ∧ bits.testBit j = true

def CompatibleAt (bound p : ℕ) (q q' : Profile) : Prop :=
  ∃ cfg ∈ families p, Allowed bound p cfg q = true ∧ Allowed bound p (swapSteps cfg) q' = true

private theorem stage_preserves {bound p : ℕ} {qs : Array Profile} {rows : Rows} {i j : ℕ}
    (hi : i < qs.size) (hj : j < qs.size) (hl : Live rows i j)
    (h : CompatibleAt bound p qs[i]! qs[j]!) : Live (stage bound p qs rows) i j := by
  obtain ⟨cfg,hcfg,hleft,hright⟩ := h
  obtain ⟨bits,hm,hb⟩ := hl
  have ⟨hai,haj⟩ := active_set hm hb
  unfold stage
  dsimp only
  let indices := (List.range qs.size).filter (activeMask rows).testBit
  let mask := fun c => encode indices (fun k => Allowed bound p c qs[k]!)
  let masks := (families p).map fun c => (mask c, mask (swapSteps c))
  have hcm : (mask cfg, mask (swapSteps cfg)) ∈ masks := List.mem_map.mpr ⟨cfg,hcfg,rfl⟩
  have hmi : (mask cfg).testBit i = true := encode_set (by simp [indices,hi,hai]) hleft
  have hmj : (mask (swapSteps cfg)).testBit j = true := encode_set (by simp [indices,hj,haj]) hright
  have hnext : (retain i bits masks).testBit j = true :=
    retain_set hb 0 (Or.inr ⟨_,_,hcm,hmi,hmj⟩)
  have hn : retain i bits masks ≠ 0 := by intro h0; simp [h0] at hnext
  refine ⟨_, List.mem_filterMap.mpr ⟨(i,bits),hm,?_⟩, hnext⟩
  change (if retain i bits masks == 0 then none else some (i,retain i bits masks)) = _
  simp [hn]

private def initial (n : ℕ) : Rows := (List.range n).map fun i => (i, 2^n - 1)

def run (bound : ℕ) (ps : List ℕ) : Rows :=
  let qs := (profiles bound).toArray
  ps.foldl (fun rows p => if rows.isEmpty then [] else stage bound p qs rows) (initial qs.size)

private theorem fold_preserves {bound : ℕ} {qs : Array Profile} {i j : ℕ}
    (hi : i < qs.size) (hj : j < qs.size) (ps : List ℕ) (rows : Rows) (hl : Live rows i j)
    (hp : ∀ p ∈ ps, CompatibleAt bound p qs[i]! qs[j]!) :
    Live (ps.foldl (fun rows p => if rows.isEmpty then [] else stage bound p qs rows) rows) i j := by
  induction ps generalizing rows with
  | nil => exact hl
  | cons p ps ih =>
    simp only [List.foldl_cons]
    rcases rows with _ | ⟨row,rows⟩
    · obtain ⟨_,h,_⟩ := hl; simp at h
    · apply ih
      · exact stage_preserves hi hj hl (hp p (by simp))
      · exact fun q hq => hp q (List.mem_cons_of_mem _ hq)

theorem cover_of_run_empty {bound : ℕ} {ps : List ℕ} (h : run bound ps = [])
    {q q' : Profile} (hq : q ∈ profiles bound) (hq' : q' ∈ profiles bound) :
    ∃ p ∈ ps, ∀ cfg ∈ families p, ¬ (Allowed bound p cfg q = true ∧
      Allowed bound p (swapSteps cfg) q' = true) := by
  classical
  obtain ⟨i,hi,ei⟩ := List.mem_iff_getElem.mp hq
  obtain ⟨j,hj,ej⟩ := List.mem_iff_getElem.mp hq'
  let qs := (profiles bound).toArray
  have hi' : i < qs.size := by simpa [qs] using hi
  have hj' : j < qs.size := by simpa [qs] using hj
  have hqi : qs[i]! = q := by simpa [qs,getElem!_pos,hi,hi'] using ei
  have hqj : qs[j]! = q' := by simpa [qs,getElem!_pos,hj,hj'] using ej
  by_contra! h' 
  have hl : Live (initial qs.size) i j := ⟨_, List.mem_map.mpr ⟨i, List.mem_range.mpr hi', rfl⟩,
    by simp [hj']⟩
  have hn := fold_preserves hi' hj' ps _ hl (by simpa [CompatibleAt,hqi,hqj] using h')
  change Live (run bound ps) i j at hn
  rw [h] at hn
  obtain ⟨_,he,_⟩ := hn
  simp at he

def Cover (bound : ℕ) (ps : List ℕ := primeStages) : Prop :=
  ∀ q ∈ profiles bound, ∀ q' ∈ profiles bound, ∃ p ∈ ps,
    ∀ cfg ∈ families p, ¬ (Allowed bound p cfg q = true ∧
      Allowed bound p (swapSteps cfg) q' = true)

abbrev Cover40 : Prop := Cover 40

theorem cover_of_empty {bound : ℕ} {ps : List ℕ} (h : run bound ps = []) : Cover bound ps :=
  fun _ hq _ hq' => cover_of_run_empty h hq hq'

theorem mem_profiles {B a b c : ℕ} (ha : a ≤ B) (hb : b ≤ B) (hc : c ≤ B)
    (hac : a ≤ c) (hg : Nat.gcd (Nat.gcd a b) c = 1) (hp : preliminary (a,b,c) = true) :
    (a,b,c) ∈ profiles B := by
  unfold profiles
  refine List.mem_flatMap.mpr ⟨a, List.mem_range.mpr (by omega),
    List.mem_flatMap.mpr ⟨b, List.mem_range.mpr (by omega),
      List.mem_filterMap.mpr ⟨c, List.mem_range.mpr (by omega), ?_⟩⟩⟩
  simp [hac,hg,hp]

/-- The first obstructing stage provides disjoint row rectangles:
each left profile can be paired with all right profiles first excluded there. -/
inductive FirstObstruction (bound : ℕ) (q q' : Profile) : List ℕ → ℕ → Prop
  | here {p ps} : ¬ CompatibleAt bound p q q' → FirstObstruction bound q q' (p :: ps) p
  | later {p ps r} : CompatibleAt bound p q q' → FirstObstruction bound q q' ps r →
      FirstObstruction bound q q' (p :: ps) r

theorem first_obstruction_exists {bound : ℕ} {ps : List ℕ} (h : Cover bound ps)
    {q q' : Profile} (hq : q ∈ profiles bound) (hq' : q' ∈ profiles bound) :
    ∃ p, FirstObstruction bound q q' ps p := by
  classical
  obtain ⟨p,hp,hbad⟩ := h q hq q' hq'
  have obstruction : ¬ CompatibleAt bound p q q' := fun ⟨c,hc,ha,hb⟩ => hbad c hc ⟨ha,hb⟩
  clear h
  induction ps with
  | nil => simp at hp
  | cons a ps ih =>
    by_cases ha : CompatibleAt bound a q q'
    · have hp' : p ∈ ps := by
        rcases List.mem_cons.mp hp with rfl | hm
        · exact (obstruction ha).elim
        · exact hm
      obtain ⟨r, hr⟩ := ih hp'
      exact ⟨r, .later ha hr⟩
    · exact ⟨a, .here ha⟩

theorem first_obstruction_unique {bound : ℕ} {ps : List ℕ} {p r : ℕ} {q q' : Profile}
    (hp : FirstObstruction bound q q' ps p) (hr : FirstObstruction bound q q' ps r) : p = r := by
  induction hp with
  | here h => cases hr with
    | here _ => rfl
    | later h' _ => exact (h h').elim
  | later h hp ih => cases hr with
    | here h' => exact (h' h).elim
    | later _ hr => exact ih hr

theorem rectangle_incompatible {bound : ℕ} {ps : List ℕ} {p : ℕ} {q q' : Profile}
    (h : FirstObstruction bound q q' ps p) :
    ∀ cfg ∈ families p, ¬ (Allowed bound p cfg q = true ∧
      Allowed bound p (swapSteps cfg) q' = true) := by
  induction h with
  | here h => exact fun cfg hc ⟨ha,hb⟩ => h ⟨cfg,hc,ha,hb⟩
  | later _ _ ih => exact ih

def smallStages : List ℕ := [5,7,11,13,19]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem run4_empty : run 4 smallStages = [] := by decide +kernel

theorem cover4 {q q' : Profile} (hq : q ∈ profiles 4) (hq' : q' ∈ profiles 4) :
    ∃ p ∈ smallStages, ∀ cfg ∈ families p, ¬ (Allowed 4 p cfg q = true ∧
      Allowed 4 p (swapSteps cfg) q' = true) :=
  cover_of_run_empty run4_empty hq hq'

#print axioms singularIndex_data
#print axioms prime_stages_prime
#print axioms allowed_of_singularTest
#print axioms first_obstruction_exists
#print axioms first_obstruction_unique
#print axioms rectangle_incompatible
#print axioms cover_of_run_empty
#print axioms run4_empty
#print axioms cover4

end Squares22
