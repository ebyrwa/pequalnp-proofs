import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7196

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((1707448052 : Nat) + (1520671689 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 16 → Nat := ![5, 9, 10, 12, 15, 23, 24, 29, 30, 35, 38, 40, 48, 53, 59, 60]
def missing : Fin 16 → Fin 16 → Nat := ![![0, 13, 14, 13, 13, 21, 28, 21, 31, 37, 37, 45, 52, 37, 63, 61], ![13, 0, 11, 13, 13, 31, 25, 25, 31, 33, 46, 8, 56, 61, 27, 61], ![14, 11, 0, 14, 14, 31, 8, 31, 14, 42, 46, 42, 58, 63, 58, 58], ![13, 13, 14, 0, 14, 31, 28, 28, 28, 46, 46, 8, 56, 61, 63, 28], ![13, 13, 14, 14, 0, 31, 31, 31, 31, 11, 46, 46, 63, 63, 63, 63], ![21, 31, 31, 31, 31, 0, 31, 31, 31, 51, 54, 63, 54, 21, 63, 63], ![28, 25, 8, 28, 31, 31, 0, 28, 28, 58, 58, 56, 56, 61, 58, 56], ![21, 25, 31, 28, 31, 31, 28, 0, 31, 63, 63, 61, 61, 61, 63, 61], ![31, 31, 14, 28, 31, 31, 28, 31, 0, 63, 54, 58, 58, 63, 63, 28], ![37, 33, 42, 46, 11, 51, 58, 63, 63, 0, 34, 42, 51, 51, 51, 63], ![37, 46, 46, 46, 46, 54, 58, 63, 54, 34, 0, 46, 54, 54, 63, 54], ![45, 8, 42, 8, 46, 63, 56, 61, 58, 42, 46, 0, 56, 61, 58, 56], ![52, 56, 58, 56, 63, 54, 56, 61, 58, 51, 54, 56, 0, 52, 58, 56], ![37, 61, 63, 61, 63, 21, 61, 61, 63, 51, 54, 61, 52, 0, 63, 61], ![63, 27, 58, 63, 63, 63, 58, 63, 63, 51, 63, 58, 58, 63, 0, 63], ![61, 61, 58, 28, 63, 63, 56, 61, 28, 63, 54, 56, 56, 61, 63, 0]]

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

end PEqualNP.Outside.L_lib_7196

open PEqualNP.Outside.L_lib_7196 in
theorem PEqualNP.Outside.L_lib_7196 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 15 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((1707448052 : Nat) + (1520671689 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
