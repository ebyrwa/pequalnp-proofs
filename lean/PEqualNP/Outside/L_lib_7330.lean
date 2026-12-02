import Mathlib.LinearAlgebra.Vandermonde
import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7330

variable {F : Type} [Field F] [Fintype F] [DecidableEq F]

def ev {k : ℕ} (w : Fin k → F) (x : F) : F := ∑ j, w j * x ^ j.val

lemma square {k : ℕ} (x : Fin k → F) (hx : Function.Injective x) :
    Function.Bijective (fun w : Fin k → F => fun i => ev w (x i)) := by
  have hh := Matrix.mulVec_injective_of_det_ne_zero
    (Matrix.det_vandermonde_ne_zero_iff.mpr hx)
  have h : Function.Injective (fun w : Fin k → F => fun i => ev w (x i)) := by
    intro a b hab
    apply hh
    funext i
    simpa [Matrix.mulVec, dotProduct, Matrix.vandermonde_apply, ev, mul_comm] using congrFun hab i
  exact ⟨h, Finite.surjective_of_injective h⟩

lemma pad {d k : ℕ} (h : d ≤ k) (w : Fin d → F) :
    ∃ u : Fin k → F, ∀ x, ev u x = ev w x := by
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le h
  induction r with
  | zero => exact ⟨w, fun _ => rfl⟩
  | succ r ih =>
    obtain ⟨v,hv⟩ := ih (by omega)
    refine ⟨Fin.lastCases 0 v, fun x => ?_⟩
    change (∑ j : Fin ((d+r)+1), (Fin.lastCases 0 v j) * x ^ j.val) = ev w x
    rw [Fin.sum_univ_castSucc]
    simpa [ev] using hv x

def proj {n k : ℕ} (pts : Fin n → F) (S : Finset (Fin n)) (w : Fin k → F) (i : Fin n) : F :=
  if i ∈ S then ev w (pts i) else 0

lemma interp {n k : ℕ} (pts : Fin n → F) (hp : Function.Injective pts)
    (S : Finset (Fin n)) (hs : S.card ≤ k) (v : Fin n → F) (hv : ∀ i, i ∉ S → v i = 0) :
    ∃ w : Fin k → F, proj pts S w = v := by
  let e := S.orderIsoOfFin rfl
  have hi : Function.Injective (fun j => pts (e j).val) := hp.comp (Subtype.val_injective.comp e.injective)
  obtain ⟨w,hw⟩ := (square _ hi).2 (fun j => v (e j).val)
  obtain ⟨u,hu⟩ := pad hs w
  refine ⟨u,funext (fun i => ?_)⟩
  by_cases h : i ∈ S
  · obtain ⟨j,hj⟩ := e.surjective ⟨i,h⟩
    have he := congrArg Subtype.val hj
    simpa [proj,h,hu,he] using congrFun hw j
  · simp [proj,h,hv i h]

lemma many {n k : ℕ} (pts : Fin n → F) (hp : Function.Injective pts)
    (S : Finset (Fin n)) (hs : k ≤ S.card) :
    Function.Injective (proj (k := k) pts S) := by
  obtain ⟨T,hT,ht⟩ := Finset.exists_subset_card_eq hs
  let e := T.orderIsoOfFin ht
  have hi : Function.Injective (fun j => pts (e j).val) := hp.comp (Subtype.val_injective.comp e.injective)
  intro u v huv
  apply (square _ hi).1
  funext j
  simpa [proj,hT (e j).property] using congrFun huv (e j).val

lemma fiber {A B : Type} [AddCommGroup A] [AddCommGroup B] [Fintype A] [DecidableEq A] [DecidableEq B]
    (L : A →+ B) (x y : A) :
    (Finset.univ.filter fun a => L a = L x).card =
      (Finset.univ.filter fun a => L a = L y).card := by
  apply Finset.card_bij' (fun a _ => a - x + y) (fun b _ => b - y + x)
  · intro a ha
    simp_all
  · intro b hb
    simp_all
  · intro a ha
    abel
  · intro a ha
    abel



lemma count {n k : ℕ} (pts : Fin n → F) (hp : Function.Injective pts)
    (S : Finset (Fin n)) :
    (Finset.univ.image (proj (k:=k) pts S)).card = Fintype.card F ^ min S.card k ∧
      ∀ v ∈ Finset.univ.image (proj (k:=k) pts S),
        (Finset.univ.filter fun w : Fin k → F => proj pts S w = v).card =
          Fintype.card F ^ (k - min S.card k) := by
  classical
  let L : (Fin k → F) →+ (Fin n → F) :=
    { toFun := proj pts S
      map_zero' := by ext i; simp [proj,ev]
      map_add' := by
        intro a b
        ext i
        by_cases hi : i ∈ S <;> simp [proj,hi,ev,add_mul, Finset.sum_add_distrib] }
  let Z (u : ↥S → F) (i : Fin n) : F := if hi : i ∈ S then u ⟨i,hi⟩ else 0
  have hZ : Function.Injective Z := by
    intro a b h
    funext i
    simpa [Z,i.property] using congrFun h i.val
  have hc : (Finset.univ.image (proj (k:=k) pts S)).card = Fintype.card F ^ min S.card k := by
    by_cases hs : S.card ≤ k
    · have he : Finset.univ.image (proj (k:=k) pts S) = Finset.univ.image Z := by
        ext v
        simp only [Finset.mem_image,Finset.mem_univ,true_and]
        constructor
        · rintro ⟨w,rfl⟩
          refine ⟨fun i => ev w (pts i.val),funext (fun i => ?_)⟩
          by_cases hi : i ∈ S <;> simp [proj,Z,hi]
        · rintro ⟨u,rfl⟩
          exact interp pts hp S hs _ (fun i hi => by simp [Z,hi])
      rw [he, Finset.card_image_of_injective _ hZ]
      simp [min_eq_left hs]
    · rw [Finset.card_image_of_injective _ (many pts hp S (by omega))]
      simp [min_eq_right (by omega : k ≤ S.card)]
  refine ⟨hc,?_⟩
  intro v hv
  obtain ⟨x,_,rfl⟩ := Finset.mem_image.mp hv
  let f (u : Fin n → F) := (Finset.univ.filter fun a : Fin k → F => proj pts S a = u).card
  have const : ∀ y ∈ Finset.univ.image (proj (k:=k) pts S), f y = f (proj pts S x) := by
    intro y hy
    obtain ⟨w,_,rfl⟩ := Finset.mem_image.mp hy
    exact fiber L w x
  have hsum := Finset.card_eq_sum_card_image (proj (k:=k) pts S) Finset.univ
  change Finset.univ.card = ∑ y ∈ Finset.univ.image (proj (k:=k) pts S), f y at hsum
  rw [Finset.sum_congr rfl const, Finset.sum_const, smul_eq_mul, hc] at hsum
  have hh : Fintype.card F ^ k = Fintype.card F ^ min S.card k * f (proj pts S x) := by
    simpa [Fintype.card_pi_const] using hsum
  apply Nat.eq_of_mul_eq_mul_left (pow_pos (Fintype.card_pos (α:=F)) (min S.card k))
  rw [← hh,← pow_add]
  congr 1
  omega

end PEqualNP.Outside.L_lib_7330

open PEqualNP.Outside.L_lib_7330 in


theorem PEqualNP.Outside.L_lib_7330 : ∀ (n k : ℕ) (F : Type) [Field F] [Fintype F] [DecidableEq F] (pts : Fin n → F),
  Function.Injective pts →
  let evalPt (i : Fin n) (w : Fin k → F) : F :=
    (Finset.univ : Finset (Fin k)).sum (fun j : Fin k => w j * (pts i) ^ j.val)
  let proj (S : Finset (Fin n)) (w : Fin k → F) : Fin n → F :=
    fun i => if i ∈ S then evalPt i w else (0 : F)
  let supp (S : Finset (Fin n)) : Finset (Fin n → F) :=
    Finset.image (proj S) (Finset.univ : Finset (Fin k → F))
  let h (S : Finset (Fin n)) : ℕ := min S.card k
  (∀ S : Finset (Fin n),
    (supp S).card = (Fintype.card F) ^ (h S) ∧
    (∀ v ∈ supp S,
      ((Finset.univ : Finset (Fin k → F)).filter (fun w : Fin k → F => proj S w = v)).card =
      (Fintype.card F) ^ (k - h S))) ∧
  (∀ S : Finset (Fin n), S.card ≤ k →
    ∀ v : Fin n → F, (∀ i : Fin n, i ∉ S → v i = (0 : F)) → v ∈ supp S) ∧
  (h (∅ : Finset (Fin n)) = 0 ∧
    (∀ S T : Finset (Fin n), S ⊆ T → h S ≤ h T) ∧
    (∀ S T : Finset (Fin n), h (S ∪ T) + h (S ∩ T) ≤ h S + h T)) := by
  intro n k F _ _ _ pts hp
  dsimp only
  refine ⟨fun S => count pts hp S, ?_, ?_⟩
  · intro S hS v hv
    obtain ⟨w,hw⟩ := interp pts hp S hS v hv
    exact Finset.mem_image.mpr ⟨w,Finset.mem_univ _,hw⟩
  · refine ⟨by simp,fun S T h => min_le_min_right _ (Finset.card_le_card h),?_⟩
    intro S T
    have hu := Finset.card_union_add_card_inter S T
    have h₁ := Finset.card_le_card (Finset.inter_subset_left (s₁:=S) (s₂:=T))
    have h₂ := Finset.card_le_card (Finset.inter_subset_right (s₁:=S) (s₂:=T))
    omega

