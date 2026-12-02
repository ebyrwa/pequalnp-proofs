import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7056

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((3980653890 : Nat) + (3374205621 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 15 → Nat := ![1, 12, 16, 22, 26, 29, 32, 39, 43, 46, 49, 50, 52, 56, 63]
def missing : Fin 15 → Fin 15 → Nat := ![![0, 9, 0, 23, 25, 25, 33, 35, 35, 47, 33, 48, 53, 57, 61], ![9, 0, 28, 28, 28, 28, 44, 47, 47, 44, 61, 60, 60, 60, 61], ![0, 28, 0, 20, 18, 28, 48, 55, 58, 60, 48, 48, 48, 48, 61], ![23, 28, 20, 0, 18, 28, 54, 55, 58, 54, 55, 54, 54, 60, 55], ![25, 28, 18, 18, 0, 28, 58, 58, 58, 58, 58, 58, 60, 58, 58], ![25, 28, 28, 28, 28, 0, 61, 61, 61, 61, 61, 61, 61, 61, 61], ![33, 44, 48, 54, 58, 61, 0, 38, 42, 44, 48, 48, 48, 48, 61], ![35, 47, 55, 55, 58, 61, 38, 0, 47, 47, 55, 55, 55, 61, 55], ![35, 47, 58, 58, 58, 61, 42, 47, 0, 47, 57, 58, 61, 58, 47], ![47, 44, 60, 54, 58, 61, 44, 47, 47, 0, 61, 58, 60, 60, 47], ![33, 61, 48, 55, 58, 61, 48, 55, 57, 61, 0, 48, 53, 57, 61], ![48, 60, 48, 54, 58, 61, 48, 55, 58, 58, 48, 0, 54, 58, 58], ![53, 60, 48, 54, 60, 61, 48, 55, 61, 60, 53, 54, 0, 60, 61], ![57, 60, 48, 60, 58, 61, 48, 61, 58, 60, 57, 58, 60, 0, 61], ![61, 61, 61, 55, 58, 61, 61, 55, 47, 47, 61, 58, 61, 61, 0]]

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

end PEqualNP.Outside.L_lib_7056

open PEqualNP.Outside.L_lib_7056 in
theorem PEqualNP.Outside.L_lib_7056 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 14 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((3980653890 : Nat) + (3374205621 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
