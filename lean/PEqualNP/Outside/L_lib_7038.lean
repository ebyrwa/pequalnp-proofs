import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7038

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((3723238612 : Nat) + (2602155437 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 14 → Nat := ![2, 4, 7, 11, 19, 21, 24, 32, 35, 37, 44, 52, 57, 63]
def missing : Fin 14 → Fin 14 → Nat := ![![0, 0, 3, 3, 3, 20, 16, 0, 3, 38, 46, 54, 58, 62], ![0, 0, 5, 15, 20, 20, 20, 36, 38, 36, 36, 36, 61, 62], ![3, 5, 0, 15, 3, 5, 29, 38, 3, 5, 46, 55, 61, 55], ![3, 15, 15, 0, 3, 29, 25, 41, 3, 41, 46, 62, 41, 15], ![3, 20, 3, 3, 0, 17, 25, 50, 3, 55, 62, 55, 49, 55], ![20, 20, 5, 29, 17, 0, 29, 53, 55, 53, 61, 53, 61, 61], ![16, 20, 29, 25, 25, 29, 0, 16, 58, 61, 8, 20, 25, 62], ![0, 36, 38, 41, 50, 53, 16, 0, 33, 36, 36, 36, 49, 62], ![3, 38, 3, 3, 3, 55, 58, 33, 0, 33, 46, 55, 49, 55], ![38, 36, 5, 41, 55, 53, 61, 36, 33, 0, 36, 53, 61, 61], ![46, 36, 46, 46, 62, 61, 8, 36, 46, 36, 0, 36, 61, 62], ![54, 36, 55, 62, 55, 53, 20, 36, 55, 53, 36, 0, 61, 62], ![58, 61, 61, 41, 49, 61, 25, 49, 49, 61, 61, 61, 0, 61], ![62, 62, 55, 15, 55, 61, 62, 62, 55, 61, 62, 62, 61, 0]]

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

end PEqualNP.Outside.L_lib_7038

open PEqualNP.Outside.L_lib_7038 in
theorem PEqualNP.Outside.L_lib_7038 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 13 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((3723238612 : Nat) + (2602155437 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
