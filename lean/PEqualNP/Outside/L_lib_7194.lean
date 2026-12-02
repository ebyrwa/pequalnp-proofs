import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7194

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((3393510739 : Nat) + (1509092235 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 14 → Nat := ![1, 4, 10, 22, 25, 31, 35, 40, 45, 46, 49, 55, 59, 60]
def missing : Fin 14 → Fin 14 → Nat := ![![0, 5, 9, 23, 17, 29, 3, 9, 37, 44, 17, 51, 57, 61], ![5, 0, 2, 20, 29, 29, 38, 44, 44, 44, 48, 38, 63, 44], ![9, 2, 0, 26, 26, 26, 42, 42, 44, 42, 58, 63, 58, 58], ![23, 20, 26, 0, 29, 23, 51, 58, 63, 38, 51, 23, 63, 28], ![17, 29, 26, 29, 0, 29, 57, 57, 61, 63, 57, 63, 57, 61], ![29, 29, 26, 23, 29, 0, 63, 63, 63, 63, 63, 63, 63, 63], ![3, 38, 42, 51, 57, 63, 0, 42, 37, 42, 51, 51, 51, 63], ![9, 44, 42, 58, 57, 63, 42, 0, 44, 44, 57, 63, 58, 44], ![37, 44, 44, 63, 61, 63, 37, 44, 0, 44, 61, 63, 63, 61], ![44, 44, 42, 38, 63, 63, 42, 44, 44, 0, 63, 63, 63, 44], ![17, 48, 58, 51, 57, 63, 51, 57, 61, 63, 0, 51, 57, 61], ![51, 38, 63, 23, 63, 63, 51, 63, 63, 63, 51, 0, 63, 63], ![57, 63, 58, 63, 57, 63, 51, 58, 63, 63, 57, 63, 0, 63], ![61, 44, 58, 28, 61, 63, 63, 44, 61, 44, 61, 63, 63, 0]]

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

end PEqualNP.Outside.L_lib_7194

open PEqualNP.Outside.L_lib_7194 in
theorem PEqualNP.Outside.L_lib_7194 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 13 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((3393510739 : Nat) + (1509092235 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
