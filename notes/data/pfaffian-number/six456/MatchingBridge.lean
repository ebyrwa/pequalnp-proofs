import CutDesign

namespace CutDesign.Bridge
open Finset
abbrev Sites := Fin 5 → Pos

def cov (b : I) (i : Pos) : ZMod 3 := -((cut b i : ℤ) : ZMod 3)
def zcol (a : I) (i : Pos) : ZMod 3 := ((column a i : ℤ) : ZMod 3)
def dot (b a : I) := ∑ i, cov b i * zcol a i

theorem normalized : ∀ b : I, b ≠ 15 → ∑ i, cov b i = 1 := by decide +kernel
theorem off_support : ∀ b a : I, A b a = 0 → dot b a = 0 := by decide +kernel

variable {R : Type*} [CommRing R] [CharP R 3]
variable {T : Type*}
abbrev liftF : ZMod 3 →+* R := ZMod.castHom (dvd_refl 3) R

def tailTerm (a : T → Fin 5 → I) (t : T) (p : Sites) : R :=
  ∏ j, liftF (zcol (a t j) (p j))

/-- Lower bound expressed for arbitrary weighted finite sums, allowing repeats and zero weights. -/
def FiveLower (R T : Type*) [CommRing R] [CharP R 3] (r : R) : Prop :=
  ∀ (s : Finset T) (a : T → Fin 5 → I) (w : T → R),
    (∀ p : Sites, ∑ t ∈ s, w t * tailTerm a t p = r) → 182 ≤ s.card

theorem matching_six_of_five (r : R) (lower : FiveLower R T r)
    (s : Finset T) (first : T → I) (a : T → Fin 5 → I) (w : T → R)
    (six : ∀ (i : Pos) (p : Sites),
      ∑ t ∈ s, (w t * liftF (zcol (first t) i)) * tailTerm a t p = r) :
    456 ≤ s.card := by
  let x (j : I) := ∑ t ∈ s, if first t = j then 1 else 0
  have total : (∑ j, x j) = s.card := by
    unfold x
    rw [Finset.sum_comm]
    simp
  rw [← total]
  apply six_board_margin
  intro b
  by_cases hb : b = 15
  · simp [sixDemand, hb]
  simp [sixDemand, hb]
  let selected := s.filter (fun t => A b (first t) ≠ 0)
  have count : raw x b = selected.card := by
    unfold raw x selected
    rw [Finset.card_filter]
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro t _
    simp [mul_ite, A]
  rw [count]
  apply lower selected a (fun t => w t * liftF (dot b (first t)))
  intro p
  calc
    _ = ∑ t ∈ s, (w t * liftF (dot b (first t))) * tailTerm a t p := by
      unfold selected
      rw [Finset.sum_filter]
      apply Finset.sum_congr rfl
      intro t _
      by_cases h : A b (first t) = 0
      · simp [h, off_support b (first t) h]
      · simp [h]
    _ = ∑ i : Pos, liftF (cov b i) * (∑ t ∈ s,
            (w t * liftF (zcol (first t) i)) * tailTerm a t p) := by
      simp only [dot, map_sum, map_mul, Finset.mul_sum, Finset.sum_mul]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro t _
      ring
    _ = r := by
      simp only [six, ← Finset.sum_mul, ← map_sum, normalized b hb, map_one, one_mul]

#print axioms matching_six_of_five
end CutDesign.Bridge

