import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7230

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((4032637318 : Nat) + (1786128663 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 14 → Nat := ![1, 7, 8, 11, 16, 19, 31, 32, 45, 49, 50, 52, 59, 62]
def missing : Fin 14 → Fin 14 → Nat := ![![0, 5, 9, 9, 17, 17, 27, 0, 41, 17, 51, 48, 51, 63], ![5, 0, 15, 15, 23, 23, 23, 39, 47, 55, 55, 55, 63, 63], ![9, 15, 0, 10, 24, 27, 27, 0, 44, 56, 58, 60, 58, 60], ![9, 15, 10, 0, 27, 27, 27, 42, 47, 51, 58, 63, 27, 63], ![17, 23, 24, 27, 0, 17, 27, 48, 60, 48, 48, 48, 58, 60], ![17, 23, 27, 27, 17, 0, 27, 51, 63, 51, 51, 55, 51, 63], ![27, 23, 27, 27, 27, 27, 0, 63, 63, 63, 63, 63, 63, 63], ![0, 39, 0, 42, 48, 51, 63, 0, 44, 48, 48, 48, 58, 60], ![41, 47, 44, 47, 60, 63, 63, 44, 0, 41, 63, 60, 63, 63], ![17, 55, 56, 51, 48, 51, 63, 48, 41, 0, 51, 48, 51, 63], ![51, 55, 58, 58, 48, 51, 63, 48, 63, 51, 0, 48, 58, 58], ![48, 55, 60, 63, 48, 55, 63, 48, 60, 48, 48, 0, 63, 60], ![51, 63, 58, 27, 58, 51, 63, 58, 63, 51, 58, 63, 0, 63], ![63, 63, 60, 63, 60, 63, 63, 60, 63, 63, 58, 60, 63, 0]]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem inside : ∀ i : Fin 14, label (pt (positive i)) := by
  unfold label
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem apart : ∀ i j : Fin 14, i ≠ j →
    ¬label (pt (missing i j)) ∧ ∀ h : Fin 6, pt (missing i j) h = pt (positive i) h ∨ pt (missing i j) h = pt (positive j) h := by
  unfold label
  decide +kernel

end PEqualNP.Outside.L_lib_7230

open PEqualNP.Outside.L_lib_7230 in
theorem PEqualNP.Outside.L_lib_7230 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 13 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((4032637318 : Nat) + (1786128663 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
  intro H
  obtain ⟨cov,hsize,heq⟩ := H
  change ∀ x, label x ↔ ∃ c ∈ cov, fits c x at heq
  have select (i : Fin 14) : ∃ c : ↥cov, fits c.val (pt (positive i)) := by
    obtain ⟨c,hc,hf⟩ := (heq _).mp (inside i)
    exact ⟨⟨c,hc⟩,hf⟩
  choose g hg using select
  have inj : Function.Injective g := by
    intro i j hij
    by_contra hne
    obtain ⟨hbad,hrow⟩ := apart i j hne
    apply hbad
    apply (heq _).mpr
    refine ⟨(g i).val, (g i).property, ?_⟩
    intro h
    rcases hrow h with e | e
    · rw [e]
      exact hg i h
    · rw [e, hij]
      exact hg j h
  have bound := Fintype.card_le_of_injective g inj
  simp only [Fintype.card_fin, Fintype.card_coe] at bound
  omega
