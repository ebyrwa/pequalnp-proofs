import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7036

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((1612166926 : Nat) + (4213816847 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 15 → Nat := ![3, 9, 15, 17, 18, 20, 29, 30, 32, 42, 44, 51, 53, 56, 63]
def missing : Fin 15 → Fin 15 → Nat := ![![0, 11, 11, 19, 19, 23, 31, 31, 0, 11, 46, 19, 55, 58, 55], ![11, 0, 11, 25, 27, 28, 25, 31, 40, 40, 40, 49, 49, 40, 31], ![11, 11, 0, 31, 31, 31, 31, 31, 46, 46, 46, 55, 55, 58, 31], ![19, 25, 31, 0, 19, 21, 25, 31, 49, 58, 52, 49, 49, 49, 55], ![19, 27, 31, 19, 0, 22, 31, 26, 50, 58, 58, 50, 55, 58, 58], ![23, 28, 31, 21, 22, 0, 28, 28, 52, 58, 52, 55, 52, 52, 55], ![31, 25, 31, 25, 31, 28, 0, 31, 52, 58, 28, 55, 21, 28, 31], ![31, 31, 31, 31, 26, 28, 31, 0, 58, 58, 46, 58, 55, 58, 31], ![0, 40, 46, 49, 50, 52, 52, 58, 0, 40, 40, 50, 52, 40, 58], ![11, 40, 46, 58, 58, 58, 58, 58, 40, 0, 46, 58, 58, 58, 58], ![46, 40, 46, 52, 58, 52, 28, 46, 40, 46, 0, 58, 52, 40, 46], ![19, 49, 55, 49, 50, 55, 55, 58, 50, 58, 58, 0, 55, 58, 55], ![55, 49, 55, 49, 55, 52, 21, 55, 52, 58, 52, 55, 0, 52, 55], ![58, 40, 58, 49, 58, 52, 28, 58, 40, 58, 40, 58, 52, 0, 58], ![55, 31, 31, 55, 58, 55, 31, 31, 58, 58, 46, 55, 55, 58, 0]]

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

end PEqualNP.Outside.L_lib_7036

open PEqualNP.Outside.L_lib_7036 in
theorem PEqualNP.Outside.L_lib_7036 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 14 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((1612166926 : Nat) + (4213816847 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
