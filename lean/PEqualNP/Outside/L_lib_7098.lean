import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7098

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((1945804641 : Nat) + (3784452793 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 17 → Nat := ![0, 5, 6, 10, 12, 15, 19, 20, 25, 35, 36, 41, 49, 55, 56, 61, 62]
def missing : Fin 17 → Fin 17 → Nat := ![![0, 4, 4, 2, 4, 14, 18, 16, 16, 34, 4, 40, 48, 54, 48, 60, 60], ![4, 0, 7, 14, 13, 13, 7, 4, 13, 33, 4, 33, 53, 53, 60, 53, 60], ![4, 7, 0, 14, 14, 14, 18, 4, 31, 38, 38, 47, 54, 54, 60, 60, 54], ![2, 14, 14, 0, 14, 14, 27, 26, 27, 42, 46, 42, 59, 59, 58, 60, 58], ![4, 13, 14, 14, 0, 14, 31, 4, 13, 47, 44, 44, 60, 60, 60, 60, 60], ![14, 13, 14, 14, 14, 0, 31, 31, 31, 47, 47, 47, 59, 47, 60, 47, 47], ![18, 7, 18, 27, 31, 31, 0, 18, 27, 51, 54, 59, 51, 51, 59, 59, 59], ![16, 4, 4, 26, 4, 31, 18, 0, 16, 54, 4, 60, 53, 54, 60, 60, 60], ![16, 13, 31, 27, 13, 31, 27, 16, 0, 59, 60, 57, 57, 59, 57, 57, 60], ![34, 33, 38, 42, 47, 47, 51, 54, 59, 0, 38, 33, 51, 51, 59, 59, 59], ![4, 4, 38, 46, 44, 47, 54, 4, 60, 38, 0, 44, 53, 54, 60, 60, 60], ![40, 33, 47, 42, 44, 47, 59, 60, 57, 33, 44, 0, 57, 59, 57, 57, 60], ![48, 53, 54, 59, 60, 59, 51, 53, 57, 51, 53, 57, 0, 53, 57, 57, 60], ![54, 53, 54, 59, 60, 47, 51, 54, 59, 51, 54, 59, 53, 0, 60, 53, 54], ![48, 60, 60, 58, 60, 60, 59, 60, 57, 59, 60, 57, 57, 60, 0, 60, 60], ![60, 53, 60, 60, 60, 47, 59, 60, 57, 59, 60, 57, 57, 53, 60, 0, 60], ![60, 60, 54, 58, 60, 47, 59, 60, 60, 59, 60, 60, 60, 54, 60, 60, 0]]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem inside : ∀ i : Fin 17, label (pt (positive i)) := by
  unfold label
  decide +kernel

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem apart : ∀ i j : Fin 17, i ≠ j →
    ¬label (pt (missing i j)) ∧ ∀ h : Fin 6, pt (missing i j) h = pt (positive i) h ∨ pt (missing i j) h = pt (positive j) h := by
  unfold label
  decide +kernel

end PEqualNP.Outside.L_lib_7098

open PEqualNP.Outside.L_lib_7098 in
theorem PEqualNP.Outside.L_lib_7098 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 16 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((1945804641 : Nat) + (3784452793 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
  intro H
  obtain ⟨cov,hsize,heq⟩ := H
  change ∀ x, label x ↔ ∃ c ∈ cov, fits c x at heq
  have select (i : Fin 17) : ∃ c : ↥cov, fits c.val (pt (positive i)) := by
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
