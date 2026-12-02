import PEqualNP.Defs

namespace PEqualNP.Outside.L_lib_7314

def pt (p : Nat) (i : Fin 6) : Bool := p.testBit i.val
def label (a : Fin 6 → Bool) : Prop :=
  Nat.testBit ((2792324703 : Nat) + (2131349562 : Nat) * 4294967296) (∑ i : Fin 6, if a i then 2 ^ (i : Nat) else 0) = true
def fits (cube : Fin 6 → Fin 3) (x : Fin 6 → Bool) : Prop :=
  ∀ i, cube i = 2 ∨ cube i = (if x i then 1 else 0)
def positive : Fin 15 → Nat := ![0, 11, 13, 14, 21, 22, 26, 31, 35, 37, 47, 48, 59, 61, 62]
def missing : Fin 15 → Fin 15 → Nat := ![![0, 8, 8, 8, 20, 20, 24, 30, 34, 32, 45, 32, 50, 53, 54], ![8, 0, 15, 15, 27, 30, 27, 27, 43, 45, 43, 50, 43, 63, 63], ![8, 15, 0, 15, 5, 30, 30, 15, 45, 45, 45, 53, 63, 45, 63], ![8, 15, 15, 0, 30, 30, 30, 30, 43, 45, 15, 54, 63, 63, 30], ![20, 27, 5, 30, 0, 23, 30, 23, 55, 53, 63, 53, 63, 53, 63], ![20, 30, 30, 30, 23, 0, 30, 30, 55, 55, 63, 54, 63, 63, 54], ![24, 27, 30, 30, 30, 30, 0, 30, 50, 63, 63, 50, 27, 63, 30], ![30, 27, 15, 30, 23, 30, 30, 0, 63, 63, 63, 63, 63, 63, 63], ![34, 43, 45, 43, 55, 55, 50, 63, 0, 39, 43, 50, 43, 63, 63], ![32, 45, 45, 45, 53, 55, 63, 63, 39, 0, 45, 53, 63, 53, 63], ![45, 43, 45, 15, 63, 63, 63, 63, 43, 45, 0, 63, 63, 63, 63], ![32, 50, 53, 54, 53, 54, 50, 63, 50, 53, 63, 0, 50, 53, 54], ![50, 43, 63, 63, 63, 63, 27, 63, 43, 63, 63, 50, 0, 63, 63], ![53, 63, 45, 63, 53, 63, 63, 63, 63, 53, 63, 53, 63, 0, 63], ![54, 63, 63, 30, 63, 54, 30, 63, 63, 63, 63, 54, 63, 63, 0]]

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

end PEqualNP.Outside.L_lib_7314

open PEqualNP.Outside.L_lib_7314 in
theorem PEqualNP.Outside.L_lib_7314 : ¬ (let code : (Fin 6 → Bool) → Nat := fun x => ∑ i : Fin 6, if x i then 2 ^ (i : Nat) else 0; ∃ cover : Finset (Fin 6 → Fin 3), cover.card ≤ 14 ∧ ∀ x : Fin 6 → Bool, (Nat.testBit ((2792324703 : Nat) + (2131349562 : Nat) * 4294967296) (code x) = true ↔ ∃ cube ∈ cover, ∀ i : Fin 6, cube i = (2 : Fin 3) ∨ cube i = (if x i then 1 else 0))) := by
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
