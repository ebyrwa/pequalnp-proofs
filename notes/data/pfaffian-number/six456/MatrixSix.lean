import SixBoards490

namespace SixMatrices
open Finset
open scoped BigOperators
set_option maxRecDepth 100000
set_option maxHeartbeats 5000000
abbrev Index := Fin 3
abbrev Site := Fin 6
def perm : Site → Equiv.Perm Index :=
  ![1,Equiv.swap 1 2,Equiv.swap 0 1,Equiv.swap 1 2 * Equiv.swap 0 1,Equiv.swap 0 1 * Equiv.swap 1 2,Equiv.swap 0 2]
theorem bijective_perm : Function.Bijective perm := by
  have h : Function.Injective perm := by decide +kernel
  apply (Fintype.bijective_iff_injective_and_card perm).2
  exact ⟨h,by simp [Fintype.card_perm,Nat.factorial]⟩
def parity : Site → ℤ := ![1,-1,-1,1,1,-1]
theorem sign_perm (s : Site) : (Equiv.Perm.sign (perm s) : ℤ)=parity s := by
  fin_cases s <;> norm_num [perm,parity,Equiv.Perm.sign_swap]

def edge (m : ℕ) (i j : Index) : ℤ := if m.testBit (3*i.val+j.val) then -1 else 1
def coeff (m : ℕ) (s : Site) : ℤ := parity s * ∏j, edge m (perm s j) j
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


open FiveBoards196 (Label F w subA subB subC)
theorem oriented : ∀ (d : Label) (j : Site), (coeff (FiveBoards196.mask d) j : F) = w d j := by decide +kernel

variable [CharP R 3]
theorem ring_coeff (d : Label) (j : Site) :
    (coeff (FiveBoards196.mask d) j : R) = (ZMod.castHom (dvd_refl 3) R) (w d j) := by
  simpa only [map_intCast] using congrArg (ZMod.castHom (dvd_refl 3) R) (oriented d j)

abbrev Term := Label × Fin 7 × Fin 7
def labelOf (t : Term) : Fin 6 → Label :=
  ![subA t.1 t.2.1, subB t.1 t.2.1, subC t.1 t.2.1,
    subA t.1 t.2.2, subB t.1 t.2.2, subC t.1 t.2.2]
def termMask (t : Term) (j : Fin 6) := FiveBoards196.mask (labelOf t j)

theorem matching_identity (v : Fin 6 → Site) :
    ∑ t : Term, ∏ j : Fin 6, (coeff (termMask t j) (v j) : R) = 1 := by
  have h := SixBoards490.six_board_ring R (v 0) (v 1) (v 2) (v 3) (v 4) (v 5)
  simpa [Fintype.sum_prod_type, Fin.prod_univ_succ, termMask, labelOf, SixBoards490.block,
    FiveBoards196.actual_masks, ring_coeff, map_mul, mul_assoc] using h

theorem matrix_identity (W : Fin 6 → Board R) :
    (∑ t : Term, ∏ j, (signed (termMask t j) (W j)).det) = ∏ j, (W j).permanent := by
  simp only [det_expansion, perm_expansion, Fintype.prod_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro v _
  simp only [Finset.prod_mul_distrib]
  rw [← Finset.sum_mul, matching_identity, one_mul]


abbrev FiveTerm := Fin 28 × Fin 7
def fiveLabel (t : FiveTerm) : Fin 5 → Label :=
  ![FiveBoards196.first t.1, FiveBoards196.second t.1, subA (FiveBoards196.last t.1) t.2,
    subB (FiveBoards196.last t.1) t.2, subC (FiveBoards196.last t.1) t.2]
def fiveMask (t : FiveTerm) (j : Fin 5) := FiveBoards196.mask (fiveLabel t j)
def fiveWeight (R : Type*) [CommRing R] [CharP R 3] (t : FiveTerm) : R :=
  ZMod.castHom (dvd_refl 3) R (FiveBoards196.weight t.1)

theorem matching_five (v : Fin 5 → Site) :
    ∑ t : FiveTerm, fiveWeight R t * ∏ j : Fin 5, (coeff (fiveMask t j) (v j) : R) = 1 := by
  have h := FiveBoards196.five_board_ring R (v 0) (v 1) (v 2) (v 3) (v 4)
  simpa [Fintype.sum_prod_type, Fin.prod_univ_succ, fiveWeight, fiveMask, fiveLabel,
    FiveBoards196.actual_masks, ring_coeff, mul_assoc] using h

theorem matrix_five (W : Fin 5 → Board R) :
    (∑ t : FiveTerm, fiveWeight R t * ∏ j, (signed (fiveMask t j) (W j)).det) =
    ∏ j, (W j).permanent := by
  simp only [det_expansion, perm_expansion, Fintype.prod_sum]
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro v _
  simp only [Finset.prod_mul_distrib, ← mul_assoc]
  rw [← Finset.sum_mul, matching_five, one_mul]

#print axioms matrix_five

#print axioms matrix_identity
end SixMatrices
