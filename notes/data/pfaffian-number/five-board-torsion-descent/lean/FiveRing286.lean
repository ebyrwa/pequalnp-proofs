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


namespace CutDesign
open Finset
set_option maxRecDepth 80000
set_option maxHeartbeats 4000000

def demand286 (b : I) : ℕ := if b=15 then 70 else 109
def base286 (i : I) : ℕ := if A 15 i=0 then 21 else 12

theorem base_size : ∑ i, base286 i = 282 := by decide +kernel
theorem base_cuts : ∀ b, b≠15 → raw base286 b = 108 := by decide +kernel
theorem point_bound : ∀ i, 4*(base286 i-1)+2*285 < ∑ b, A b i*demand286 b := by decide +kernel
theorem three_miss : ∀ a c d : I, ∃ b : I, b≠15 ∧ A b a=0 ∧ A b c=0 ∧ A b d=0 := by decide +kernel

theorem subset_three (s : Finset I) (h : s.card ≤ 3) :
    ∃ a b c : I, s ⊆ {a,b,c} := by
  by_cases h1 : s.card ≤ 1
  · obtain ⟨a,ha⟩ := Finset.card_le_one_iff_subset_singleton.mp h1
    exact ⟨a,a,a,by simpa using ha⟩
  by_cases h2 : s.card=2
  · obtain ⟨a,b,_,rfl⟩ := Finset.card_eq_two.mp h2
    exact ⟨a,b,b,by simp⟩
  · obtain ⟨a,b,c,_,_,_,rfl⟩ := Finset.card_eq_three.mp (show s.card=3 by omega)
    exact ⟨a,b,c,by simp⟩

theorem five_board_margin_286 (x : I → ℕ) (h : ∀ b, demand286 b ≤ raw x b) :
    286 ≤ ∑ i, x i := by
  by_contra! small
  have floorbound (i : I) : base286 i ≤ x i := by
    have low := Finset.sum_le_sum (s := (univ : Finset I))
      (fun b _ => Nat.mul_le_mul_left (A b i) (h b))
    rw [point_total] at low
    have p := point_bound i
    omega
  let y := fun i => x i - base286 i
  have parts (i : I) : base286 i + y i = x i := by
    have hi:=floorbound i
    dsimp [y]; omega
  have hs : (∑ i, base286 i) + (∑ i, y i) = ∑ i, x i := by
    rw [←Finset.sum_add_distrib]
    simp_rw [parts]
  have sy : (∑ i, y i) ≤ 3 := by rw [base_size] at hs; omega
  let supp : Finset I := univ.filter (fun i=>y i≠0)
  have size : supp.card ≤ ∑ i, y i := by
    dsimp [supp]
    rw [Finset.card_filter]
    apply Finset.sum_le_sum
    intro i _
    split <;> omega
  obtain ⟨a,c,d,sub⟩ := subset_three supp (by omega)
  obtain ⟨b,hb,ha,hc,hd⟩ := three_miss a c d
  have miss : raw y b=0 := by
    unfold raw
    apply Finset.sum_eq_zero
    intro i _
    by_cases hy : y i=0
    · simp [hy]
    · have mem : i ∈ supp := by simp [supp,hy]
      have hit:=sub mem
      simp only [Finset.mem_insert, Finset.mem_singleton] at hit
      rcases hit with rfl|rfl|rfl <;> simp_all
  have addition : raw base286 b+raw y b=raw x b := by
    unfold raw
    rw [←Finset.sum_add_distrib]
    simp_rw [←Nat.mul_add,parts]
  have a1:=base_cuts b hb
  have a2:=h b
  simp [demand286,hb] at a2
  omega
#print axioms five_board_margin_286
end CutDesign
