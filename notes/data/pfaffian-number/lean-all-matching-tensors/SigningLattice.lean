import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Kronecker

namespace SigningLattice
open Matrix
open scoped Kronecker

def C : Matrix (Fin 6) (Fin 16) ℤ := ![![1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],![1,1,1,1,1,1,1,1,(-1),(-1),(-1),(-1),(-1),(-1),(-1),(-1)],![1,1,1,1,(-1),(-1),(-1),(-1),1,1,1,1,(-1),(-1),(-1),(-1)],![1,1,(-1),(-1),1,1,(-1),(-1),1,1,(-1),(-1),1,1,(-1),(-1)],![1,(-1),1,(-1),1,(-1),1,(-1),1,(-1),1,(-1),1,(-1),1,(-1)],![(-1),1,1,(-1),1,(-1),(-1),1,1,(-1),(-1),1,(-1),1,1,(-1)]]

def U : Matrix (Fin 6) (Fin 6) ℤ := ![![1,0,0,0,0,0],![(-1),1,0,0,0,0],![(-1),0,1,0,0,0],![(-1),0,0,1,0,0],![(-1),0,0,0,1,0],![(-3),1,1,1,1,1]]

def V : Matrix (Fin 6) (Fin 6) ℤ := ![![1,0,0,0,0,0],![1,1,0,0,0,0],![1,0,1,0,0,0],![1,0,0,1,0,0],![1,0,0,0,1,0],![(-1),(-1),(-1),(-1),(-1),1]]

def D : Matrix (Fin 6) (Fin 6) ℤ := ![![1,0,0,0,0,0],![0,2,0,0,0,0],![0,0,2,0,0,0],![0,0,0,2,0,0],![0,0,0,0,2,0],![0,0,0,0,0,4]]

def P : Matrix (Fin 16) (Fin 6) ℤ := ![![1,1,1,1,1,(-1)],![0,0,0,0,(-1),1],![0,0,0,(-1),0,1],![0,0,0,0,0,(-1)],![0,0,(-1),0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,(-1),0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0],![0,0,0,0,0,0]]

def Q : Matrix (Fin 6) (Fin 16) ℤ := ![![1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],![0,0,0,0,0,0,0,0,(-1),(-1),(-1),(-1),(-1),(-1),(-1),(-1)],![0,0,0,0,(-1),(-1),(-1),(-1),0,0,0,0,(-1),(-1),(-1),(-1)],![0,0,(-1),(-1),0,0,(-1),(-1),0,0,(-1),(-1),0,0,(-1),(-1)],![0,(-1),0,(-1),0,(-1),0,(-1),0,(-1),0,(-1),0,(-1),0,(-1)],![0,0,0,(-1),0,(-1),(-1),(-1),0,(-1),(-1),(-1),(-1),(-1),(-1),(-2)]]

theorem coordinate_inverse : V * U = 1 := by decide +kernel
theorem recover_diagonal : (U * C) * P = D := by decide +kernel
theorem expand_all_signings : D * Q = U * C := by decide +kernel

/-- Two explicit column combinations, in opposite directions. -/
def SameSpan {R i j k : Type*} [CommSemiring R] [Fintype j] [Fintype k]
    (A : Matrix i j R) (B : Matrix i k R) : Prop :=
  (∃ X : Matrix j k R, A * X = B) ∧ (∃ Y : Matrix k j R, B * Y = A)

theorem one_board : SameSpan (U * C) D :=
  ⟨⟨P, recover_diagonal⟩, ⟨Q, expand_all_signings⟩⟩

theorem tensor_step {R i j k l m n : Type*} [CommSemiring R]
    [Fintype j] [Fintype k] [Fintype m] [Fintype n]
    {A : Matrix i j R} {B : Matrix i k R} {C' : Matrix l m R} {D' : Matrix l n R}
    (h : SameSpan A B) (h' : SameSpan C' D') : SameSpan (A ⊗ₖ C') (B ⊗ₖ D') := by
  obtain ⟨⟨X, hx⟩, ⟨Y, hy⟩⟩ := h
  obtain ⟨⟨X', hx'⟩, ⟨Y', hy'⟩⟩ := h'
  exact ⟨⟨X ⊗ₖ X', by rw [← Matrix.mul_kronecker_mul, hx, hx']⟩,
         ⟨Y ⊗ₖ Y', by rw [← Matrix.mul_kronecker_mul, hy, hy']⟩⟩

theorem change_ring {R S i j k : Type*} [CommSemiring R] [CommSemiring S]
    [Fintype j] [Fintype k] (f : R →+* S)
    {A : Matrix i j R} {B : Matrix i k R} (h : SameSpan A B) :
    SameSpan (A.map f) (B.map f) := by
  obtain ⟨⟨X, hx⟩, ⟨Y, hy⟩⟩ := h
  exact ⟨⟨X.map f, by rw [← Matrix.map_mul, hx]⟩,
         ⟨Y.map f, by rw [← Matrix.map_mul, hy]⟩⟩

/-- Words of length one more than the index. -/
def Words (i : Type) : ℕ → Type
  | 0 => i
  | n+1 => i × Words i n

@[instance_reducible]
def wordsFintype (i : Type) [Fintype i] (n : ℕ) : Fintype (Words i n) := by
  induction n with
  | zero => exact inferInstanceAs (Fintype i)
  | succ n ih =>
    letI : Fintype (Words i n) := ih
    exact inferInstanceAs (Fintype (i × Words i n))

instance (i : Type) [Fintype i] (n : ℕ) : Fintype (Words i n) := wordsFintype i n

def powerMap {i j R : Type} [Mul R] (A : Matrix i j R) :
    (n : ℕ) → Matrix (Words i n) (Words j n) R
  | 0 => A
  | n+1 => A ⊗ₖ powerMap A n

theorem power_span {i j k R : Type} [CommSemiring R] [Fintype j] [Fintype k]
    {A : Matrix i j R} {B : Matrix i k R} (h : SameSpan A B) (n : ℕ) :
    SameSpan (powerMap A n) (powerMap B n) := by
  induction n with
  | zero => exact h
  | succ n ih => exact tensor_step h ih

theorem all_boards (R : Type) [CommRing R] (n : ℕ) :
    SameSpan (powerMap ((U.map (Int.castRingHom R)) * (C.map (Int.castRingHom R))) n)
      (powerMap (D.map (Int.castRingHom R)) n) := by
  simpa only [Matrix.map_mul] using power_span (change_ring (Int.castRingHom R) one_board) n

def Supported {i j R : Type} [CommSemiring R] [Fintype j]
    (A : Matrix i j R) (y : i → R) : Prop := ∃ x, A *ᵥ x = y

theorem same_supported {i j k R : Type} [CommSemiring R] [Fintype j] [Fintype k]
    {A : Matrix i j R} {B : Matrix i k R} (h : SameSpan A B) (y : i → R) :
    Supported A y ↔ Supported B y := by
  obtain ⟨⟨X, hx⟩, ⟨Y, hy⟩⟩ := h
  constructor
  · rintro ⟨x, rfl⟩
    exact ⟨Y *ᵥ x, by rw [Matrix.mulVec_mulVec, hy]⟩
  · rintro ⟨x, rfl⟩
    exact ⟨X *ᵥ x, by rw [Matrix.mulVec_mulVec, hx]⟩

def weights : Fin 6 → ℤ := ![1,2,2,2,2,4]
theorem D_diagonal : D = Matrix.diagonal weights := by decide +kernel

@[instance_reducible]
def wordsDecEq (i : Type) [DecidableEq i] (n : ℕ) : DecidableEq (Words i n) := by
  induction n with
  | zero => exact inferInstanceAs (DecidableEq i)
  | succ n ih =>
    letI : DecidableEq (Words i n) := ih
    exact inferInstanceAs (DecidableEq (i × Words i n))

instance (i : Type) [DecidableEq i] (n : ℕ) : DecidableEq (Words i n) := wordsDecEq i n

def wordWeight {i R : Type} [Mul R] (w : i → R) :
    (n : ℕ) → Words i n → R
  | 0 => w
  | n+1 => fun p => w p.1 * wordWeight w n p.2

theorem power_diagonal {i R : Type} [CommSemiring R] [DecidableEq i] (w : i → R) (n : ℕ) :
    powerMap (Matrix.diagonal w) n = Matrix.diagonal (wordWeight w n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change Matrix.diagonal w ⊗ₖ powerMap (Matrix.diagonal w) n = _
    rw [ih, Matrix.diagonal_kronecker_diagonal]
    rfl

theorem diagonal_test {i R : Type} [CommRing R] [DecidableEq i] [Fintype i]
    (w y : i → R) : Supported (Matrix.diagonal w) y ↔ ∀ j, w j ∣ y j := by
  constructor
  · rintro ⟨z,rfl⟩ j
    exact ⟨z j, by simp [Matrix.mulVec_diagonal]⟩
  · intro h
    choose z hz using h
    exact ⟨z, by ext j; simpa [Matrix.mulVec_diagonal] using (hz j).symm⟩

theorem all_matching_coordinates (R : Type) [CommRing R] (n : ℕ) (y : Words (Fin 6) n → R) :
    Supported (powerMap ((U.map (Int.castRingHom R)) * (C.map (Int.castRingHom R))) n) y ↔
      ∀ j, wordWeight (fun i => (weights i : R)) n j ∣ y j := by
  rw [same_supported (all_boards R n) y, D_diagonal]
  have cast_diag : (Matrix.diagonal weights).map (Int.castRingHom R) =
      Matrix.diagonal (fun i => (weights i : R)) := by
    ext i j
    by_cases hij : i=j
    · subst j; simp
    · simp [hij]
  rw [cast_diag, power_diagonal, diagonal_test]

theorem power_mul {i j k R : Type} [CommSemiring R] [Fintype j]
    (A : Matrix i j R) (B : Matrix j k R) (n : ℕ) :
    powerMap (A * B) n = powerMap A n * powerMap B n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (A * B) ⊗ₖ powerMap (A * B) n = _
    rw [ih, Matrix.mul_kronecker_mul]
    rfl

theorem power_one {i R : Type} [CommSemiring R] [DecidableEq i] (n : ℕ) :
    powerMap (1 : Matrix i i R) n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (1 : Matrix i i R) ⊗ₖ powerMap (1 : Matrix i i R) n = _
    rw [ih, Matrix.one_kronecker_one]
    rfl

theorem left_transform {i j R : Type} [CommRing R] [Fintype i] [DecidableEq i] [Fintype j]
    (A : Matrix i j R) (L K : Matrix i i R) (h : K * L = 1)
    (n : ℕ) (y : Words i n → R) :
    Supported (powerMap A n) y ↔ Supported (powerMap (L * A) n) (powerMap L n *ᵥ y) := by
  have inv : powerMap K n * powerMap L n = 1 := by rw [← power_mul, h, power_one]
  rw [power_mul]
  constructor
  · rintro ⟨z, rfl⟩
    exact ⟨z, (Matrix.mulVec_mulVec _ _ _).symm⟩
  · rintro ⟨z, hz⟩
    refine ⟨z, ?_⟩
    rw [← Matrix.mulVec_mulVec] at hz
    have hh := congrArg (fun x => powerMap K n *ᵥ x) hz
    have back (v : Words i n → R) :
        powerMap K n *ᵥ (powerMap L n *ᵥ v) = v := by
      rw [Matrix.mulVec_mulVec, inv, Matrix.one_mulVec]
    change powerMap K n *ᵥ (powerMap L n *ᵥ (powerMap A n *ᵥ z)) =
        powerMap K n *ᵥ (powerMap L n *ᵥ y) at hh
    simpa only [back] using hh

/-- Exact support criterion on every positive number of boards over any commutative ring. -/
theorem original_matching_coordinates (R : Type) [CommRing R] (n : ℕ)
    (y : Words (Fin 6) n → R) :
    Supported (powerMap (C.map (Int.castRingHom R)) n) y ↔
      ∀ j, wordWeight (fun i => (weights i : R)) n j ∣
        (powerMap (U.map (Int.castRingHom R)) n *ᵥ y) j := by
  have inv : V.map (Int.castRingHom R) * U.map (Int.castRingHom R) = 1 := by
    rw [← Matrix.map_mul, coordinate_inverse]
    ext i j
    by_cases hij : i=j
    · subst j; simp
    · simp [hij]
  exact (left_transform _ _ _ inv n y).trans (all_matching_coordinates R n _)

#print axioms original_matching_coordinates

#print axioms all_matching_coordinates

#print axioms all_boards

#print axioms coordinate_inverse
#print axioms one_board
#print axioms tensor_step
end SigningLattice
