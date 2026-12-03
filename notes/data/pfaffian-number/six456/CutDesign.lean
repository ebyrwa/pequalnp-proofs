import Mathlib

/- A board has sixteen column labels. The first fifteen covectors have two minus
   signs and the last is all ones. Ordinary integer dot products determine raw supports. -/
namespace CutDesign
open Finset
abbrev I := Fin 16
abbrev Pos := Fin 6
set_option maxRecDepth 16000
set_option maxHeartbeats 1000000
def column : I → Pos → ℤ := ![![1,1,1,1,1,(-1)],![1,1,1,1,(-1),1],![1,1,1,(-1),1,1],![1,1,1,(-1),(-1),(-1)],![1,1,(-1),1,1,1],![1,1,(-1),1,(-1),(-1)],![1,1,(-1),(-1),1,(-1)],![1,1,(-1),(-1),(-1),1],![1,(-1),1,1,1,1],![1,(-1),1,1,(-1),(-1)],![1,(-1),1,(-1),1,(-1)],![1,(-1),1,(-1),(-1),1],![1,(-1),(-1),1,1,(-1)],![1,(-1),(-1),1,(-1),1],![1,(-1),(-1),(-1),1,1],![1,(-1),(-1),(-1),(-1),(-1)]]
def cut : I → Pos → ℤ := ![![(-1),(-1),1,1,1,1],![(-1),1,(-1),1,1,1],![(-1),1,1,(-1),1,1],![(-1),1,1,1,(-1),1],![(-1),1,1,1,1,(-1)],![1,(-1),(-1),1,1,1],![1,(-1),1,(-1),1,1],![1,(-1),1,1,(-1),1],![1,(-1),1,1,1,(-1)],![1,1,(-1),(-1),1,1],![1,1,(-1),1,(-1),1],![1,1,(-1),1,1,(-1)],![1,1,1,(-1),(-1),1],![1,1,1,(-1),1,(-1)],![1,1,1,1,(-1),(-1)],![1,1,1,1,1,1]]
def masks : I → ℕ := ![33256,36376,45604,54338,59521,28952,19748,11074,6017,17108,9394,6257,6286,9293,16939,33047]
def A (b i : I) : ℕ := if (masks b).testBit i.val then 1 else 0
def raw (x : I → ℕ) (b : I) := ∑ i, A b i * x i

theorem actual_support : ∀ b i, A b i = (if (∑ j, cut b j * column i j) = 0 then 0 else 1) := by decide +kernel
theorem col_degree : ∀ i, ∑ b, A b i = 6 := by decide +kernel
theorem gram : ∀ i j, ∑ b, A b i * A b j = (if i=j then 4 else 0) + 2 := by decide +kernel

theorem raw_total (x : I → ℕ) : ∑ b, raw x b = 6 * ∑ i, x i := by
  unfold raw
  rw [Finset.sum_comm, Finset.mul_sum]
  simp_rw [← Finset.sum_mul, col_degree]

theorem point_total (x : I → ℕ) (i : I) :
    ∑ b, A b i * raw x b = 4*x i + 2*∑ j, x j := by
  simp only [raw, Finset.mul_sum, ← mul_assoc]
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_mul, gram, add_mul, Finset.sum_add_distrib]
  simp [ite_mul]

def sixDemand (b : I) : ℕ := if b=15 then 0 else 182

theorem six_board_margin (x : I → ℕ) (h : ∀ b, sixDemand b ≤ raw x b) :
    456 ≤ ∑ i, x i := by
  have tot := raw_total x
  have hd : ∑ b, sixDemand b = 2730 := by decide +kernel
  have hs := Finset.sum_le_sum (s := (Finset.univ : Finset I)) (fun b _ => h b)
  by_contra! small
  have ht : (∑ i, x i) = 455 := by omega
  have heq : ∀ b, raw x b = sixDemand b := by
    intro b
    by_contra! bad
    have strict := Finset.sum_lt_sum (s := (Finset.univ : Finset I)) (fun i _ => h i)
        ⟨b, Finset.mem_univ _, lt_of_le_of_ne (h b) (Ne.symm bad)⟩
    omega
  have target : (∑ b, A b 3 * sixDemand b) = 1092 := by decide +kernel
  have inc := point_total x 3
  simp_rw [heq] at inc
  omega

theorem four_board_margin (x : I → ℕ) (h : ∀ b, 41 ≤ raw x b) :
    111 ≤ ∑ i, x i := by
  by_contra! small
  have each (i : I) : 7 ≤ x i := by
    have low := Finset.sum_le_sum (s := (Finset.univ : Finset I))
        (fun b _ => Nat.mul_le_mul_left (A b i) (h b))
    rw [← Finset.sum_mul, col_degree, point_total] at low
    omega
  have hs := Finset.sum_le_sum (s := (Finset.univ : Finset I)) (fun i _ => each i)
  simp at hs
  omega

#print axioms actual_support
#print axioms four_board_margin
#print axioms six_board_margin
end CutDesign
