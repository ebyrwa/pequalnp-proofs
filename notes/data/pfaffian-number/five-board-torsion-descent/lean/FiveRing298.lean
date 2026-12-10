import CutDesign
import Residual

/- Five-board integer incidence bound. The hypotheses give lower bounds for the
   raw number of terms in each of the sixteen cuts of one board. -/
namespace CutDesign
open Finset
set_option maxRecDepth 16000
set_option maxHeartbeats 4000000

def fiveDemand298 (b : I) : ℕ := if b = 15 then 109 else 111

private theorem pointMin298 : ∀ i : I, 664 ≤ ∑ b, A b i * fiveDemand298 b := by
  decide +kernel

private theorem cutDegree298 : ∀ b : I, ∑ i, A b i = 6 := by
  decide +kernel

private theorem sumSixteen (f : I → ℕ) :
    (∑ i, f i) = f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8 + f 9 + f 10 + f 11 + f 12 + f 13 + f 14 + f 15 := by
  simp [Fin.sum_univ_succ, Nat.add_assoc]

theorem five_board_margin_298 (x : I → ℕ) (h : ∀ b, fiveDemand298 b ≤ raw x b) :
    298 ≤ ∑ i, x i := by
  by_contra! small
  have lower (i : I) : 18 ≤ x i := by
    have low := Finset.sum_le_sum (s := (Finset.univ : Finset I))
      (fun b _ => Nat.mul_le_mul_left (A b i) (h b))
    rw [point_total] at low
    have bot := pointMin298 i
    omega
  let y : I → ℕ := fun i => x i - 18
  have split (i : I) : 18 + y i = x i := by
    have hi := lower i
    dsimp [y]
    omega
  have baseEq : (∑ _ : I, (18 : ℕ)) + (∑ i, y i) = ∑ i, x i := by
    rw [← Finset.sum_add_distrib]
    simp_rw [split]
  have budget : (∑ i, y i) ≤ 9 := by
    have base : (∑ _ : I, (18 : ℕ)) = 288 := by decide +kernel
    omega
  have covered (b : I) : fiveDemand298 b ≤ 108 + raw y b := by
    have base : (∑ i, A b i * 18) = 108 := by
      rw [← Finset.sum_mul, cutDegree298]
      decide
    have eqn : 108 + raw y b = raw x b := by
      unfold raw
      rw [← base, ← Finset.sum_add_distrib]
      simp_rw [← Nat.mul_add, split]
    rw [eqn]
    exact h b
  apply Certificate298.impossible (y 0) (y 1) (y 2) (y 3) (y 4) (y 5) (y 6) (y 7) (y 8) (y 9) (y 10) (y 11) (y 12) (y 13) (y 14) (y 15)
  · rw [sumSixteen] at budget
    exact budget
  · have hc := covered (0 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 0 * y 1 + 0 * y 2 + 1 * y 3 + 0 * y 4 + 1 * y 5 + 1 * y 6 + 1 * y 7 + 1 * y 8 + 0 * y 9 + 0 * y 10 + 0 * y 11 + 0 * y 12 + 0 * y 13 + 0 * y 14 + 1 * y 15) at hc
    omega
  · have hc := covered (1 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 0 * y 1 + 0 * y 2 + 1 * y 3 + 1 * y 4 + 0 * y 5 + 0 * y 6 + 0 * y 7 + 0 * y 8 + 1 * y 9 + 1 * y 10 + 1 * y 11 + 0 * y 12 + 0 * y 13 + 0 * y 14 + 1 * y 15) at hc
    omega
  · have hc := covered (2 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 0 * y 1 + 1 * y 2 + 0 * y 3 + 0 * y 4 + 1 * y 5 + 0 * y 6 + 0 * y 7 + 0 * y 8 + 1 * y 9 + 0 * y 10 + 0 * y 11 + 1 * y 12 + 1 * y 13 + 0 * y 14 + 1 * y 15) at hc
    omega
  · have hc := covered (3 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 1 * y 1 + 0 * y 2 + 0 * y 3 + 0 * y 4 + 0 * y 5 + 1 * y 6 + 0 * y 7 + 0 * y 8 + 0 * y 9 + 1 * y 10 + 0 * y 11 + 1 * y 12 + 0 * y 13 + 1 * y 14 + 1 * y 15) at hc
    omega
  · have hc := covered (4 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (1 * y 0 + 0 * y 1 + 0 * y 2 + 0 * y 3 + 0 * y 4 + 0 * y 5 + 0 * y 6 + 1 * y 7 + 0 * y 8 + 0 * y 9 + 0 * y 10 + 1 * y 11 + 0 * y 12 + 1 * y 13 + 1 * y 14 + 1 * y 15) at hc
    omega
  · have hc := covered (5 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 0 * y 1 + 0 * y 2 + 1 * y 3 + 1 * y 4 + 0 * y 5 + 0 * y 6 + 0 * y 7 + 1 * y 8 + 0 * y 9 + 0 * y 10 + 0 * y 11 + 1 * y 12 + 1 * y 13 + 1 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (6 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 0 * y 1 + 1 * y 2 + 0 * y 3 + 0 * y 4 + 1 * y 5 + 0 * y 6 + 0 * y 7 + 1 * y 8 + 0 * y 9 + 1 * y 10 + 1 * y 11 + 0 * y 12 + 0 * y 13 + 1 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (7 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 1 * y 1 + 0 * y 2 + 0 * y 3 + 0 * y 4 + 0 * y 5 + 1 * y 6 + 0 * y 7 + 1 * y 8 + 1 * y 9 + 0 * y 10 + 1 * y 11 + 0 * y 12 + 1 * y 13 + 0 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (8 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (1 * y 0 + 0 * y 1 + 0 * y 2 + 0 * y 3 + 0 * y 4 + 0 * y 5 + 0 * y 6 + 1 * y 7 + 1 * y 8 + 1 * y 9 + 1 * y 10 + 0 * y 11 + 1 * y 12 + 0 * y 13 + 0 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (9 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 0 * y 1 + 1 * y 2 + 0 * y 3 + 1 * y 4 + 0 * y 5 + 1 * y 6 + 1 * y 7 + 0 * y 8 + 1 * y 9 + 0 * y 10 + 0 * y 11 + 0 * y 12 + 0 * y 13 + 1 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (10 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 1 * y 1 + 0 * y 2 + 0 * y 3 + 1 * y 4 + 1 * y 5 + 0 * y 6 + 1 * y 7 + 0 * y 8 + 0 * y 9 + 1 * y 10 + 0 * y 11 + 0 * y 12 + 1 * y 13 + 0 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (11 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (1 * y 0 + 0 * y 1 + 0 * y 2 + 0 * y 3 + 1 * y 4 + 1 * y 5 + 1 * y 6 + 0 * y 7 + 0 * y 8 + 0 * y 9 + 0 * y 10 + 1 * y 11 + 1 * y 12 + 0 * y 13 + 0 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (12 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (0 * y 0 + 1 * y 1 + 1 * y 2 + 1 * y 3 + 0 * y 4 + 0 * y 5 + 0 * y 6 + 1 * y 7 + 0 * y 8 + 0 * y 9 + 0 * y 10 + 1 * y 11 + 1 * y 12 + 0 * y 13 + 0 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (13 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (1 * y 0 + 0 * y 1 + 1 * y 2 + 1 * y 3 + 0 * y 4 + 0 * y 5 + 1 * y 6 + 0 * y 7 + 0 * y 8 + 0 * y 9 + 1 * y 10 + 0 * y 11 + 0 * y 12 + 1 * y 13 + 0 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (14 : I)
    rw [raw, sumSixteen] at hc
    change 111 ≤ 108 + (1 * y 0 + 1 * y 1 + 0 * y 2 + 1 * y 3 + 0 * y 4 + 1 * y 5 + 0 * y 6 + 0 * y 7 + 0 * y 8 + 1 * y 9 + 0 * y 10 + 0 * y 11 + 0 * y 12 + 0 * y 13 + 1 * y 14 + 0 * y 15) at hc
    omega
  · have hc := covered (15 : I)
    rw [raw, sumSixteen] at hc
    change 109 ≤ 108 + (1 * y 0 + 1 * y 1 + 1 * y 2 + 0 * y 3 + 1 * y 4 + 0 * y 5 + 0 * y 6 + 0 * y 7 + 1 * y 8 + 0 * y 9 + 0 * y 10 + 0 * y 11 + 0 * y 12 + 0 * y 13 + 0 * y 14 + 1 * y 15) at hc
    omega

#print axioms five_board_margin_298
end CutDesign
