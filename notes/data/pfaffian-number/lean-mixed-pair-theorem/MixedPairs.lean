import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.IntervalCases

namespace JointCutPairs
open Finset

/-- Local restrictions having a balanced hit meet at least four balanced columns,
and one balanced hit plus six times the singleton count is at least sixteen. -/
def Profile (b s : ℕ) : Prop := b > 0 → 4 ≤ b ∧ 16 ≤ b + 6*s

private theorem lineSum {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b s : ι → ℕ) (localProfile : ∀ i, Profile (b i) (s i)) :
    16 * (univ.filter (fun i => 0 < b i)).card ≤ (∑ i, b i) + 6 * ∑ i, s i := by
  classical
  have h : ∀ i, (if 0 < b i then 16 else 0) ≤ b i + 6*s i := by
    intro i
    split_ifs with hi
    · exact (localProfile i hi).2
    · exact Nat.zero_le _
  calc
    _ = ∑ i, (if 0 < b i then 16 else 0) := by simp [← sum_filter, Nat.mul_comm]
    _ ≤ ∑ i, (b i + 6*s i) := sum_le_sum (fun i _ => h i)
    _ = _ := by rw [sum_add_distrib, mul_sum]

theorem rectangle (p q A : ℕ) (hp : 4 ≤ p) (hp' : p ≤ 10)
    (hq : 4 ≤ q) (hq' : q ≤ 10) (hA : A ≤ p*q) : 96+2*A ≤ 16*(p+q) := by
  interval_cases p <;> interval_cases q <;> omega

/-- A finite-array form of the mixed-pair theorem. Rows and columns are the ten
balanced labels. Entries count hits and therefore have values zero or one. -/
theorem mixedPair (a : Fin 10 → Fin 10 → ℕ) (s t : Fin 10 → ℕ)
    (binary : ∀ i j, a i j ≤ 1)
    (witness : ∃ i j, 0 < a i j)
    (rowProfile : ∀ i, Profile (∑ j, a i j) (s i))
    (colProfile : ∀ j, Profile (∑ i, a i j) (t j)) :
    16 ≤ (∑ i, s i) + ∑ j, t j := by
  classical
  let rows : Finset (Fin 10) := univ.filter (fun i => 0 < ∑ j, a i j)
  let cols : Finset (Fin 10) := univ.filter (fun j => 0 < ∑ i, a i j)
  obtain ⟨i,j,pos⟩ := witness
  have rowMem (i j : Fin 10) (h : 0 < a i j) : i ∈ rows := by
    exact mem_filter.mpr ⟨mem_univ _,lt_of_lt_of_le h (single_le_sum (fun k _ => Nat.zero_le (a i k)) (mem_univ j))⟩
  have colMem (i j : Fin 10) (h : 0 < a i j) : j ∈ cols := by
    exact mem_filter.mpr ⟨mem_univ _,lt_of_lt_of_le h (single_le_sum (fun k _ => Nat.zero_le (a k j)) (mem_univ i))⟩
  have colCap (j : Fin 10) : (∑ i, a i j) ≤ rows.card := by
    calc
      _ ≤ ∑ i : Fin 10, (if i ∈ rows then 1 else 0) := by
        apply sum_le_sum
        intro i _
        split_ifs with h
        · exact binary i j
        · exact Nat.le_zero.mpr (by_contra fun hh => h (rowMem i j (Nat.pos_of_ne_zero hh)))
      _ = _ := by simp
  have rowCap (i : Fin 10) : (∑ j, a i j) ≤ cols.card := by
    calc
      _ ≤ ∑ j : Fin 10, (if j ∈ cols then 1 else 0) := by
        apply sum_le_sum
        intro j _
        split_ifs with h
        · exact binary i j
        · exact Nat.le_zero.mpr (by_contra fun hh => h (colMem i j (Nat.pos_of_ne_zero hh)))
      _ = _ := by simp
  have lowerRows := (colProfile j ((mem_filter.mp (colMem i j pos)).2)).1.trans (colCap j)
  have lowerCols := (rowProfile i ((mem_filter.mp (rowMem i j pos)).2)).1.trans (rowCap i)
  have upperRows : rows.card ≤ 10 := by simpa using card_le_univ rows
  have upperCols : cols.card ≤ 10 := by simpa using card_le_univ cols
  have hrect : (∑ i, ∑ j, a i j) ≤ rows.card * cols.card := by
    calc
      _ ≤ ∑ i : Fin 10, (if i ∈ rows then cols.card else 0) := by
        apply sum_le_sum
        intro i _
        split_ifs with h
        · exact rowCap i
        · have hz : ¬ 0 < ∑ j, a i j := fun hh => h (mem_filter.mpr ⟨mem_univ _,hh⟩)
          omega
      _ = _ := by simp
  have hr := lineSum (fun i => ∑ j, a i j) s rowProfile
  have hc := lineSum (fun j => ∑ i, a i j) t colProfile
  change 16*rows.card ≤ _ at hr
  change 16*cols.card ≤ _ at hc
  rw [sum_comm] at hc
  have h := rectangle _ _ _ lowerRows upperRows lowerCols upperCols hrect
  omega

#print axioms mixedPair
end JointCutPairs
