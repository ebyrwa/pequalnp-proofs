import Mathlib.RingTheory.Ideal.Maximal
import Mathlib.LinearAlgebra.Pi

namespace SignedDeterminants

variable {R M ι : Type*} [CommRing R] [AddCommGroup M] [Module R M]

/-- Scalars for which a scaled target belongs to the proposed support span. -/
def targetIdeal (S : Submodule R M) (u : M) : Ideal R where
  carrier := {a : R | a • u ∈ S}
  zero_mem' := by simp
  add_mem' := by
    intro x y hx hy
    change (x+y) • u ∈ S
    rw [add_smul]
    exact S.add_mem hx hy
  smul_mem' := by
    intro a b hb
    change (a*b) • u ∈ S
    rw [mul_smul]
    exact S.smul_mem a hb

/-- A target supported after multiplying by local denominators is supported globally
whenever those denominators meet the complement of every maximal ideal. -/
theorem patch_scaled_support (S : Submodule R M) (u : M) (f : ι → R) (e : ι → ℕ)
    (cover : ∀ m : Ideal R, m.IsMaximal → ∃ i, f i ∉ m)
    (scaled : ∀ i, (f i) ^ (e i) • u ∈ S) : u ∈ S := by
  let J := targetIdeal S u
  have htop : J = ⊤ := by
    by_contra h
    obtain ⟨m, hm, inc⟩ := Ideal.exists_le_maximal J h
    obtain ⟨i, outside⟩ := cover m hm
    exact outside (hm.isPrime.mem_of_pow_mem _ (inc (scaled i : f i ^ e i ∈ J)))
  have h1 : (1 : R) ∈ J := J.eq_top_iff_one.mp htop
  change (1 : R) • u ∈ S at h1
  simpa using h1

/-- Finite-dimensional signed formulas supply the displayed scalar multiples
by tensoring each local block to a common length. -/
theorem patch_coordinate_formulas {κ : Type*} (targets : κ → R)
    (signings : Set (κ → R)) (f : ι → R) (e : ι → ℕ)
    (cover : ∀ m : Ideal R, m.IsMaximal → ∃ i, f i ∉ m)
    (local_forms : ∀ i, (f i) ^ (e i) • targets ∈ Submodule.span R signings) :
    targets ∈ Submodule.span R signings :=
  patch_scaled_support (Submodule.span R signings) targets f e cover local_forms

#print axioms patch_scaled_support
#print axioms patch_coordinate_formulas
end SignedDeterminants

