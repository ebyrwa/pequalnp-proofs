import Witness

namespace Six460

set_option maxRecDepth 100000
set_option maxHeartbeats 12000000

def negative (board matching : Fin 6) (term : Nat) : Bool :=
  let e := edges[matching.val]!
  let m := (masks[term]!)[board.val]!
  oddPerm[matching.val]! ^^ m.testBit e[0]! ^^ m.testBit e[1]! ^^ m.testBit e[2]!

def packed (board matching : Fin 6) : Nat := (bits[board.val]!)[matching.val]!

def pack (n : Nat) (f : Nat → Bool) : Nat :=
  match n with
  | 0 => 0
  | k+1 => Nat.bit (f k) (Nat.bit false (pack k f))

theorem pack_xor (n : Nat) (f g : Nat → Bool) :
    pack n (fun t => f t ^^ g t) = pack n f ^^^ pack n g := by
  induction n with
  | zero =>
    change (0 : Nat) = 0 ^^^ 0
    decide
  | succ n ih =>
    change Nat.bit (f n ^^ g n) (Nat.bit false (pack n (fun t => f t ^^ g t))) =
      Nat.bitwise Bool.xor (Nat.bit (f n) (Nat.bit false (pack n f)))
        (Nat.bit (g n) (Nat.bit false (pack n g)))
    rw [Nat.bitwise_bit (by decide), Nat.bitwise_bit (by decide), ih]
    rfl

def countNeg (n : Nat) (f : Nat → Bool) := ∑ t ∈ Finset.range n, (f t).toNat

theorem pack_mod (n : Nat) (f : Nat → Bool) : pack n f % 3 = countNeg n f % 3 := by
  induction n with
  | zero => simp [pack, countNeg]
  | succ n ih =>
    simp only [pack, Nat.bit_val, Bool.toNat_false, Nat.add_zero, countNeg,
      Finset.sum_range_succ] at *
    omega

def sign (b : Bool) : ℤ := if b then -1 else 1

theorem sign_xor (a b : Bool) : sign (a ^^ b) = sign a * sign b := by
  cases a <;> cases b <;> decide

theorem sign_sum (n : Nat) (f : Nat → Bool) :
    (∑ t ∈ Finset.range n, sign (f t)) = (n : ℤ) - 2 * (countNeg n f : ℤ) := by
  induction n with
  | zero => simp [countNeg]
  | succ n ih =>
    simp only [Finset.sum_range_succ, countNeg, Nat.cast_add, Nat.cast_succ] at *
    rw [ih]
    cases f n <;> simp [sign] <;> ring

theorem count_terms : masks.size = 460 := by decide +kernel

theorem pack_board : ∀ a k : Fin 6, pack 460 (negative a k) = packed a k := by
  decide +kernel

def allNegative (a b c d e f : Fin 6) (t : Nat) : Bool :=
  negative 0 a t ^^ negative 1 b t ^^ negative 2 c t ^^
    negative 3 d t ^^ negative 4 e t ^^ negative 5 f t

def allPacked (a b c d e f : Fin 6) : Nat :=
  packed 0 a ^^^ packed 1 b ^^^ packed 2 c ^^^ packed 3 d ^^^ packed 4 e ^^^ packed 5 f

theorem packed_product (a b c d e f : Fin 6) :
    pack 460 (allNegative a b c d e f) = allPacked a b c d e f := by
  unfold allNegative allPacked
  repeat rw [pack_xor]
  simp only [pack_board]

theorem all_residues : ∀ a b c d e f : Fin 6, allPacked a b c d e f % 3 = 0 := by
  decide +kernel

theorem six_board_identity (a b c d e f : Fin 6) :
    (∑ t ∈ Finset.range 460,
      sign (negative 0 a t) * sign (negative 1 b t) * sign (negative 2 c t) *
      sign (negative 3 d t) * sign (negative 4 e t) * sign (negative 5 f t)) % 3 = 1 := by
  have h := pack_mod 460 (allNegative a b c d e f)
  rw [packed_product, all_residues] at h
  have hh := sign_sum 460 (allNegative a b c d e f)
  simp only [allNegative, sign_xor] at hh
  rw [hh]
  omega

#print axioms six_board_identity

end Six460
