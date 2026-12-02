import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7192

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((2371075165 : Nat) + (1507284874 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 14 → Nat := ![2, 13, 22, 26, 31, 35, 41, 42, 49, 50, 55, 56, 59, 62]
def missing : Fin 14 → Fin 14 → Nat := ![![0, 14, 18, 18, 30, 34, 43, 34, 51, 34, 51, 58, 58, 58], ![14, 0, 30, 30, 29, 47, 45, 47, 61, 63, 63, 61, 63, 63], ![18, 30, 0, 30, 30, 51, 63, 58, 53, 18, 23, 58, 63, 30], ![18, 30, 30, 0, 30, 58, 58, 58, 58, 58, 63, 58, 58, 58], ![30, 29, 30, 30, 0, 63, 63, 63, 63, 63, 63, 63, 63, 63], ![34, 47, 51, 58, 63, 0, 43, 43, 51, 51, 51, 58, 51, 63], ![43, 45, 63, 58, 63, 43, 0, 43, 57, 58, 63, 57, 57, 63], ![34, 47, 58, 58, 63, 43, 43, 0, 58, 58, 63, 58, 58, 58], ![51, 61, 53, 58, 63, 51, 57, 58, 0, 51, 53, 57, 57, 63], ![34, 63, 18, 58, 63, 51, 58, 58, 51, 0, 51, 58, 58, 58], ![51, 63, 23, 63, 63, 51, 63, 63, 53, 51, 0, 63, 63, 63], ![58, 61, 58, 58, 63, 58, 57, 58, 57, 58, 63, 0, 58, 58], ![58, 63, 63, 58, 63, 51, 57, 58, 57, 58, 63, 58, 0, 63], ![58, 63, 30, 58, 63, 63, 63, 58, 63, 58, 63, 58, 63, 0]]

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

end PEqualNP.Outside.L_lib_7192

open PEqualNP.Outside.L_lib_7192 in
theorem PEqualNP.Outside.L_lib_7192 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 13 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((2371075165 : Nat) + (1507284874 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
