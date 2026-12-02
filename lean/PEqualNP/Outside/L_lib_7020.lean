import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7020

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((3219351441 : Nat) + (348046985 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 16 → Nat := ![4, 7, 13, 14, 16, 22, 26, 28, 31, 32, 35, 41, 47, 49, 50, 52]
def missing : Fin 16 → Fin 16 → Nat := ![![0, 6, 12, 12, 20, 20, 30, 20, 30, 36, 38, 45, 45, 48, 54, 36], ![6, 0, 15, 15, 20, 6, 30, 30, 15, 38, 3, 45, 15, 37, 54, 54], ![12, 15, 0, 15, 20, 30, 30, 12, 15, 45, 45, 45, 45, 61, 63, 61], ![12, 15, 15, 0, 30, 30, 30, 30, 30, 44, 43, 45, 15, 63, 62, 62], ![20, 20, 20, 30, 0, 20, 18, 20, 30, 48, 48, 57, 63, 48, 48, 48], ![20, 6, 30, 30, 20, 0, 30, 30, 30, 54, 54, 63, 63, 54, 54, 54], ![30, 30, 30, 30, 18, 30, 0, 30, 30, 56, 59, 59, 63, 59, 18, 62], ![20, 30, 12, 30, 20, 30, 30, 0, 30, 56, 63, 61, 63, 61, 62, 20], ![30, 15, 15, 30, 30, 30, 30, 30, 0, 63, 63, 63, 63, 63, 63, 63], ![36, 38, 45, 44, 48, 54, 56, 56, 63, 0, 34, 40, 45, 48, 48, 48], ![38, 3, 45, 43, 48, 54, 59, 63, 63, 34, 0, 43, 43, 33, 34, 54], ![45, 45, 45, 45, 57, 63, 59, 61, 63, 40, 43, 0, 45, 57, 59, 61], ![45, 15, 45, 15, 63, 63, 63, 63, 63, 45, 43, 45, 0, 63, 63, 63], ![48, 37, 61, 63, 48, 54, 59, 61, 63, 48, 33, 57, 63, 0, 48, 48], ![54, 54, 63, 62, 48, 54, 18, 62, 63, 48, 34, 59, 63, 48, 0, 54], ![36, 54, 61, 62, 48, 54, 62, 20, 63, 48, 54, 61, 63, 48, 54, 0]]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem inside : ∀ i : Fin 16, label (pt (positive i)) := by
  unfold label
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem apart : ∀ i j : Fin 16, i ≠ j →
    ¬label (pt (missing i j)) ∧ ∀ h : Fin 6, pt (missing i j) h = pt (positive i) h ∨ pt (missing i j) h = pt (positive j) h := by
  unfold label
  decide +kernel

end PEqualNP.Outside.L_lib_7020

open PEqualNP.Outside.L_lib_7020 in
theorem PEqualNP.Outside.L_lib_7020 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 15 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((3219351441 : Nat) + (348046985 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
  intro H
  obtain ⟨cov,hsize,heq⟩ := H
  change ∀ x, label x ↔ ∃ c ∈ cov, fits c x at heq
  have select (i : Fin 16) : ∃ c : ↥cov, fits c.val (pt (positive i)) := by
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
