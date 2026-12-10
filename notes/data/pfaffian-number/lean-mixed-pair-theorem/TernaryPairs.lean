import MixedPairs
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

namespace JointCutPairs
open Finset
abbrev Site := Fin 6
abbrev Vec := Site → ZMod 3
def balanced : Fin 10 → Vec := ![![1,1,1,2,2,2],![1,1,2,1,2,2],![1,1,2,2,1,2],![1,1,2,2,2,1],![1,2,1,1,2,2],![1,2,1,2,1,2],![1,2,1,2,2,1],![1,2,2,1,1,2],![1,2,2,1,2,1],![1,2,2,2,1,1]]
def singleton : Fin 6 → Vec := ![![1,1,1,1,1,2],![1,1,1,1,2,1],![1,1,1,2,1,1],![1,1,2,1,1,1],![1,2,1,1,1,1],![1,2,2,2,2,2]]
def ev (f v : Vec) : ZMod 3 := ∑ i, f i * v i
def hit (z : ZMod 3) : ℕ := if z = 0 then 0 else 1
def bcount (f : Vec) : ℕ := ∑ i, hit (ev f (balanced i))
def scount (f : Vec) : ℕ := ∑ i, hit (ev f (singleton i))

set_option maxRecDepth 200000
set_option maxHeartbeats 12000000

private theorem table : ∀ a b c d e f : Fin 3,
    let v : Vec := ![(a.val : ZMod 3),(b.val : ZMod 3),(c.val : ZMod 3),(d.val : ZMod 3),(e.val : ZMod 3),(f.val : ZMod 3)]
    (0 < bcount v → 4 ≤ bcount v ∧ 16 ≤ bcount v + 6*scount v) := by
  decide +kernel

theorem ternaryProfile (f : Vec) : Profile (bcount f) (scount f) := by
  let digit (x : ZMod 3) : Fin 3 := ⟨x.val,x.val_lt⟩
  have h := table (digit (f 0)) (digit (f 1)) (digit (f 2)) (digit (f 3)) (digit (f 4)) (digit (f 5))
  have heq : (![((digit (f 0)).val : ZMod 3),((digit (f 1)).val : ZMod 3),
      ((digit (f 2)).val : ZMod 3),((digit (f 3)).val : ZMod 3),
      ((digit (f 4)).val : ZMod 3),((digit (f 5)).val : ZMod 3)] : Vec) = f := by
    funext i
    fin_cases i <;> simp [digit]
  change Profile _ _ at h
  simpa only [heq] using h

def left (M : Site → Vec) (v : Vec) : Vec := fun j => ∑ i, v i * M i j
def right (M : Site → Vec) (w : Vec) : Vec := fun i => ∑ j, M i j * w j
def value (M : Site → Vec) (v w : Vec) := ev (left M v) w

theorem value_right (M : Site → Vec) (v w : Vec) : value M v w = ev (right M w) v := by
  simp only [value,ev,left,right,Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- A bilinear ternary functional hitting a balanced pair hits at least sixteen
mixed pairs among the ten balanced and six singleton projective labels. -/
theorem ternaryMixedPair (M : Site → Vec)
    (hw : ∃ i j, value M (balanced i) (balanced j) ≠ 0) :
    16 ≤ (∑ i, ∑ j, hit (value M (balanced i) (singleton j))) +
         ∑ j, ∑ i, hit (value M (singleton i) (balanced j)) := by
  apply mixedPair (fun i j => hit (value M (balanced i) (balanced j)))
  · intro i j
    unfold hit
    split <;> omega
  · obtain ⟨i,j,h⟩ := hw
    exact ⟨i,j,by simp [hit,h]⟩
  · intro i
    exact ternaryProfile (left M (balanced i))
  · intro j
    simp only [value_right]
    exact ternaryProfile (right M (balanced j))

#print axioms ternaryMixedPair
end JointCutPairs
