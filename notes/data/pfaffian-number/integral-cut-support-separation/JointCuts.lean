import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Algebra.Module.Injective
import Mathlib.Algebra.Module.ZMod
import Mathlib.Algebra.Category.Grp.Injective
import Mathlib.GroupTheory.SpecificGroups.Cyclic
import Mathlib.Topology.Instances.AddCircle.Real
import Mathlib.Tactic.Linarith

namespace JointCuts
open Submodule

/-- A support intersects every linear cut which detects the target. -/
def Hits {R M : Type*} [CommRing R] [AddCommGroup M] [Module R M]
    (s : Set M) (target : M) : Prop :=
  ∀ f : M →ₗ[R] R, f target ≠ 0 → ∃ v ∈ s, f v ≠ 0

theorem hits_iff {R M : Type*} [CommRing R] [AddCommGroup M] [Module R M]
    {s : Set M} {target : M} :
    Hits (R := R) s target ↔ ∀ f : M →ₗ[R] R, s ⊆ LinearMap.ker f → f target = 0 := by
  classical
  constructor
  · intro h f hz
    by_contra hn
    obtain ⟨v,hv,hf⟩ := h f hn
    exact hf (hz hv)
  · intro h f hne
    by_contra hn
    push Not at hn
    exact hne (h f fun v hv => hn v hv)

theorem hits_of_mem {R M : Type*} [CommRing R] [AddCommGroup M] [Module R M]
    {s : Set M} {target : M} (h : target ∈ span R s) : Hits (R := R) s target := by
  rw [hits_iff]
  exact fun f hs => (Submodule.span_le.mpr hs) h

theorem field_iff {K M : Type*} [Field K] [AddCommGroup M] [Module K M]
    {s : Set M} {target : M} : Hits (R := K) s target ↔ target ∈ span K s := by
  refine ⟨fun h => ?_, hits_of_mem⟩
  apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff _ _).mp
  intro f hf
  exact hits_iff.mp h f fun v hv => ((Submodule.mem_dualAnnihilator _).mp hf) v (subset_span hv)

/-- The finite-order points of the additive circle, as in PfaffianPrimeRing.torsion_point. -/
private theorem circle_point {m : ℕ} [NeZero m] (z : UnitAddCircle) (hz : m • z = 0) :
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

theorem zmod_separates {m : ℕ} [NeZero m] {M : Type*} [AddCommGroup M]
    [Module (ZMod m) M] {x : M} (hx : x ≠ 0) :
    ∃ f : M →ₗ[ZMod m] ZMod m, f x ≠ 0 := by
  classical
  have tors (y : M) : m • y = 0 := by
    rw [← Nat.cast_smul_eq_nsmul (ZMod m), CharP.cast_eq_zero (ZMod m) m, zero_smul]
  let H := AddSubgroup.zmultiples x
  let v : H := ⟨x,AddSubgroup.mem_zmultiples x⟩
  have hv : v ≠ 0 := fun h => hx (congrArg Subtype.val h)
  have gen (y : H) : y ∈ AddSubgroup.zmultiples v := by
    obtain ⟨i,hi⟩ := AddSubgroup.mem_zmultiples_iff.mp y.property
    exact AddSubgroup.mem_zmultiples_iff.mpr ⟨i,Subtype.ext hi⟩
  have order_ne : addOrderOf x ≠ 0 :=
    Nat.ne_of_gt (Nat.pos_of_dvd_of_pos (addOrderOf_dvd_iff_nsmul_eq_zero.mpr (tors x)) (Nat.pos_of_ne_zero (NeZero.ne m)))
  let _ : NeZero (addOrderOf x) := ⟨order_ne⟩
  let e : ZMod (addOrderOf x) ≃+ H := zmodAddEquivOfGenerator gen (Nat.card_zmultiples x)
  let seed : H →+ UnitAddCircle := ZMod.toAddCircle.comp e.symm.toAddMonoidHom
  have seed_inj : Function.Injective seed := (ZMod.toAddCircle_injective _).comp e.symm.injective
  obtain ⟨g,hg⟩ := (Module.Baer.of_divisible UnitAddCircle).extension_property_addMonoidHom
    H.subtype Subtype.val_injective seed
  have gx : g x ≠ 0 := by
    have atX := DFunLike.congr_fun hg v
    change g x = seed v at atX
    rw [atX]
    exact fun h => hv (seed_inj (h.trans seed.map_zero.symm))
  choose f hf using fun y : M => circle_point (g y) (by rw [← map_nsmul,tors,map_zero])
  let F : M →+ ZMod m := {
    toFun := f
    map_zero' := by apply ZMod.toAddCircle_injective m; simp [hf]
    map_add' := by intro a b; apply ZMod.toAddCircle_injective m; simp [hf] }
  refine ⟨F.toZModLinearMap m,?_⟩
  change f x ≠ 0
  intro h
  exact gx (by rw [← hf x,h,map_zero])

/-- Exact for every support, every target, every module over a nonzero finite residue ring. -/
theorem zmod_iff {m : ℕ} [NeZero m] {M : Type*} [AddCommGroup M]
    [Module (ZMod m) M] {s : Set M} {target : M} :
    Hits (R := ZMod m) s target ↔ target ∈ span (ZMod m) s := by
  refine ⟨fun h => ?_, hits_of_mem⟩
  by_contra hn
  let W := span (ZMod m) s
  have nonzero : W.mkQ target ≠ 0 := fun z => hn ((Submodule.Quotient.mk_eq_zero W).mp z)
  obtain ⟨f,hf⟩ := zmod_separates (m := m) nonzero
  apply hf
  exact hits_iff.mp h (f.comp W.mkQ) fun v hv => by
    change f (W.mkQ v) = 0
    rw [show W.mkQ v = 0 from (Submodule.Quotient.mk_eq_zero W).mpr (subset_span hv),map_zero]

#print axioms field_iff
#print axioms zmod_iff
end JointCuts
