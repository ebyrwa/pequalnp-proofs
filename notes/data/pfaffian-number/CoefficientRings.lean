import Mathlib
/- RingCriterion -/

/- Existence of a signed-determinant formula over an arbitrary commutative ring. -/
namespace RingPfaffian
open Finset
open scoped BigOperators
set_option maxRecDepth 50000
set_option maxHeartbeats 3000000

def signs : Fin 16 → Fin 6 → ℤ := ![![1,1,1,1,1,-1],![1,1,1,1,-1,1],![1,1,1,-1,1,1],![1,1,1,-1,-1,-1],![1,1,-1,1,1,1],![1,1,-1,1,-1,-1],![1,1,-1,-1,1,-1],![1,1,-1,-1,-1,1],![1,-1,1,1,1,1],![1,-1,1,1,-1,-1],![1,-1,1,-1,1,-1],![1,-1,1,-1,-1,1],![1,-1,-1,1,1,-1],![1,-1,-1,1,-1,1],![1,-1,-1,-1,1,1],![1,-1,-1,-1,-1,-1]]
def quarterSum : Fin 16 → ℤ := ![1,1,1,0,1,0,0,0,1,0,0,0,0,0,0,-1]
theorem sum_signs : ∀ a, ∑i, signs a i = 4 * quarterSum a := by decide +kernel
theorem first_sign : ∀ a, signs a 0=1 := by decide +kernel

variable {R : Type*} [CommRing R]
def col (a : Fin 16) (i : Fin 6) : R := (signs a i : R)
theorem sum_col (a : Fin 16) : (∑i, col a i : R)=4*(quarterSum a : R) := by
  simpa [col] using congrArg (fun z : ℤ => (z : R)) (sum_signs a)

def weights (x : R) : Fin 16 → R := ![1-x,x,x,-x,0,0,0,0,0,0,0,0,0,0,0,0]
theorem represent_one (x : R) (hx : 4*x=2) (j : Fin 6) :
    ∑a, weights x a * col a j=1 := by
  fin_cases j <;> norm_num [Fin.sum_univ_succ, weights, col, signs] <;> linear_combination hx

theorem necessary {T : Type*} [Fintype T] (a : T → Fin 16) (w : T → R)
    (h : ∀ i, ∑t, w t*col (a t) i=1) : ∃ x : R, 4*x=2 := by
  have hs : (6:R)=∑i : Fin 6, ∑t, w t*col (a t) i := by simp [h]
  rw [sum_comm] at hs
  simp_rw [← mul_sum, sum_col] at hs
  refine ⟨(∑t, w t*(quarterSum (a t) : R))-1, ?_⟩
  have h4 : (6:R)=4*∑t, w t*(quarterSum (a t) : R) := by
    rw [hs, mul_sum]
    apply sum_congr rfl
    intro i _
    ring
  linear_combination -h4

def Admits (R : Type*) [CommRing R] (n : ℕ) : Prop :=
  ∃ w : (Fin n → Fin 16) → R, ∀ v : Fin n → Fin 6,
    ∑a, w a * ∏j, (col (a j) (v j) : R) = 1

theorem all_powers (x : R) (hx : 4*x=2) (n : ℕ) : Admits R n := by
  refine ⟨fun a=>∏i, weights x (a i), ?_⟩
  intro v
  simp_rw [← prod_mul_distrib]
  rw [← Fintype.prod_sum (fun (i : Fin n) (a : Fin 16) => weights x a * col a (v i))]
  simp [represent_one x hx]

theorem criterion {n : ℕ} (hn : 0<n) :
    Admits R n ↔ ∃ x : R, 4*x=2 := by
  refine ⟨?_,fun ⟨x,h⟩=>all_powers x h n⟩
  rintro ⟨w,hw⟩
  let z : Fin n := ⟨0,hn⟩
  apply necessary (fun a : Fin n → Fin 16 => a z) w
  intro i
  have h := hw (fun j=>if j=z then i else 0)
  have hp (a : Fin n → Fin 16) :
      (∏j, col (a j) (if j=z then i else 0) : R)=col (a z) i := by
    rw [prod_eq_single z]
    · simp
    · intro j _ hne
      simp [hne, col, first_sign]
    · simp
  simpa only [hp] using h
end RingPfaffian

/- RingScaled -/
namespace RingPfaffian
open Finset
open scoped BigOperators
set_option maxHeartbeats 3000000
set_option maxRecDepth 50000
variable {R : Type*} [CommRing R] {n : ℕ}

def FormulaFor (g : (Fin n → Fin 6) → R) : Prop :=
  ∃ w : (Fin n → Fin 16) → R, ∀ v, ∑a, w a * ∏i, col (a i) (v i) = g v

theorem tensor_factors (l : Fin n → Fin 16 → R) (v : Fin n → Fin 6) :
    (∑a : Fin n → Fin 16, (∏i, l i (a i)) * ∏i, (col (a i) (v i) : R)) =
    ∏i, ∑j, l i j * col j (v i) := by
  simp_rw [← prod_mul_distrib]
  exact (Fintype.prod_sum (fun i j => l i j * col j (v i))).symm

theorem formula_sum {T : Type*} [Fintype T] (f : T → (Fin n → Fin 6) → R)
    (h : ∀ t, FormulaFor (f t)) (c : T → R) : FormulaFor (fun v=>∑t,c t*f t v) := by
  classical
  choose w hw using h
  refine ⟨fun a=>∑t,c t*w t a, ?_⟩
  intro v
  simp_rw [sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro t _
  rw [← hw]
  simp [mul_sum,mul_assoc]

def exceptional (i : Fin 6) : R := if i=5 then 1 else 0
def delta0 (i : Fin 6) : R := if i=0 then 1 else 0
def fourWeights : Fin 16 → R := ![-1,1,1,-1,0,0,0,0,0,0,0,0,0,0,0,0]
def firstWeights (a : Fin 16) : R := if a=0 then 1 else 0
theorem firstWeights_sum (j : Fin 6) : ∑a, firstWeights a * col a j = (col 0 j : R) := by
  classical
  simp [firstWeights,ite_mul]
theorem fourWeights_sum (j : Fin 6) : (∑a, fourWeights a * col a j : R)=4*exceptional j := by
  fin_cases j <;> norm_num [fourWeights,exceptional,Fin.sum_univ_succ,col,signs]
theorem one_split (j : Fin 6) : 2 * exceptional j + col 0 j = (1:R) := by
  fin_cases j <;> norm_num [exceptional,col,signs]

theorem prod_cases {I : Type*} [Fintype I] [DecidableEq I] (s : Finset I) (f g : I→R) :
    (∏i, if i∈s then f i else g i)=(∏i∈s,f i) * ∏i∈sᶜ,g i := by
  rw [← prod_mul_prod_compl s (fun i=>if i∈s then f i else g i)]
  congr 1
  · apply prod_congr rfl
    intro i hi
    simp [hi]
  · apply prod_congr rfl
    intro i hi
    simp [Finset.mem_compl.mp hi]

def basisTerm (t : Finset (Fin n)) (v : Fin n → Fin 6) : R :=
  (∏i∈t, exceptional (v i)) * ∏i∈tᶜ, col 0 (v i)

theorem integral_term (t : Finset (Fin n)) :
    FormulaFor (fun v=> (4:R)^t.card * basisTerm t v) := by
  classical
  let l (i : Fin n) (a : Fin 16) : R := if i∈t then fourWeights a else firstWeights a
  refine ⟨fun a=>∏i,l i (a i), ?_⟩
  intro v
  rw [tensor_factors]
  have hl (i : Fin n) : (∑a, l i a * col a (v i)) =
      if i∈t then (4:R)*exceptional (v i) else col 0 (v i) := by
    by_cases hi : i∈t <;> simp [l,hi,fourWeights_sum,firstWeights_sum]
  simp_rw [hl]
  rw [prod_cases]
  simp [basisTerm,prod_mul_distrib,mul_assoc]

theorem expand_one (v : Fin n → Fin 6) :
    (∑t : Finset (Fin n), (2:R)^t.card * basisTerm t v)=1 := by
  have h := Fintype.prod_add (fun i=> (2:R)*exceptional (v i)) (fun i=>col 0 (v i))
  simpa [basisTerm,prod_mul_distrib,one_split,mul_assoc] using h.symm

theorem scaled_suff (r : R) (h : ∀ k≤n, (4:R)^k ∣ (2:R)^k * r) :
    FormulaFor (fun _ : Fin n → Fin 6 => r) := by
  classical
  have ht (t : Finset (Fin n)) : ∃ c : R, (2:R)^t.card*r=(4:R)^t.card*c := h t.card (by simpa using card_le_univ t)
  choose c hc using ht
  obtain ⟨w,hw⟩:=formula_sum (fun t v=>(4:R)^t.card*basisTerm t v) integral_term c
  refine ⟨w,fun v=>?_⟩
  rw [hw]
  calc
    _ = ∑t : Finset (Fin n), r*((2:R)^t.card*basisTerm t v) := by
      apply sum_congr rfl
      intro t _
      rw [← mul_assoc, mul_comm (c t), ← hc t]
      ring
    _ = r := by rw [← mul_sum, expand_one, mul_one]

end RingPfaffian

/- RingNec -/
namespace RingPfaffian
open Finset
open scoped BigOperators
set_option maxHeartbeats 4000000
set_option maxRecDepth 50000
variable {R : Type*} [CommRing R] {n : ℕ}

def separator (i : Fin 6) : R := if i=0 then -3 else 1
theorem sum_separator : (∑i, separator i : R)=2 := by
  norm_num [separator,Fin.sum_univ_succ]
theorem sum_delta0 : (∑i, delta0 i : R)=1 := by simp [delta0]
theorem eval_delta (j : Fin 16) : (∑i, delta0 i * col j i : R)=1 := by
  simp [delta0,ite_mul,col,first_sign]
theorem eval_separator (j : Fin 16) :
    (∑i, separator i * col j i : R)=4*((quarterSum j : R)-1) := by
  have key (i : Fin 6) : (separator i : R) = 1-4*delta0 i := by
    by_cases h : i=0 <;> norm_num [separator,delta0,h]
  simp_rw [key,sub_mul,one_mul, mul_assoc]
  rw [sum_sub_distrib,← mul_sum,sum_col,eval_delta]
  ring

theorem sum_contract (w : (Fin n→Fin 16)→R) (φ : Fin n→Fin 6→R) :
    (∑v : Fin n→Fin 6, (∏j,φ j (v j))*(∑a,w a*∏j,col (a j) (v j))) =
      ∑a, w a*∏j,∑i,φ j i * col (a j) i := by
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro a _
  rw [Fintype.prod_sum (fun (j : Fin n) (i : Fin 6)=>φ j i * col (a j) i),mul_sum]
  apply sum_congr rfl
  intro v _
  rw [prod_mul_distrib]
  ring

theorem scaled_necessary (r : R) (h : FormulaFor (fun _ : Fin n→Fin 6 => r)) (k : ℕ) (hk : k≤n) :
    (4:R)^k ∣ (2:R)^k*r := by
  classical
  obtain ⟨w,hw⟩:=h
  obtain ⟨t,_,ht⟩:=exists_subset_card_eq (s:=(univ : Finset (Fin n))) (n:=k) (by simpa using hk)
  let φ (j : Fin n) (i : Fin 6) : R := if j∈t then separator i else delta0 i
  have hφ (j : Fin n) : (∑i,φ j i) = if j∈t then (2:R) else 1 := by
    by_cases hj : j∈t <;> simp [φ,hj,sum_separator,sum_delta0]
  have ha (a : Fin n→Fin 16) (j : Fin n) :
      (∑i,φ j i * col (a j) i) = if j∈t then 4*((quarterSum (a j) : R)-1) else 1 := by
    by_cases hj : j∈t <;> simp [φ,hj,eval_separator,eval_delta]
  have eq := sum_contract w φ
  simp_rw [hw] at eq
  rw [← sum_mul,← Fintype.prod_sum φ] at eq
  simp_rw [hφ, ha] at eq
  simp only [prod_ite_mem_eq,prod_mul_distrib,prod_const,ht] at eq
  refine ⟨∑a, w a*(∏i∈t, ((quarterSum (a i) : R)-1)), ?_⟩
  rw [eq,mul_sum]
  apply sum_congr rfl
  intro a _
  ring

theorem scaled_criterion (r : R) (n : ℕ) :
    FormulaFor (fun _ : Fin n→Fin 6 => r) ↔ ∀ k≤n, (4:R)^k ∣ (2:R)^k*r :=
  ⟨fun h k hk=>scaled_necessary r h k hk,scaled_suff r⟩

end RingPfaffian

/- RingInt -/
namespace RingPfaffian
open Finset
open scoped BigOperators

theorem integer_criterion (r : ℤ) (n : ℕ) :
    FormulaFor (fun _ : Fin n→Fin 6 => r) ↔ (2:ℤ)^n ∣ r := by
  rw [scaled_criterion]
  have cancel (k : ℕ) : (4:ℤ)^k ∣ 2^k*r ↔ (2:ℤ)^k ∣ r := by
    rw [show (4:ℤ)^k = 2^k*2^k by rw [← mul_pow]; norm_num]
    exact mul_dvd_mul_iff_left (pow_ne_zero _ (by norm_num))
  exact ⟨fun h=>(cancel n).mp (h n le_rfl),fun h k hk=>(cancel k).mpr ((pow_dvd_pow 2 hk).trans h)⟩

variable {R : Type*} [CommRing R]
theorem split_idempotent (x : R) (hx : 4*x=2) :
    (2*x)*(2*x)=2*x ∧ 2*(1-2*x)=0 ∧ 2*(x*(2*x))=2*x := by
  constructor
  · linear_combination x*hx
  constructor
  · linear_combination -hx
  · linear_combination x*hx

end RingPfaffian
#print axioms RingPfaffian.criterion
#print axioms RingPfaffian.scaled_criterion
#print axioms RingPfaffian.integer_criterion

namespace RingPfaffian
set_option maxHeartbeats 3000000
set_option maxRecDepth 50000
def positions : Fin 6 → Fin 3 → ℕ := ![![0,4,8],![0,5,7],![1,3,8],![1,5,6],![2,3,7],![2,4,6]]
def signLabel (m : Fin 512) : Fin 16 := Fin.ofNat 16 (25712106728014859309374236047791046225113823302897984815664687699210229710054614438225066237941653839692336918415253581387741787695165355812559463336540771393890368878077530144547047750186979225942464139681734755205567247641724519958515840209095183347217968252927094785922380695204988228421926918896270211460543943815132362318372202637249806384193068209710568385602135622665784259046551677852677994167492179196705762176233906468001073492381613575908159479307241710675385330334933767575964544711076426549845057341846404980493352677573304837534636412947760413115790964492012455008858557304807543533804887178485145918140 >>> (4*m.val))
def realize : Fin 16 → Fin 512 := ![485,481,491,495,489,493,487,483,500,496,506,510,504,508,502,498]
def parityZ : Fin 6 → ℤ := ![1,-1,-1,1,1,-1]
def edgeZ (m : Fin 512) (i : Fin 6) : ℤ :=
  parityZ i * ∏j : Fin 3, if m.val.testBit (positions i j) then -1 else 1
theorem label_realized : ∀ a i, edgeZ (realize a) i=signs a i := by decide +kernel
theorem edge_norm0 : ∀ m, edgeZ m 0=edgeZ m 0*signs (signLabel m) 0 := by decide +kernel
theorem edge_norm1 : ∀ m, edgeZ m 1=edgeZ m 0*signs (signLabel m) 1 := by decide +kernel
theorem edge_norm2 : ∀ m, edgeZ m 2=edgeZ m 0*signs (signLabel m) 2 := by decide +kernel
theorem edge_norm3 : ∀ m, edgeZ m 3=edgeZ m 0*signs (signLabel m) 3 := by decide +kernel
theorem edge_norm4 : ∀ m, edgeZ m 4=edgeZ m 0*signs (signLabel m) 4 := by decide +kernel
theorem edge_norm5 : ∀ m, edgeZ m 5=edgeZ m 0*signs (signLabel m) 5 := by decide +kernel
theorem all_edges (m : Fin 512) (i : Fin 6) : edgeZ m i=edgeZ m 0*signs (signLabel m) i := by
  fin_cases i
  · exact edge_norm0 m
  · exact edge_norm1 m
  · exact edge_norm2 m
  · exact edge_norm3 m
  · exact edge_norm4 m
  · exact edge_norm5 m
end RingPfaffian
#print axioms RingPfaffian.all_edges
