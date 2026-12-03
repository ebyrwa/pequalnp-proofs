import Mathlib

/- A signed-determinant identity on three independently weighted 3 x 3 boards.
   Its integer form is valid over every commutative ring. The search began
   with whatever60's 46-term construction, project PR 155653. -/
namespace PfaffianUpper45
open Finset
open scoped BigOperators
abbrev Index := Fin 3
abbrev Site := Fin 6
def perm : Site → Equiv.Perm Index :=
  ![1,Equiv.swap 0 1,Equiv.swap 0 2,Equiv.swap 1 2,Equiv.swap 0 1 * Equiv.swap 1 2,Equiv.swap 1 2 * Equiv.swap 0 1]
theorem bijective_perm : Function.Bijective perm := by
  have h : Function.Injective perm := by decide +kernel
  apply (Fintype.bijective_iff_injective_and_card perm).2
  exact ⟨h,by simp [Fintype.card_perm,Nat.factorial]⟩
def parity : Site → ℤ := ![1,-1,-1,-1,1,1]
theorem sign_perm (s : Site) : (Equiv.Perm.sign (perm s) : ℤ)=parity s := by
  fin_cases s <;> norm_num [perm,parity,Equiv.Perm.sign_swap]

def mask : Fin 45 → Fin 3 → ℕ := ![![29,29,25],![29,29,27],![29,19,19],![29,17,17],![29,31,25],![29,27,31],![29,12,12],![29,10,10],![25,25,29],![25,19,17],![25,17,19],![25,12,10],![19,29,19],![19,25,17],![19,19,29],![19,17,25],![19,10,12],![17,29,17],![17,25,19],![17,19,25],![17,17,29],![17,10,12],![31,29,25],![31,10,12],![27,29,31],![27,27,23],![27,27,17],![12,29,12],![12,27,10],![12,12,29],![12,12,10],![12,10,25],![12,10,8],![8,12,10],![8,8,8],![2,2,2],![6,6,6],![0,0,0],![4,4,4],![14,14,14],![10,29,10],![10,27,12],![10,12,19],![10,12,4],![10,10,29]]
def weight : Fin 45 → ℤ := ![2,-1,1,1,-1,-1,1,1,1,1,1,-1,1,1,1,1,-1,1,1,1,1,-1,-1,1,-1,-1,-1,1,-1,1,-1,-1,1,1,-1,-1,1,-1,1,1,1,-1,-1,-1,1]
def edge (m : ℕ) (i j : Index) : ℤ := if m.testBit (3*i.val+j.val) then -1 else 1
def coeff (m : ℕ) (s : Site) : ℤ := parity s * ∏j, edge m (perm s j) j
set_option maxRecDepth 100000
set_option maxHeartbeats 6000000
theorem cert : ∀ i j k, ∑t : Fin 45, ((weight t*coeff (mask t 0) i)*coeff (mask t 1) j)*coeff (mask t 2) k=8 := by decide +kernel

variable {R : Type*} [CommRing R]
abbrev Board (R : Type*) := Matrix Index Index R
def signed (m : ℕ) (W : Board R) : Board R := fun i j=>(edge m i j : R)*W i j
def mono (W : Board R) (s : Site) : R := ∏j,W (perm s j) j

theorem perm_expansion (W : Board R) : W.permanent=∑s,mono W s := by
  let e:=Equiv.ofBijective perm bijective_perm
  exact (e.sum_comp (fun p : Equiv.Perm Index => ∏j,W (p j) j)).symm

theorem det_expansion (m : ℕ) (W : Board R) : (signed m W).det=∑s,(coeff m s : R)*mono W s := by
  rw [Matrix.det_apply']
  let e:=Equiv.ofBijective perm bijective_perm
  rw [← e.sum_comp (fun p : Equiv.Perm Index => ((Equiv.Perm.sign p : ℤ) : R)*∏j,signed m W (p j) j)]
  apply sum_congr rfl
  intro s _
  change ((Equiv.Perm.sign (perm s) : ℤ) : R)*_ = _
  simp [sign_perm,signed,mono,coeff,prod_mul_distrib,mul_assoc,e]

theorem coeff_identity (v : Index → Site) :
    (∑t : Fin 45, (weight t : R)*∏j,(coeff (mask t j) (v j) : R))=8 := by
  simp only [Fin.prod_univ_three]
  have h := congrArg (fun x : ℤ => (x : R)) (cert (v 0) (v 1) (v 2))
  simpa [mul_assoc] using h

theorem integer_identity (W : Index → Board R) :
    (∑t : Fin 45, (weight t : R) * ∏j,(signed (mask t j) (W j)).det)
      = (8:R)*∏j,(W j).permanent := by
  simp only [det_expansion,perm_expansion,Fintype.prod_sum]
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro v _
  simp only [prod_mul_distrib,← mul_assoc]
  rw [← sum_mul, coeff_identity]

theorem field_formula {K : Type*} [Field K] (unit : (8:K)≠0) (W : Index → Board K) :
    (∑t : Fin 45, ((weight t : K)/8)*∏j,(signed (mask t j) (W j)).det)=∏j,(W j).permanent := by
  calc
    _ = (∑t : Fin 45, (weight t : K)*∏j,(signed (mask t j) (W j)).det)/8 := by
      rw [sum_div]
      apply sum_congr rfl
      intro t _
      ring
    _ = _ := by rw [integer_identity]; field_simp

end PfaffianUpper45
#print axioms PfaffianUpper45.integer_identity
#print axioms PfaffianUpper45.field_formula