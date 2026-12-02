import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7298

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((3332091558 : Nat) + (3731354921 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 16 → Nat := ![1, 2, 7, 11, 19, 20, 30, 32, 35, 37, 42, 47, 49, 54, 59, 60]
def missing : Fin 16 → Fin 16 → Nat := ![![0, 3, 3, 3, 3, 21, 29, 33, 33, 33, 43, 43, 33, 55, 51, 61], ![3, 0, 6, 3, 18, 22, 22, 34, 34, 39, 34, 43, 51, 38, 51, 56], ![3, 6, 0, 3, 3, 22, 22, 39, 39, 39, 43, 39, 55, 55, 55, 61], ![3, 3, 3, 0, 27, 29, 27, 43, 43, 43, 43, 43, 51, 55, 43, 61], ![3, 18, 3, 27, 0, 22, 27, 51, 51, 55, 51, 55, 51, 55, 51, 61], ![21, 22, 22, 29, 22, 0, 28, 52, 55, 52, 56, 61, 52, 52, 61, 52], ![29, 22, 22, 27, 27, 28, 0, 56, 55, 61, 14, 14, 61, 22, 27, 28], ![33, 34, 39, 43, 51, 52, 56, 0, 34, 36, 34, 43, 33, 52, 56, 56], ![33, 34, 39, 43, 51, 55, 55, 34, 0, 39, 43, 43, 51, 55, 51, 61], ![33, 39, 39, 43, 55, 52, 61, 36, 39, 0, 43, 39, 33, 55, 61, 61], ![43, 34, 43, 43, 51, 56, 14, 34, 43, 43, 0, 43, 56, 38, 43, 56], ![43, 43, 39, 43, 55, 61, 14, 43, 43, 39, 43, 0, 61, 55, 43, 61], ![33, 51, 55, 51, 51, 52, 61, 33, 51, 33, 56, 61, 0, 55, 51, 61], ![55, 38, 55, 55, 55, 52, 22, 52, 55, 55, 38, 55, 55, 0, 55, 52], ![51, 51, 55, 43, 51, 61, 27, 56, 51, 61, 43, 43, 51, 55, 0, 61], ![61, 56, 61, 61, 61, 52, 28, 56, 61, 61, 56, 61, 61, 52, 61, 0]]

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

end PEqualNP.Outside.L_lib_7298

open PEqualNP.Outside.L_lib_7298 in
theorem PEqualNP.Outside.L_lib_7298 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 15 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((3332091558 : Nat) + (3731354921 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
