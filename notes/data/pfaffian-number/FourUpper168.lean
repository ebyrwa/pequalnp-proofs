import Mathlib

/- A signed-determinant identity on four independently weighted 3 x 3 boards.
   Its integer form is valid over every commutative ring. The starting construction was the square of a 13-term two-board identity. -/
namespace FourUpper168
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

def mask : Fin 168 → Fin 4 → ℕ := ![![29,29,29,12],![29,29,25,29],![29,29,19,19],![29,29,19,0],![29,29,23,2],![29,29,17,25],![29,29,17,10],![29,29,12,17],![29,29,8,19],![29,29,2,14],![29,29,6,31],![29,29,10,25],![29,29,10,10],![25,25,29,10],![25,25,25,19],![25,25,19,17],![25,25,19,12],![25,25,17,25],![25,25,17,4],![25,25,21,0],![25,25,12,29],![25,25,8,25],![25,25,0,14],![25,25,4,23],![25,25,10,17],![25,25,10,12],![25,4,10,12],![19,19,29,19],![19,19,29,10],![19,19,25,29],![19,19,19,17],![19,19,17,12],![19,19,27,25],![19,19,12,25],![19,19,12,0],![19,19,6,21],![19,19,4,8],![19,19,14,4],![19,19,10,19],![19,19,10,10],![23,23,10,12],![23,10,29,19],![23,10,25,17],![23,10,19,29],![23,10,19,10],![23,10,17,25],![23,10,21,12],![23,10,12,29],![23,10,12,10],![23,10,2,4],![23,10,6,6],![23,10,14,14],![23,10,10,27],![17,17,29,25],![17,17,29,17],![17,17,25,25],![17,17,25,17],![17,17,19,12],![17,17,23,4],![17,17,17,2],![17,17,17,10],![17,17,21,10],![17,17,12,29],![17,17,8,21],![17,17,14,27],![17,17,10,19],![17,12,29,25],![17,12,25,29],![17,12,19,19],![17,12,19,12],![17,12,17,21],![17,12,17,10],![17,12,21,14],![17,12,12,17],![17,12,8,10],![17,12,0,2],![17,12,4,6],![17,12,10,19],![17,12,10,12],![12,17,29,25],![12,17,25,29],![12,17,25,12],![12,17,19,17],![12,17,17,19],![12,17,31,10],![12,17,12,29],![12,17,12,12],![12,17,8,8],![12,17,6,0],![12,17,4,2],![12,17,10,27],![12,17,10,10],![12,12,29,29],![12,12,29,10],![12,12,25,25],![12,12,19,17],![12,12,17,12],![12,12,27,19],![12,12,12,29],![12,12,12,10],![12,12,8,14],![12,12,2,6],![12,12,0,27],![12,12,10,19],![12,12,10,4],![0,0,29,19],![0,0,25,29],![0,0,25,25],![0,0,19,10],![0,0,17,29],![0,0,17,25],![0,0,21,23],![0,0,27,14],![0,0,12,12],![0,0,12,8],![0,0,2,21],![0,0,4,12],![0,0,10,17],![4,25,10,12],![4,4,29,25],![4,4,29,17],![4,4,25,10],![4,4,19,19],![4,4,17,25],![4,4,17,17],![4,4,21,2],![4,4,31,27],![4,4,12,29],![4,4,6,12],![4,4,0,21],![4,4,10,4],![14,14,29,25],![14,14,29,19],![14,14,25,17],![14,14,25,27],![14,14,19,12],![14,14,17,10],![14,14,27,23],![14,14,12,29],![14,14,6,0],![14,14,4,6],![14,14,14,17],![14,14,10,25],![14,14,10,19],![10,23,29,19],![10,23,25,29],![10,23,25,10],![10,23,19,17],![10,23,17,29],![10,23,17,10],![10,23,21,4],![10,23,27,6],![10,23,12,25],![10,23,2,12],![10,23,4,14],![10,23,10,27],![10,10,29,25],![10,10,29,19],![10,10,25,10],![10,10,19,17],![10,10,17,25],![10,10,17,19],![10,10,21,0],![10,10,31,27],![10,10,12,29],![10,10,12,23],![10,10,6,6],![10,10,0,29]]
def weight : Fin 168 → ℤ := ![1,1,2,1,-1,1,-1,1,1,-1,-1,-1,1,-1,1,1,1,2,-1,1,1,1,1,-1,-1,-3,2,1,-1,1,1,1,1,2,1,-1,-1,-1,-1,1,2,-1,-1,-1,1,-1,-1,-1,1,-1,-1,-1,1,1,1,1,1,1,-1,1,-2,1,1,-1,1,-1,1,1,1,1,1,-2,1,1,-1,1,1,-1,-1,1,1,1,1,1,-1,1,1,-1,-1,-1,-1,2,1,-1,1,1,1,1,1,-1,1,1,1,-2,-1,-1,-1,-1,1,-1,-1,1,-1,-2,1,-1,1,1,2,-1,-1,1,-1,-1,-1,-1,1,-1,-1,1,-1,-1,-1,-2,1,-1,1,-1,-1,1,-1,-1,1,1,-1,-1,1,-1,-1,1,-1,-1,-1,-1,-1,1,2,2,-2,2,2,2,2,-2,4,-2,2,-2]
def edge (m : ℕ) (i j : Index) : ℤ := if m.testBit (3*i.val+j.val) then -1 else 1
def coeff (m : ℕ) (s : Site) : ℤ := parity s * ∏j, edge m (perm s j) j
set_option maxRecDepth 100000
set_option maxHeartbeats 6000000
theorem cert_0_0 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) 0)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_0_1 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) 1)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_0_2 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) 2)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_0_3 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) 3)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_0_4 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) 4)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_0_5 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) 5)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_0 : ∀ j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 0)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro j
  fin_cases j
  · exact cert_0_0
  · exact cert_0_1
  · exact cert_0_2
  · exact cert_0_3
  · exact cert_0_4
  · exact cert_0_5
theorem cert_1_0 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) 0)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_1_1 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) 1)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_1_2 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) 2)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_1_3 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) 3)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_1_4 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) 4)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_1_5 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) 5)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_1 : ∀ j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 1)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro j
  fin_cases j
  · exact cert_1_0
  · exact cert_1_1
  · exact cert_1_2
  · exact cert_1_3
  · exact cert_1_4
  · exact cert_1_5
theorem cert_2_0 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) 0)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_2_1 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) 1)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_2_2 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) 2)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_2_3 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) 3)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_2_4 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) 4)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_2_5 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) 5)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_2 : ∀ j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 2)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro j
  fin_cases j
  · exact cert_2_0
  · exact cert_2_1
  · exact cert_2_2
  · exact cert_2_3
  · exact cert_2_4
  · exact cert_2_5
theorem cert_3_0 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) 0)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_3_1 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) 1)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_3_2 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) 2)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_3_3 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) 3)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_3_4 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) 4)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_3_5 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) 5)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_3 : ∀ j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 3)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro j
  fin_cases j
  · exact cert_3_0
  · exact cert_3_1
  · exact cert_3_2
  · exact cert_3_3
  · exact cert_3_4
  · exact cert_3_5
theorem cert_4_0 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) 0)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_4_1 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) 1)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_4_2 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) 2)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_4_3 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) 3)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_4_4 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) 4)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_4_5 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) 5)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_4 : ∀ j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 4)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro j
  fin_cases j
  · exact cert_4_0
  · exact cert_4_1
  · exact cert_4_2
  · exact cert_4_3
  · exact cert_4_4
  · exact cert_4_5
theorem cert_5_0 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) 0)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_5_1 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) 1)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_5_2 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) 2)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_5_3 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) 3)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_5_4 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) 4)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_5_5 : ∀ k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) 5)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by decide +kernel
theorem cert_5 : ∀ j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) 5)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro j
  fin_cases j
  · exact cert_5_0
  · exact cert_5_1
  · exact cert_5_2
  · exact cert_5_3
  · exact cert_5_4
  · exact cert_5_5
theorem cert : ∀ i j k l, ∑t : Fin 168, (((weight t*coeff (mask t 0) i)*coeff (mask t 1) j)*coeff (mask t 2) k)*coeff (mask t 3) l=16 := by
  intro i
  fin_cases i
  · exact cert_0
  · exact cert_1
  · exact cert_2
  · exact cert_3
  · exact cert_4
  · exact cert_5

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

theorem coeff_identity (v : Fin 4 → Site) :
    (∑t : Fin 168, (weight t : R)*∏j,(coeff (mask t j) (v j) : R))=16 := by
  simp only [Fin.prod_univ_four]
  have h := congrArg (fun x : ℤ => (x : R)) (cert (v 0) (v 1) (v 2) (v 3))
  simpa [mul_assoc] using h

theorem integer_identity (W : Fin 4 → Board R) :
    (∑t : Fin 168, (weight t : R) * ∏j,(signed (mask t j) (W j)).det)
      = (16:R)*∏j,(W j).permanent := by
  simp only [det_expansion,perm_expansion,Fintype.prod_sum]
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro v _
  simp only [prod_mul_distrib,← mul_assoc]
  rw [← sum_mul, coeff_identity]

theorem field_formula {K : Type*} [Field K] (unit : (16:K)≠0) (W : Fin 4 → Board K) :
    (∑t : Fin 168, ((weight t : K)/16)*∏j,(signed (mask t j) (W j)).det)=∏j,(W j).permanent := by
  calc
    _ = (∑t : Fin 168, (weight t : K)*∏j,(signed (mask t j) (W j)).det)/16 := by
      rw [sum_div]
      apply sum_congr rfl
      intro t _
      ring
    _ = _ := by rw [integer_identity]; field_simp

end FourUpper168
#print axioms FourUpper168.integer_identity
#print axioms FourUpper168.field_formula