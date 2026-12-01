import Mathlib
import PEqualNP.Defs

open Polynomial in
theorem PEqualNP.Outside.L_clb_033 :
  ∀ m k : ℕ, 1 ≤ k → ∃ F : Polynomial ℤ, F.natDegree ≤ 2 * k - 1 ∧ ∀ x : ℤ, ((m : ℤ) ∣ x → (m : ℤ) ^ k ∣ F.eval x) ∧ ((m : ℤ) ∣ x - 1 → (m : ℤ) ^ k ∣ F.eval x - 1) := by
  intro m k hk
  let d := 2 * k - 1
  let T : ℕ → Polynomial ℤ := fun j => (X : Polynomial ℤ)^j * (1-X)^(d-j) * (d.choose j : Polynomial ℤ)
  let H := (Finset.range (d+1)).filter (k ≤ ·)
  let L := (Finset.range (d+1)).filter (fun i => ¬k ≤ i)
  let F := ∑ j ∈ H, T j
  let G := ∑ j ∈ L, T j
  have total : F + G = 1 := by
    change (∑ j ∈ (Finset.range (d+1)).filter (k ≤ ·), T j) + (∑ j ∈ (Finset.range (d+1)).filter (fun i => ¬k ≤ i), T j) = 1
    rw [Finset.sum_filter_add_sum_filter_not]
    unfold T
    rw [← add_pow]
    simp
  refine ⟨F, ?_, ?_⟩
  · apply natDegree_sum_le_of_forall_le
    intro j hj
    have hj' : j ≤ d := by have := Finset.mem_range.mp (Finset.mem_filter.mp hj).1; omega
    have hn : (1-X : Polynomial ℤ).natDegree ≤ 1 := by
      simpa using natDegree_sub_le (1 : Polynomial ℤ) X
    have hp : ((1-X : Polynomial ℤ)^(d-j)).natDegree ≤ d-j :=
      natDegree_pow_le.trans (by simpa using Nat.mul_le_mul_left (d-j) hn)
    have hc : ((d.choose j : ℕ) : Polynomial ℤ).natDegree = 0 := by simp
    dsimp [T]
    exact (natDegree_mul_le.trans (Nat.add_le_add_right (natDegree_mul_le.trans (Nat.add_le_add (by simp : (X^j : Polynomial ℤ).natDegree ≤ j) hp)) _)).trans (by rw [hc]; omega)
  · intro x
    have evalT (j) : (T j).eval x = x^j * (1-x)^(d-j) * (d.choose j : ℤ) := by simp [T]
    constructor
    · intro h
      change (m:ℤ)^k ∣ Polynomial.eval x (∑ j ∈ H, T j)
      rw [eval_finsetSum]
      apply Finset.dvd_sum
      intro j hj
      rw [evalT]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left ((pow_dvd_pow_of_dvd h k).trans (pow_dvd_pow x (Finset.mem_filter.mp hj).2)) _) _
    · intro h
      have hneg : (m:ℤ) ∣ 1-x := by simpa using (dvd_neg.mpr h)
      have hg : (m:ℤ)^k ∣ G.eval x := by
        change (m:ℤ)^k ∣ Polynomial.eval x (∑ j ∈ L, T j)
        rw [eval_finsetSum]
        apply Finset.dvd_sum
        intro j hj
        have hj' := (Finset.mem_filter.mp hj).2
        have hn : k ≤ d-j := by dsimp [d]; omega
        rw [evalT]
        exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right ((pow_dvd_pow_of_dvd hneg k).trans (pow_dvd_pow (1-x) hn)) _) _
      have he := congrArg (Polynomial.eval x) total
      simp only [eval_add,eval_one] at he
      simpa [show F.eval x - 1 = - G.eval x by omega] using (dvd_neg.mpr hg)
