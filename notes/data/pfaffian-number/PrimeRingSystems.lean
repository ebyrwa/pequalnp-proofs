import Mathlib
namespace PfaffianPrimeRing
open Finset
theorem torsion_point {m : ℕ} [NeZero m] (z : UnitAddCircle) (hz : m • z = 0) :
    ∃ a : ZMod m, ZMod.toAddCircle a = z := by
  obtain ⟨x,rfl⟩ := QuotientAddGroup.mk_surjective z
  rw [← AddCircle.coe_nsmul, AddCircle.coe_eq_zero_iff] at hz
  obtain ⟨k,hk⟩ := hz
  refine ⟨(k : ZMod m), ?_⟩
  rw [ZMod.toAddCircle_intCast]
  congr 1
  simp [nsmul_eq_mul, zsmul_eq_mul] at hk
  apply (div_eq_iff (by exact_mod_cast NeZero.ne m)).2
  linarith [hk]

theorem additive_retraction {m : ℕ} [NeZero m] (R : Type*) [CommRing R] [CharP R m] :
    ∃ φ : R →+ ZMod m, φ 1=1 := by
  let incl := ZMod.castHom (dvd_refl m) R
  obtain ⟨g,hg⟩ := (Module.Baer.of_divisible UnitAddCircle).extension_property_addMonoidHom
    incl.toAddMonoidHom (ZMod.castHom_injective R) (ZMod.toAddCircle (N:=m))
  have tors (x : R) : m • g x=0 := by
    rw [← map_nsmul, nsmul_eq_mul, CharP.cast_eq_zero R m, zero_mul, map_zero]
  choose f hf using fun x => torsion_point (g x) (tors x)
  let φ : R →+ ZMod m := {
    toFun := f
    map_zero' := by
      apply ZMod.toAddCircle_injective m
      simp [hf]
    map_add' := by
      intro x y
      apply ZMod.toAddCircle_injective m
      simp [hf] }
  refine ⟨φ,?_⟩
  apply ZMod.toAddCircle_injective m
  change ZMod.toAddCircle (f 1)=_
  rw [hf]
  simpa [incl] using DFunLike.congr_fun hg (1:ZMod m)

def soluble {I J : Type*} [Fintype J] (R : Type*) [CommRing R]
    (A : I → J → ℤ) (b : I → ℤ) : Prop :=
  ∃ x : J → R, ∀ i, ∑j, A i j • x j = (b i:R)

theorem coefficient_descent {m : ℕ} [NeZero m] (R : Type*) [CommRing R] [CharP R m]
    {I J : Type*} [Fintype J] (A : I → J → ℤ) (b : I → ℤ) :
    soluble R A b ↔ soluble (ZMod m) A b := by
  obtain ⟨φ,hφ⟩ := additive_retraction (m:=m) R
  constructor
  · rintro ⟨x,hx⟩
    refine ⟨fun j=>φ (x j),fun i=>?_⟩
    have e:=congrArg φ (hx i)
    have h : φ (b i:R)=(b i:ZMod m) := by
      simpa [hφ] using φ.map_zsmul (b i) (1:R)
    simpa only [map_sum,map_zsmul,h] using e
  · rintro ⟨x,hx⟩
    let ι:=ZMod.castHom (dvd_refl m) R
    refine ⟨fun j=>ι (x j),fun i=>?_⟩
    simpa only [map_sum,map_zsmul,map_intCast] using congrArg ι (hx i)
end PfaffianPrimeRing
#print axioms PfaffianPrimeRing.coefficient_descent
