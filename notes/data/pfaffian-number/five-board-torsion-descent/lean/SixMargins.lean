import CutDesign

namespace CutDesign
open Finset

def demands (a w : ℕ) (b : I) : ℕ := if b = 15 then w else a
def floors (s t : ℕ) (i : I) : ℕ := if A 15 i = 0 then t else s

/-- A candidate term count bounds every point multiplicity from below. -/
theorem rounded_point_margin (d f x : I → ℕ) (k : ℕ)
    (counts : ∀ b, d b ≤ raw x b)
    (rounds : ∀ i, 4 * f i + 2 * k ≤ (∑ b, A b i * d b) + 3)
    (exceeds : k < ∑ i, f i) : k < ∑ i, x i := by
  by_contra! small
  have floors_le (i : I) : f i ≤ x i := by
    have h := Finset.sum_le_sum (s := (univ : Finset I))
      (fun b _ => Nat.mul_le_mul_left (A b i) (counts b))
    rw [point_total] at h
    have q := rounds i
    omega
  have total := Finset.sum_le_sum (s := (univ : Finset I)) (fun i _ => floors_le i)
  omega

theorem six_margin_746 (x : I → ℕ) (h : ∀ b, demands 286 180 b ≤ raw x b) :
    746 ≤ ∑ i, x i := rounded_point_margin _ (floors 30 57) _ 745 h
      (by decide +kernel) (by decide +kernel)

theorem six_margin_794 (x : I → ℕ) (h : ∀ b, demands 298 286 b ≤ raw x b) :
    794 ≤ ∑ i, x i := rounded_point_margin _ (floors 48 51) _ 793 h
      (by decide +kernel) (by decide +kernel)

theorem six_margin_796 (x : I → ℕ) (h : ∀ b, demands 298 298 b ≤ raw x b) :
    796 ≤ ∑ i, x i := rounded_point_margin _ (fun _ => 50) _ 795 h
      (by decide +kernel) (by decide +kernel)

theorem seven_margin_2124 (x : I → ℕ) (h : ∀ b, demands 796 796 b ≤ raw x b) :
    2124 ≤ ∑ i, x i := rounded_point_margin _ (fun _ => 133) _ 2123 h
      (by decide +kernel) (by decide +kernel)

#print axioms rounded_point_margin
#print axioms six_margin_746
#print axioms six_margin_794
#print axioms six_margin_796
#print axioms seven_margin_2124
end CutDesign
