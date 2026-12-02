import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7312

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((2144543564 : Nat) + (1703612203 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 14 → Nat := ![3, 6, 8, 13, 17, 23, 27, 28, 32, 37, 43, 51, 61, 62]
def missing : Fin 14 → Fin 14 → Nat := ![![0, 7, 11, 15, 19, 19, 19, 31, 34, 39, 11, 19, 63, 63], ![7, 0, 14, 15, 21, 7, 31, 14, 38, 39, 47, 54, 63, 54], ![11, 14, 0, 12, 1, 31, 11, 12, 0, 45, 11, 59, 60, 60], ![15, 15, 12, 0, 21, 31, 31, 12, 45, 45, 47, 63, 45, 63], ![19, 21, 1, 21, 0, 21, 19, 21, 1, 53, 59, 19, 57, 63], ![19, 7, 31, 31, 21, 0, 31, 31, 54, 53, 63, 19, 63, 63], ![19, 31, 11, 31, 19, 31, 0, 31, 59, 63, 59, 59, 63, 63], ![31, 14, 12, 12, 21, 31, 31, 0, 60, 60, 63, 63, 60, 60], ![34, 38, 0, 45, 1, 54, 59, 60, 0, 36, 34, 50, 60, 60], ![39, 39, 45, 45, 53, 53, 63, 60, 36, 0, 47, 53, 53, 63], ![11, 47, 11, 47, 59, 63, 59, 63, 34, 47, 0, 59, 63, 63], ![19, 54, 59, 63, 19, 19, 59, 63, 50, 53, 59, 0, 63, 63], ![63, 63, 60, 45, 57, 63, 63, 60, 60, 53, 63, 63, 0, 63], ![63, 54, 60, 63, 63, 63, 63, 60, 60, 63, 63, 63, 63, 0]]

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

end PEqualNP.Outside.L_lib_7312

open PEqualNP.Outside.L_lib_7312 in
theorem PEqualNP.Outside.L_lib_7312 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 13 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((2144543564 : Nat) + (1703612203 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
