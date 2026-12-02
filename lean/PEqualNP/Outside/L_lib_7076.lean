import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7076

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((2339219502 : Nat) + (2429132657 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 15 → Nat := ![1, 2, 11, 13, 16, 21, 22, 25, 32, 37, 38, 42, 51, 60, 63]
def missing : Fin 15 → Fin 15 → Nat := ![![0, 0, 9, 9, 17, 17, 23, 17, 33, 33, 39, 35, 49, 61, 61], ![0, 0, 10, 14, 0, 23, 6, 26, 34, 39, 34, 34, 50, 62, 62], ![9, 10, 0, 9, 26, 29, 30, 9, 35, 45, 46, 10, 59, 62, 59], ![9, 14, 9, 0, 29, 29, 30, 29, 45, 45, 46, 46, 61, 61, 61], ![17, 0, 26, 29, 0, 20, 20, 17, 0, 53, 52, 58, 50, 56, 62], ![17, 23, 29, 29, 20, 0, 23, 29, 53, 53, 53, 62, 53, 61, 61], ![23, 6, 30, 30, 20, 23, 0, 30, 52, 53, 6, 62, 50, 62, 62], ![17, 26, 9, 29, 17, 29, 30, 0, 57, 61, 62, 59, 59, 61, 61], ![33, 34, 35, 45, 0, 53, 52, 57, 0, 33, 34, 34, 50, 56, 62], ![33, 39, 45, 45, 53, 53, 53, 61, 33, 0, 39, 46, 53, 61, 61], ![39, 34, 46, 46, 52, 53, 6, 62, 34, 39, 0, 46, 50, 62, 62], ![35, 34, 10, 46, 58, 62, 62, 59, 34, 46, 46, 0, 59, 62, 62], ![49, 50, 59, 61, 50, 53, 50, 59, 50, 53, 50, 59, 0, 62, 59], ![61, 62, 62, 61, 56, 61, 62, 61, 56, 61, 62, 62, 62, 0, 62], ![61, 62, 59, 61, 62, 61, 62, 61, 62, 61, 62, 62, 59, 62, 0]]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem inside : ∀ i : Fin 15, label (pt (positive i)) := by
  unfold label
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem apart : ∀ i j : Fin 15, i ≠ j →
    ¬label (pt (missing i j)) ∧ ∀ h : Fin 6, pt (missing i j) h = pt (positive i) h ∨ pt (missing i j) h = pt (positive j) h := by
  unfold label
  decide +kernel

end PEqualNP.Outside.L_lib_7076

open PEqualNP.Outside.L_lib_7076 in
theorem PEqualNP.Outside.L_lib_7076 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 14 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((2339219502 : Nat) + (2429132657 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
  intro H
  obtain ⟨cov,hsize,heq⟩ := H
  change ∀ x, label x ↔ ∃ c ∈ cov, fits c x at heq
  have select (i : Fin 15) : ∃ c : ↥cov, fits c.val (pt (positive i)) := by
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
