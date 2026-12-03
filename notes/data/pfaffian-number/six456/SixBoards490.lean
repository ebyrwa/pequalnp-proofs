import Mathlib

/- Coefficient certificate for 196 signed determinants on five independent K₃,₃ boards.
   Six sites list the matchings in lexicographic order. A row-major bit of an edge
   mask negates the corresponding matrix entry. The outer table contracts the
   four-board K₅ star formula; the inner table groups the same stars seven at a time. -/
namespace FiveBoards196
open Finset
abbrev F := ZMod 3
abbrev Site := Fin 6
abbrev Label := Fin 10
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
def positions : Site → Fin 3 → ℕ := ![![0,4,8],![0,5,7],![1,3,8],![1,5,6],![2,3,7],![2,4,6]]
def parity : Site → F := ![1,2,2,1,1,2]
def edgeCoeff (mask : ℕ) (i : Site) : F :=
  parity i * ∏ j : Fin 3, if mask.testBit (positions i j) then 2 else 1
def mask : Label → ℕ := ![16,21,8,14,31,2,4,7,6,27]
def w : Label → Site → F := ![![2,2,2,1,1,1],![1,1,2,1,2,2],![1,2,1,1,2,2],![1,2,2,2,1,1],![1,1,2,2,1,2],![1,2,1,2,1,2],![1,2,2,1,2,1],![2,1,1,2,2,1],![1,2,1,2,2,1],![1,1,2,2,2,1]]
def weight : Fin 28 → F := ![1,2,2,2,1,1,1,2,2,2,2,2,2,2,2,2,1,1,1,2,2,2,2,2,2,2,2,2]
def first : Fin 28 → Label := ![2,3,4,9,0,1,3,0,1,2,0,5,6,1,7,8,5,7,9,2,5,7,6,8,9,3,6,8]
def second : Fin 28 → Label := ![2,3,4,9,3,0,1,1,2,0,6,0,5,7,8,1,7,9,5,7,2,5,9,6,8,6,8,3]
def last : Fin 28 → Label := ![2,3,4,9,1,3,0,2,0,1,5,6,0,8,1,7,9,5,7,5,7,2,8,9,6,8,3,6]
def subA : Label → Fin 7 → Label := ![![0,1,2,3,4,5,6],![1,0,2,3,4,7,8],![2,0,1,3,5,7,9],![3,0,1,2,6,8,9],![4,0,5,6,1,7,8],![5,0,4,6,2,7,9],![6,0,4,5,3,8,9],![7,1,4,8,2,5,9],![8,1,4,7,3,6,9],![9,2,5,7,3,6,8]]
def subB : Label → Fin 7 → Label := ![![0,3,1,2,5,6,4],![1,2,3,0,8,4,7],![2,3,0,1,7,9,5],![3,1,2,0,9,6,8],![4,6,0,5,7,8,1],![5,4,6,0,9,2,7],![6,5,0,4,8,9,3],![7,8,1,4,5,9,2],![8,4,7,1,9,3,6],![9,7,2,5,6,8,3]]
def subC : Label → Fin 7 → Label := ![![0,2,3,1,6,4,5],![1,3,0,2,7,8,4],![2,1,3,0,9,5,7],![3,2,0,1,8,9,6],![4,5,6,0,8,1,7],![5,6,0,4,7,9,2],![6,4,5,0,9,3,8],![7,4,8,1,9,2,5],![8,7,1,4,6,9,3],![9,5,7,2,8,3,6]]
def packed : Site → Site → Site → ℕ := ![![![2728,2056,2080,2176,2560,2728],![2056,340,1600,1312,1168,1696],![2080,1408,340,1540,1096,1672],![2176,1552,1288,340,1060,1576],![2560,1120,1156,1048,340,1192],![2728,1696,1672,1576,1192,340]],![![2056,340,1408,1552,1120,1696],![340,4,2080,2176,2560,4],![1600,2080,2056,2644,616,2068],![1312,2176,424,2056,2404,2116],![1168,2560,2452,664,2056,2308],![1696,4,2068,2116,2308,2056]],![![2080,1600,340,1288,1156,1672],![1408,2080,2056,424,2452,2068],![340,2056,16,2176,2560,16],![1540,2644,2176,2080,676,2128],![1096,616,2560,2392,2080,2320],![1672,2068,16,2128,2320,2080]],![![2176,1312,1540,340,1048,1576],![1552,2176,2644,2056,664,2116],![1288,424,2176,2080,2392,2128],![340,2056,2080,64,2560,64],![1060,2404,676,2560,2176,2368],![1576,2116,2128,64,2368,2176]],![![2560,1168,1096,1060,340,1192],![1120,2560,616,2404,2056,2308],![1156,2452,2560,676,2080,2320],![1048,664,2392,2560,2176,2368],![340,2056,2080,2176,256,256],![1192,2308,2320,2368,256,2560]],![![2728,1696,1672,1576,1192,340],![1696,4,2068,2116,2308,2056],![1672,2068,16,2128,2320,2080],![1576,2116,2128,64,2368,2176],![1192,2308,2320,2368,256,2560],![340,2056,2080,2176,2560,1024]]]
def lambda (k l m h : Site) : F := (((packed k l m >>> (2*h.val)) % 4 : ℕ) : F)
def outerPair (t : Fin 28) (i j : Site) := weight t * w (first t) i * w (second t) j
def triple (d : Label) (s : Fin 7) (k l m : Site) :=
  w (subA d s) k * w (subB d s) l * w (subC d s) m

theorem actual_masks : ∀ d i, edgeCoeff (mask d) i = w d i := by decide +kernel
theorem outer_identity : ∀ i j h, ∑ t : Fin 28, outerPair t i j * w (last t) h = 1 := by decide +kernel
theorem lambda_one : ∀ k l m, ∑ h : Site, lambda k l m h = 1 := by decide +kernel
theorem sub_0 : ∀ (d : Label) (l m : Site), ∑ s : Fin 7, triple d s 0 l m = ∑ h : Site, lambda 0 l m h * w d h := by decide +kernel
theorem sub_1 : ∀ (d : Label) (l m : Site), ∑ s : Fin 7, triple d s 1 l m = ∑ h : Site, lambda 1 l m h * w d h := by decide +kernel
theorem sub_2 : ∀ (d : Label) (l m : Site), ∑ s : Fin 7, triple d s 2 l m = ∑ h : Site, lambda 2 l m h * w d h := by decide +kernel
theorem sub_3 : ∀ (d : Label) (l m : Site), ∑ s : Fin 7, triple d s 3 l m = ∑ h : Site, lambda 3 l m h * w d h := by decide +kernel
theorem sub_4 : ∀ (d : Label) (l m : Site), ∑ s : Fin 7, triple d s 4 l m = ∑ h : Site, lambda 4 l m h * w d h := by decide +kernel
theorem sub_5 : ∀ (d : Label) (l m : Site), ∑ s : Fin 7, triple d s 5 l m = ∑ h : Site, lambda 5 l m h * w d h := by decide +kernel
theorem substitution (d : Label) (k l m : Site) :
    ∑ s : Fin 7, triple d s k l m = ∑ h : Site, lambda k l m h * w d h := by
  fin_cases k
  · exact sub_0 d l m
  · exact sub_1 d l m
  · exact sub_2 d l m
  · exact sub_3 d l m
  · exact sub_4 d l m
  · exact sub_5 d l m

theorem five_board_identity (i j k l m : Site) :
    ∑ t : Fin 28, ∑ s : Fin 7,
       (weight t * edgeCoeff (mask (first t)) i * edgeCoeff (mask (second t)) j) *
       (edgeCoeff (mask (subA (last t) s)) k * edgeCoeff (mask (subB (last t) s)) l *
        edgeCoeff (mask (subC (last t) s)) m) = 1 := by
  simp_rw [actual_masks]
  change (∑ t : Fin 28, ∑ s : Fin 7, outerPair t i j * triple (last t) s k l m) = 1
  simp_rw [← Finset.mul_sum, substitution, Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ h : Site, lambda k l m h * (∑ t : Fin 28, outerPair t i j * w (last t) h) := by
      simp_rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro h _
      apply Finset.sum_congr rfl
      intro t _
      ring
    _ = 1 := by simp_rw [outer_identity, mul_one]; exact lambda_one k l m

theorem term_count : Fintype.card (Fin 28 × Fin 7) = 196 := by decide
#print axioms five_board_identity
#print axioms term_count
/-- Transport the matching-coefficient identity to any commutative ring of characteristic three. -/
theorem five_board_ring (R : Type*) [CommRing R] [CharP R 3] (i j k l m : Site) :
    let f := ZMod.castHom (dvd_refl 3) R
    ∑ t : Fin 28, ∑ s : Fin 7,
       (f (weight t) * f (edgeCoeff (mask (first t)) i) * f (edgeCoeff (mask (second t)) j)) *
       (f (edgeCoeff (mask (subA (last t) s)) k) * f (edgeCoeff (mask (subB (last t) s)) l) *
        f (edgeCoeff (mask (subC (last t) s)) m)) = 1 := by
  simpa only [map_sum, map_mul, map_one] using
    congrArg (ZMod.castHom (dvd_refl 3) R) (five_board_identity i j k l m)

#print axioms five_board_ring

end FiveBoards196


namespace SixBoards490
open FiveBoards196 Finset

theorem two_board_identity : ∀ i j : Site, ∑ d : Label, w d i * w d j = 1 := by decide +kernel

theorem one_substitution (i j k h : Site) :
    ∑ d : Label, (∑ s : Fin 7, triple d s i j k) * w d h = 1 := by
  simp_rw [substitution, Finset.sum_mul]
  rw [Finset.sum_comm]
  calc
    _ = ∑ a : Site, lambda i j k a * (∑ d : Label, w d a * w d h) := by
      simp_rw [Finset.mul_sum, mul_assoc]
    _ = 1 := by simp_rw [two_board_identity, mul_one]; exact lambda_one i j k

def block (e : Label) (s : Fin 7) (i j k : Site) :=
  edgeCoeff (mask (subA e s)) i * edgeCoeff (mask (subB e s)) j * edgeCoeff (mask (subC e s)) k

theorem six_board_identity (i j k a b c : Site) :
    ∑ d : Label, ∑ s : Fin 7, ∑ t : Fin 7, block d s i j k * block d t a b c = 1 := by
  simp_rw [block, actual_masks]
  change (∑ d : Label, ∑ s : Fin 7, ∑ t : Fin 7, triple d s i j k * triple d t a b c) = 1
  simp_rw [← Finset.mul_sum, ← Finset.sum_mul]
  simp_rw [substitution _ a b c, Finset.mul_sum]
  rw [Finset.sum_comm]
  calc
    _ = ∑ h : Site, lambda a b c h * (∑ d : Label, (∑ s : Fin 7, triple d s i j k) * w d h) := by
      simp_rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro h _
      apply Finset.sum_congr rfl
      intro d _
      ring
    _ = 1 := by simp_rw [one_substitution, mul_one]; exact lambda_one a b c

theorem term_count : Fintype.card (Label × Fin 7 × Fin 7) = 490 := by simp [Label]
theorem six_board_ring (R : Type*) [CommRing R] [CharP R 3] (i j k a b c : Site) :
    let f := ZMod.castHom (dvd_refl 3) R
    ∑ d : Label, ∑ s : Fin 7, ∑ t : Fin 7, f (block d s i j k) * f (block d t a b c) = 1 := by
  simpa only [map_sum, map_mul, map_one] using
    congrArg (ZMod.castHom (dvd_refl 3) R) (six_board_identity i j k a b c)

#print axioms six_board_identity
#print axioms six_board_ring
#print axioms term_count
end SixBoards490
