import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7000

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((1329299947 : Nat) + (3035309498 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 16 → Nat := ![0, 5, 6, 15, 20, 27, 30, 36, 40, 45, 48, 51, 54, 58, 60, 63]
def missing : Fin 16 → Fin 16 → Nat := ![![0, 4, 4, 14, 4, 18, 28, 32, 32, 44, 32, 50, 52, 56, 56, 62], ![4, 0, 4, 13, 4, 31, 31, 4, 44, 13, 52, 23, 52, 62, 52, 47], ![4, 4, 0, 14, 22, 31, 22, 38, 46, 47, 52, 50, 38, 62, 62, 62], ![14, 13, 14, 0, 31, 31, 31, 47, 47, 47, 62, 59, 62, 62, 62, 47], ![4, 4, 22, 31, 0, 31, 28, 52, 56, 52, 52, 52, 52, 62, 52, 62], ![18, 31, 31, 31, 31, 0, 31, 62, 59, 59, 59, 59, 62, 59, 62, 59], ![28, 31, 22, 31, 28, 31, 0, 62, 62, 62, 62, 62, 62, 62, 62, 62], ![32, 4, 38, 47, 52, 62, 62, 0, 44, 44, 52, 52, 52, 62, 52, 62], ![32, 44, 46, 47, 56, 59, 62, 44, 0, 44, 56, 59, 62, 56, 56, 62], ![44, 13, 47, 47, 52, 59, 62, 44, 44, 0, 57, 59, 62, 62, 44, 47], ![32, 52, 52, 62, 52, 59, 62, 52, 56, 57, 0, 50, 52, 56, 56, 62], ![50, 23, 50, 59, 52, 59, 62, 52, 59, 59, 50, 0, 50, 59, 62, 59], ![52, 52, 38, 62, 52, 62, 62, 52, 62, 62, 52, 50, 0, 62, 62, 62], ![56, 62, 62, 62, 62, 59, 62, 62, 56, 62, 56, 59, 62, 0, 62, 62], ![56, 52, 62, 62, 52, 62, 62, 52, 56, 44, 56, 62, 62, 62, 0, 62], ![62, 47, 62, 47, 62, 59, 62, 62, 62, 47, 62, 59, 62, 62, 62, 0]]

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

end PEqualNP.Outside.L_lib_7000

open PEqualNP.Outside.L_lib_7000 in
theorem PEqualNP.Outside.L_lib_7000 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 15 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((1329299947 : Nat) + (3035309498 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
