import Mathlib
/- TerData -/
namespace TernaryPF
open Finset
open scoped BigOperators
set_option maxRecDepth 100000
set_option maxHeartbeats 3000000
def col : Fin 16 → Fin 6 → ZMod 3 := ![![1,1,1,1,1,2],![1,1,1,1,2,1],![1,1,1,2,1,1],![1,1,1,2,2,2],![1,1,2,1,1,1],![1,1,2,1,2,2],![1,1,2,2,1,2],![1,1,2,2,2,1],![1,2,1,1,1,1],![1,2,1,1,2,2],![1,2,1,2,1,2],![1,2,1,2,2,1],![1,2,2,1,1,2],![1,2,2,1,2,1],![1,2,2,2,1,1],![1,2,2,2,2,2]]
def dual : Fin 96 → Fin 6 → ZMod 3 := ![![1,2,1,2,2,2],![1,2,2,1,2,2],![2,2,2,2,1,1],![1,2,2,2,1,2],![2,2,2,1,2,1],![2,2,1,2,2,1],![1,2,2,2,2,1],![2,2,2,1,1,2],![2,2,1,2,1,2],![2,2,1,1,2,2],![2,1,1,2,2,2],![2,1,2,1,2,2],![2,1,2,2,1,2],![2,1,2,2,2,1],![1,1,2,2,2,2],![0,2,2,0,0,0],![0,2,0,2,0,0],![0,2,0,0,2,0],![0,2,0,0,0,2],![2,2,0,0,0,0],![2,0,2,0,0,0],![2,0,0,2,0,0],![0,0,0,0,2,2],![2,0,0,0,2,0],![0,0,0,2,0,2],![0,0,2,0,0,2],![2,0,0,0,0,2],![0,0,0,2,2,0],![0,0,2,0,2,0],![0,0,2,2,0,0],![2,1,1,1,2,0],![2,2,0,1,1,1],![2,1,1,2,0,1],![2,2,1,0,1,1],![2,2,1,1,0,1],![1,2,0,1,1,2],![1,2,1,0,1,2],![1,2,1,1,0,2],![2,1,1,0,2,1],![2,2,1,1,1,0],![1,1,0,2,1,2],![2,1,1,2,1,0],![1,2,0,1,2,1],![1,2,1,0,2,1],![1,2,1,1,2,0],![1,2,0,2,1,1],![1,2,1,2,0,1],![1,2,1,2,1,0],![1,2,2,0,1,1],![0,2,2,2,2,2],![2,2,2,2,2,0],![2,2,2,2,0,2],![1,2,2,1,0,1],![2,2,2,0,2,2],![1,2,2,1,1,0],![0,2,2,1,1,1],![1,1,0,2,2,1],![2,2,0,2,2,2],![0,2,1,2,1,1],![0,2,1,1,2,1],![0,2,1,1,1,2],![2,1,2,0,1,1],![0,1,2,2,1,1],![1,0,2,2,1,1],![2,1,2,1,0,1],![0,1,2,1,2,1],![1,0,2,1,2,1],![2,1,2,1,1,0],![1,1,2,2,1,0],![1,1,2,1,2,0],![0,1,1,2,2,1],![1,0,1,2,2,1],![1,1,1,2,2,0],![2,1,0,1,1,2],![2,1,1,0,1,2],![2,1,1,1,0,2],![0,1,2,1,1,2],![1,0,2,1,1,2],![1,1,2,2,0,1],![1,1,2,1,0,2],![0,1,1,2,1,2],![1,0,1,2,1,2],![1,1,1,2,0,2],![2,1,0,1,2,1],![1,1,2,0,1,2],![1,1,2,0,2,1],![0,1,1,1,2,2],![1,0,1,1,2,2],![1,1,1,0,2,2],![2,1,0,2,1,1],![2,0,2,2,2,2],![2,0,2,1,1,1],![2,0,1,2,1,1],![1,1,0,1,2,2],![2,0,1,1,2,1],![2,0,1,1,1,2]]
def mask : Fin 96 → ℕ := ![36376,45604,16939,54338,9293,6257,59521,6286,9394,17108,28952,19748,11074,6017,33256,61455,52275,43605,38550,255,3855,13107,49980,21845,42330,39270,27030,39321,42405,50115,27581,32287,24027,32311,32343,63614,60542,60030,15293,32407,56306,28123,62653,56509,54973,62171,47835,46811,52967,65256,32489,32490,44775,32492,40679,36591,59377,32504,45819,54525,59646,29671,48939,64811,30183,57165,64333,31207,48491,56173,63345,61297,59257,8062,14206,22398,61326,63374,48555,59310,64434,57266,56250,12221,59342,56269,64980,49108,48604,20443,32744,29167,19963,48628,11261,6142]
def core : Fin 13 → Fin 96 := ![0,1,4,5,2,6,10,3,8,11,13,7,12]
def pair : Fin 15 → Fin 96 := ![14,0,1,3,6,10,11,12,13,9,8,5,7,4,2]
def balanced : Fin 16 → Bool := ![false,false,false,true,false,true,true,true,false,true,true,true,true,true,true,false]

def hit (q : Fin 96) (a : Fin 16) : Bool := (mask q).testBit a.val
def dot (v w : Fin 6 → ZMod 3) := ∑ i,v i*w i
theorem normalized : ∀ q, (∑ i,dual q i)=1 := by decide +kernel
theorem hits_ok : ∀ q a, (hit q a=true ↔ dot (dual q) (col a)≠0) := by decide +kernel
theorem triple_cover : ∀ a b c : Fin 16, ∃ j, hit (core j) a=false ∧ hit (core j) b=false ∧ hit (core j) c=false := by decide +kernel
theorem pair_count : ∀ a, (univ.filter (fun j=>hit (pair j) a=true)).card = if balanced a then 6 else 5 := by decide +kernel
theorem pair_inter : ∀ a b, balanced a=true → balanced b=true →
    (univ.filter (fun j=>hit (pair j) a=true ∧ hit (pair j) b=true)).card = if a=b then 6 else 2 := by decide +kernel
theorem bal_card : (univ.filter (fun a=>balanced a=true)).card=10 := by decide +kernel
end TernaryPF

/- TerCon -/
set_option linter.unusedSectionVars false
namespace TernaryPF
open Finset
open scoped BigOperators
variable {J : Type*} [DecidableEq J]
def selected (s : Finset J) (a : J→Fin 16) (q : Fin 96) := s.filter (fun t=>hit q (a t)=true)
def One (s : Finset J) (a : J→Fin 16) (c : J→ZMod 3) :=
  ∀ i, ∑t∈s,c t*col (a t) i = 1
def Two (s : Finset J) (a b : J→Fin 16) (c : J→ZMod 3) :=
  ∀ i j, ∑t∈s,(c t*col (a t) i)*col (b t) j = 1
def Three (s : Finset J) (a b e : J→Fin 16) (c : J→ZMod 3) :=
  ∀ i j k, ∑t∈s,((c t*col (a t) i)*col (b t) j)*col (e t) k = 1
def weight (c : J→ZMod 3) (q : Fin 96) (a : J→Fin 16) (t : J) := c t*dot (dual q) (col (a t))
theorem contract (s : Finset J) (a : J→Fin 16) (c g : J→ZMod 3) (q : Fin 96) :
    ∑t∈selected s a q,weight c q a t*g t =
      ∑i,dual q i*(∑t∈s,(c t*col (a t) i)*g t) := by
  rw [selected,sum_filter]
  calc
    _ = ∑t∈s,weight c q a t*g t := by
      apply sum_congr rfl
      intro t _
      by_cases h : hit q (a t)=true
      · simp [h]
      · have z : dot (dual q) (col (a t))=0 := by
          by_contra bad
          exact h ((hits_ok q (a t)).mpr bad)
        simp [h,weight,z]
    _ = _ := by
      unfold weight dot
      simp_rw [mul_sum,sum_mul]
      rw [sum_comm]
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro t _
      ring
theorem one_hits {s : Finset J} {a : J→Fin 16} {c : J→ZMod 3} (one : One s a c) (q : Fin 96) :
    ∃t∈s,hit q (a t)=true := by
  by_contra! no
  have empty : selected s a q=∅ := by
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro t ht
    obtain ⟨hs,hy⟩:=Finset.mem_filter.mp ht
    exact no t hs hy
  have h:=contract s a c (fun _=>1) q
  unfold One at one
  simp only [empty,Finset.sum_empty,mul_one,one,normalized] at h
  exact zero_ne_one h
theorem two_to_one {s : Finset J} {a b : J→Fin 16} {c : J→ZMod 3} (h : Two s a b c) (q : Fin 96) :
    One (selected s a q) b (weight c q a) := by
  intro j
  unfold Two at h
  simpa only [h,mul_one,normalized] using contract s a c (fun t=>col (b t) j) q
theorem three_to_two {s : Finset J} {a b e : J→Fin 16} {c : J→ZMod 3} (h : Three s a b e c) (q : Fin 96) :
    Two (selected s a q) b e (weight c q a) := by
  intro j k
  unfold Three at h
  have hv (i : Fin 6) : ∑t∈s,(c t*col (a t) i)*(col (b t) j*col (e t) k)=1 := by
    simpa only [mul_assoc] using h i j k
  simpa only [←mul_assoc,h,normalized,mul_one] using contract s a c (fun t=>col (b t) j*col (e t) k) q
theorem one_lower {s : Finset J} {a : J→Fin 16} {c : J→ZMod 3} (one : One s a c) : 4 ≤ s.card := by
  have more (x y z : Fin 16) : ∃t∈s,a t≠x ∧ a t≠y ∧ a t≠z := by
    obtain ⟨j,hx,hy,hz⟩:=triple_cover x y z
    obtain ⟨t,ht,ok⟩:=one_hits one (core j)
    exact ⟨t,ht,fun e => by simp [e,hx] at ok,fun e => by simp [e,hy] at ok,fun e => by simp [e,hz] at ok⟩
  obtain ⟨t,ht,_⟩:=more 0 0 0
  obtain ⟨u,hu,ut,_,_⟩:=more (a t) (a t) (a t)
  obtain ⟨v,hv,vt,vu,_⟩:=more (a t) (a u) (a u)
  obtain ⟨w,hw,wt,wu,wv⟩:=more (a t) (a u) (a v)
  have ne {x y : J} (h : a x≠a y) : x≠y := fun e=>h (congrArg a e)
  calc
    4=({w,v,u,t}:Finset J).card := by simp [ne ut,ne vt,ne vu,ne wt,ne wu,ne wv]
    _ ≤ s.card := card_le_card (show ({w,v,u,t}:Finset J) ⊆ s by simp [Finset.insert_subset_iff,ht,hu,hv,hw])
end TernaryPF

/- TerTwo -/
namespace TernaryPF
open Finset
open scoped BigOperators
variable {J : Type*} [DecidableEq J]
def ind (q : Fin 96) (a : Fin 16) : ℕ := if hit q a then 1 else 0
def mult (s : Finset J) (a : J→Fin 16) (x : Fin 16) := (s.filter (fun t=>a t=x)).card
theorem sel_sum (s : Finset J) (a : J→Fin 16) (q : Fin 96) :
    (selected s a q).card=∑t∈s,ind q (a t) := by rw [selected,Finset.card_filter];rfl
theorem sum_ind (a : Fin 16) : ∑j,ind (pair j) a = if balanced a then 6 else 5 := by
  rw [←pair_count a,Finset.card_filter]
  rfl
theorem sum_prod_ind (a b : Fin 16) (ha : balanced a=true) (hb : balanced b=true) :
    ∑j,ind (pair j) a * ind (pair j) b=if a=b then 6 else 2 := by
  rw [←pair_inter a b ha hb,Finset.card_filter]
  apply sum_congr rfl
  intro j _
  cases x : hit (pair j) a <;> cases y : hit (pair j) b <;> simp [ind,x,y]
theorem incidence (s : Finset J) (a : J→Fin 16) :
    (∑j,(selected s a (pair j)).card) + (s.filter (fun t=>balanced (a t)=false)).card = 6*s.card := by
  simp_rw [sel_sum]
  rw [sum_comm,Finset.card_filter,←sum_add_distrib]
  calc
    _ = ∑t∈s,6 := by
      apply sum_congr rfl
      intro t _
      rw [sum_ind]
      cases h : balanced (a t) <;> simp
    _ = _ := by simp [Nat.mul_comm]
theorem two_lower {s : Finset J} {a b : J→Fin 16} {c : J→ZMod 3} (h : Two s a b c) : 10 ≤ s.card := by
  have lower (j : Fin 15) : 4 ≤ (selected s a (pair j)).card := one_lower (two_to_one h (pair j))
  have hsum := Finset.sum_le_sum (s:=(univ : Finset (Fin 15))) (fun j _=>lower j)
  simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at hsum
  have e:=incidence s a
  omega
theorem two_rigidity {s : Finset J} {a b : J→Fin 16} {c : J→ZMod 3} (h : Two s a b c)
    (size : s.card=10) (u : Fin 16) (hu : balanced u=true) : mult s a u=1 := by
  have low (j : Fin 15) : 4 ≤ (selected s a (pair j)).card := one_lower (two_to_one h (pair j))
  have hsum := Finset.sum_le_sum (s:=(univ : Finset (Fin 15))) (fun j _=>low j)
  simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at hsum
  have e:=incidence s a
  rw [size] at e
  have none : (s.filter (fun t=>balanced (a t)=false)).card=0 := by omega
  have allb (t : J) (ht : t∈s) : balanced (a t)=true := by
    cases bo : balanced (a t) with
    | true => rfl
    | false =>
      have mem : t∈s.filter (fun v=>balanced (a v)=false) := mem_filter.mpr ⟨ht,bo⟩
      rw [card_eq_zero.mp none] at mem
      exact False.elim (notMem_empty _ mem)
  have four (j : Fin 15) : (selected s a (pair j)).card=4 := by
    by_contra no
    have lt := Finset.sum_lt_sum (s:=(univ : Finset (Fin 15))) (fun k _=>low k)
      ⟨j,mem_univ j,lt_of_le_of_ne (low j) (Ne.symm no)⟩
    simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at lt
    omega
  have wsum : (∑j,ind (pair j) u*(selected s a (pair j)).card) = 24 := by
    simp_rw [four]
    rw [←sum_mul,sum_ind,if_pos hu]
    decide
  have joint : (∑j,ind (pair j) u*(selected s a (pair j)).card) = 2*s.card+4*mult s a u := by
    simp_rw [sel_sum,mul_sum]
    rw [sum_comm]
    calc
      _ = ∑t∈s, (2+4*(if a t=u then 1 else 0)) := by
        apply sum_congr rfl
        intro t ht
        rw [sum_prod_ind u (a t) hu (allb t ht)]
        by_cases he : a t=u
        · simp [he]
        · simp [he,Ne.symm he]
      _ = _ := by rw [sum_add_distrib,←mul_sum,mult,Finset.card_filter];simp [Nat.mul_comm]
  omega
end TernaryPF

/- TerLinear -/
namespace TernaryPF.Certificate
open Finset
open scoped BigOperators
abbrev Vec := Fin 16 → ℤ
structure Row where
  coeff : Vec
  rhs : ℤ
def lhs (row : Row) (x : Vec) := ∑i,row.coeff i*x i
def Holds (row : Row) (x : Vec) := row.rhs ≤ lhs row x
def zero : Row := ⟨fun _=>0,0⟩
def combine (w : ℕ) (a b : Row) : Row := ⟨fun i=>(w:ℤ)*a.coeff i+b.coeff i,(w:ℤ)*a.rhs+b.rhs⟩
def aggregate (rows : List Row) : List (ℕ×ℕ) → Row
  | [] => zero
  | (i,w)::ws => combine w (rows[i]?.getD zero) (aggregate rows ws)
def lower (i : Fin 16) (n : ℤ) : Row := ⟨fun j=>if i=j then 1 else 0,n⟩
def upper (i : Fin 16) (n : ℤ) : Row := ⟨fun j=>if i=j then -1 else 0,-n⟩
theorem zero_holds (x : Vec) : Holds zero x := by simp [Holds,lhs,zero]
theorem combine_holds (x : Vec) (w : ℕ) {a b : Row} (ha : Holds a x) (hb : Holds b x) : Holds (combine w a b) x := by
  unfold Holds lhs at *
  simp only [combine,add_mul,sum_add_distrib,mul_assoc,←mul_sum]
  exact add_le_add (mul_le_mul_of_nonneg_left ha (by positivity)) hb
theorem aggregate_holds (x : Vec) (rows : List Row) (w : List (ℕ×ℕ))
    (h : ∀r∈rows,Holds r x) : Holds (aggregate rows w) x := by
  induction w with
  | nil => exact zero_holds _
  | cons iw ws ih =>
    obtain ⟨i,m⟩:=iw
    apply combine_holds _ _ _ ih
    cases e : rows[i]? with
    | none => exact zero_holds _
    | some r =>
      exact h r (List.mem_iff_getElem?.mpr ⟨i,e⟩)
theorem lower_iff (x : Vec) (i : Fin 16) (b : ℤ) : Holds (lower i b) x ↔ b ≤ x i := by
  simp [Holds,lhs,lower,ite_mul]
theorem upper_iff (x : Vec) (i : Fin 16) (b : ℤ) : Holds (upper i b) x ↔ x i ≤ b := by
  simp [Holds,lhs,upper,ite_mul]
inductive Tree
  | leaf (den : ℕ) (weights : List (ℕ×ℕ))
  | branch (i : Fin 16) (b : ℤ) (low high : Tree)
def valid (rows : List Row) : Tree → Bool
  | .leaf den weights =>
    let r:=aggregate rows weights
    decide (27*(den:ℤ)<r.rhs ∧ ∀i,r.coeff i≤(den:ℤ))
  | .branch i b low high =>
    valid (rows++[upper i b]) low && valid (rows++[lower i (b+1)]) high
theorem sound (tr : Tree) (rows : List Row) (ok : valid rows tr=true) (x : Vec)
    (positive : ∀i,0 ≤ x i) (limit : ∑i,x i ≤ 27) (h : ∀r∈rows,Holds r x) : False := by
  induction tr generalizing rows with
  | leaf d w =>
    have q := of_decide_eq_true ok
    have holds:=aggregate_holds x rows w h
    let r:=aggregate rows w
    change r.rhs ≤ ∑i,r.coeff i*x i at holds
    change 27*(d:ℤ)<r.rhs ∧ ∀i,r.coeff i≤(d:ℤ) at q
    have e : (∑i,r.coeff i*x i) ≤ ∑i,(d:ℤ)*x i :=
      sum_le_sum (fun i _=>mul_le_mul_of_nonneg_right (q.2 i) (positive i))
    rw [←mul_sum] at e
    have b := mul_le_mul_of_nonneg_left limit (show 0≤(d:ℤ) by positivity)
    linarith
  | branch i b lo hi low high =>
    obtain ⟨g,f⟩:=Bool.and_eq_true_iff.mp ok
    by_cases small : x i≤b
    · apply low _ g
      intro r hr
      rcases List.mem_append.mp hr with hold|hold
      · exact h r hold
      · obtain rfl:=List.mem_singleton.mp hold
        exact (upper_iff x _ _).mpr small
    · apply high _ f
      intro r hr
      rcases List.mem_append.mp hr with hold|hold
      · exact h r hold
      · obtain rfl:=List.mem_singleton.mp hold
        exact (lower_iff x _ _).mpr (by omega)
end TernaryPF.Certificate

/- TerRareData -/
namespace TernaryPF.Rare
open Finset Certificate
open scoped BigOperators
set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
abbrev Code := Fin 17 × Fin 17
def seed : Fin 8 → Code := ![(16,16),(0,16),(3,16),(0,0),(3,3),(0,1),(3,5),(0,3)]
def cert : Fin 8 → Tree := ![(.leaf 4 [(2,1),(4,1),(5,1),(6,1),(10,1),(11,1),(12,1),(14,1),(18,2)]),(.leaf 4 [(0,1),(1,1),(3,1),(7,1),(8,1),(9,1),(10,1),(11,1),(12,1),(14,1),(96,4)]),(.branch 5 (2) (.leaf 2 [(1,1),(2,1),(5,1),(8,1),(11,1),(14,1),(112,4)]) (.branch 3 (1) (.leaf 2 [(0,1),(2,1),(4,1),(7,1),(10,1),(14,1),(113,4)]) (.branch 9 (2) (.leaf 2 [(0,1),(1,1),(2,1),(9,1),(12,1),(13,1),(114,4)]) (.branch 6 (2) (.leaf 2 [(3,1),(4,1),(5,1),(9,1),(12,1),(14,1),(115,4)]) (.branch 10 (2) (.leaf 2 [(0,1),(3,1),(4,1),(8,1),(11,1),(13,1),(116,4)]) (.leaf 2 [(6,1),(7,1),(15,1),(112,2),(114,2),(115,2),(116,2)])))))),(.leaf 4 [(0,1),(1,1),(3,1),(7,1),(8,1),(9,1),(10,1),(11,1),(12,1),(14,1),(96,4)]),(.leaf 4 [(1,1),(2,1),(3,1),(4,1),(8,1),(9,1),(11,1),(12,1),(27,2)]),(.leaf 4 [(0,1),(1,1),(3,1),(7,1),(8,1),(9,1),(10,1),(11,1),(12,1),(14,1),(96,4)]),(.branch 0 (0) (.branch 6 (3) (.branch 5 (2) (.branch 1 (0) (.branch 12 (2) (.branch 11 (2) (.leaf 1 [(3,1),(5,1),(7,1),(12,1),(113,2),(115,2),(116,2),(117,2)]) (.leaf 2 [(1,1),(2,1),(8,1),(14,1),(23,1),(114,2),(117,2)])) (.leaf 2 [(2,1),(8,1),(11,1),(14,1),(17,1),(114,2),(116,2)])) (.leaf 2 [(4,1),(5,1),(6,1),(13,1),(22,1),(112,2),(115,2)])) (.branch 10 (2) (.leaf 2 [(3,1),(4,1),(6,1),(13,1),(20,1),(112,2),(114,2),(115,2)]) (.leaf 4 [(2,1),(3,1),(6,1),(7,1),(10,1),(12,1),(13,1),(14,1),(17,1),(114,2),(115,2)]))) (.leaf 4 [(0,1),(1,1),(6,1),(7,1),(8,1),(10,1),(11,1),(13,1),(22,1),(113,4)])) (.branch 1 (0) (.leaf 2 [(3,1),(7,1),(8,1),(12,1),(22,1),(112,2),(113,2)]) (.branch 3 (2) (.branch 7 (2) (.leaf 2 [(6,1),(7,1),(8,1),(9,1),(13,1),(14,1),(115,4)]) (.leaf 6 [(0,2),(1,2),(3,1),(4,1),(5,1),(9,1),(10,2),(11,2),(12,1),(14,1),(112,4),(113,4),(115,4)])) (.leaf 7 [(1,2),(3,1),(5,1),(6,2),(8,1),(9,1),(11,2),(12,2),(13,1),(14,1),(18,1),(23,1),(112,2),(113,2),(114,6)])))),(.leaf 4 [(0,1),(1,1),(3,1),(7,1),(8,1),(9,1),(10,1),(11,1),(12,1),(14,1),(96,4)])]
def moveA : Bool → Fin 16 → Fin 16
  | false => ![0,1,2,3,4,5,6,7,15,14,13,12,11,10,9,8]
  | true => ![1,2,4,7,8,11,13,14,15,12,10,9,6,5,3,0]
def moveR : Bool → Fin 17 → Fin 17
  | false => ![0,1,2,3,4,5,6,7,15,14,13,12,11,10,9,8,16]
  | true => ![1,2,4,7,8,11,13,14,15,12,10,9,6,5,3,0,16]
def moveQ : Bool → Fin 96 → Fin 96
  | false => ![10,11,2,12,4,5,13,7,8,9,0,1,3,6,14,20,21,23,26,19,15,16,22,17,24,25,18,27,28,29,44,31,46,33,34,73,74,75,43,39,40,47,83,38,30,89,32,41,61,90,50,51,64,53,67,91,56,57,92,94,95,48,63,62,52,66,65,54,68,69,71,70,72,35,36,37,77,76,78,79,81,80,82,42,84,85,87,86,88,45,49,55,58,93,59,60]
  | true => ![13,5,7,4,8,12,2,9,11,10,14,0,1,3,6,19,20,21,23,26,18,25,27,24,28,17,22,29,16,15,82,95,84,73,74,94,83,38,40,75,66,79,92,89,32,91,61,64,31,50,51,53,33,57,34,39,63,90,67,41,30,35,54,55,36,47,58,37,52,46,68,62,78,87,93,88,44,59,48,43,69,65,85,81,42,45,72,70,56,77,49,60,76,71,80,86]
def witness : Fin 17 → Fin 17 → Fin 8 × ℕ := ![![(3,0),(5,0),(5,10858),(7,0),(5,173722),(7,10666),(7,42602),(7,10906010),(5,2715),(7,10905),(7,42649),(7,2726505),(7,681626),(7,10662),(7,2726),(5,2726),(1,0)],![(5,3),(3,2),(5,2),(7,10906),(5,43434),(7,42650),(7,2726506),(7,2),(5,43431),(7,10906022),(7,170598),(7,42666),(7,43622),(7,170410),(7,43624042),(5,10859),(1,2)],![(5,43435),(5,11),(3,10),(7,174496170),(5,10),(7,681642),(7,174490),(7,43626),(5,173738),(7,41),(7,682394),(7,170602),(7,682409),(7,2729577),(7,10),(5,173723),(1,10)],![(7,3),(7,43627),(7,697984683),(4,0),(7,171),(6,0),(6,10858),(6,43418),(7,2792107),(6,9898),(6,617),(6,169),(6,42),(6,154),(6,39593),(7,10906011),(2,0)],![(5,694891),(5,173739),(5,43),(7,42),(3,42),(7,10918310),(7,2729638),(7,697984682),(5,42),(7,682410),(7,2729578),(7,665),(7,166),(7,697962),(7,174506),(5,169),(1,42)],![(7,42667),(7,170603),(7,2726571),(6,3),(7,43673243),(4,10666),(6,9835),(6,2475),(7,10921575),(6,39338),(6,698794),(6,2529895),(6,632475),(6,2517606),(6,157353),(7,2730395),(2,10666)],![(7,170411),(7,10906027),(7,697963),(6,42602),(7,10918555),(6,2458),(4,666),(6,666),(7,2667),(6,615),(6,43674),(6,632474),(6,158363),(6,158362),(6,155),(7,10663),(2,666)],![(7,43624043),(7,11),(7,174507),(6,158374),(7,2791938731),(6,618),(6,170),(4,2),(7,683),(6,678),(6,2470),(6,2),(6,9),(6,9881),(6,2713),(7,2727),(2,2)],![(5,678),(5,10857),(5,173721),(7,698026),(5,171),(7,2730393),(7,666),(7,170),(3,170),(7,2662),(7,10665),(7,42601),(7,2729642),(7,170649),(7,681625),(5,170),(1,170)],![(7,43623),(7,43624091),(7,167),(6,39595),(7,2729643),(6,157355),(6,153),(6,2662),(7,10651),(4,41),(6,2729),(6,10857),(6,9897),(6,39529),(6,41),(7,681627),(2,41)],![(7,170599),(7,682395),(7,2729579),(6,2471),(7,10918315),(6,2517610),(6,157350),(6,9883),(7,42663),(6,10665),(4,10665),(6,9831),(6,39337),(6,629402),(6,39531),(7,170651),(2,10665)],![(7,10906023),(7,170667),(7,682411),(6,665),(7,2663),(6,632473),(6,158361),(6,11),(7,170407),(6,42601),(6,2457),(4,665),(6,157354),(6,39339),(6,9899),(7,43674279),(2,665)],![(7,2726507),(7,174491),(7,2729639),(6,166),(7,667),(6,158118),(6,39590),(6,39),(7,10918571),(6,39591),(6,10918),(6,629417),(4,166),(6,614),(6,10650),(7,42603),(2,166)],![(7,42651),(7,681643),(7,10918311),(6,619),(7,2791851),(6,633450),(6,629401),(6,39527),(7,682599),(6,158119),(6,174698),(6,9834),(6,2459),(4,2666),(6,2666),(7,10667),(2,2666)],![(7,10907),(7,174496171),(7,43),(6,10854),(7,698027),(6,39526),(6,38),(6,10649),(7,2726503),(6,10),(6,9882),(6,2474),(6,2714),(6,682),(4,10),(7,2731),(2,10)],![(5,682),(5,2714),(5,43430),(7,2726502),(5,679),(7,682598),(7,2665),(7,681),(5,681),(7,170406),(7,42662),(7,10918569),(7,10650),(7,2666),(7,682),(3,681),(1,681)],![(1,3),(1,11),(1,43),(2,3),(1,171),(2,42667),(2,2667),(2,11),(1,683),(2,167),(2,42663),(2,2663),(2,667),(2,10667),(2,43),(1,2727),(0,0)]]
def depth : ℕ := 16
end TernaryPF.Rare

/- TerRare -/
namespace TernaryPF.Rare
open Finset Certificate
open scoped BigOperators
set_option maxRecDepth 100000
set_option maxHeartbeats 4000000
def part (u : Fin 17) (i : Fin 16) : ℕ := if u.val=i.val then 1 else 0
def freq (r : Code) (i : Fin 16) := part r.1 i + part r.2 i
def demand (r : Code) (q : Fin 96) : ℕ := 10+if (∑i,freq r i*ind q i)=1 then 0 else 1
def testRow (r : Code) (q : Fin 96) : Row := ⟨fun i=>(ind q i:ℤ),(demand r q:ℤ)⟩
def rows (r : Code) : List Row :=
  List.ofFn (testRow r) ++ List.ofFn (fun i=>lower i (freq r i))
def Impossible (r : Code) :=
  ∀ x : Fin 16→ℕ, (∑i,x i)≤27 → (∀i,freq r i ≤ x i) →
    (∀q,demand r q ≤ ∑i,ind q i*x i) → False
theorem valid_seeds : ∀ k : Fin 8,valid (rows (seed k)) (cert k)=true := by decide +kernel
theorem seed_impossible (k : Fin 8) : Impossible (seed k) := by
  intro x sumle contains cuts
  apply sound _ _ (valid_seeds k) (fun i=>(x i:ℤ)) (fun _=>by positivity)
  · exact_mod_cast sumle
  · intro row hr
    rcases List.mem_append.mp hr with h|h
    · obtain ⟨q,rfl⟩:=List.mem_ofFn.mp h
      change (demand (seed k) q:ℤ) ≤ ∑i,(ind q i:ℤ)*(x i:ℤ)
      exact_mod_cast cuts q
    · obtain ⟨i,rfl⟩:=List.mem_ofFn.mp h
      apply (lower_iff _ _ _).mpr
      exact_mod_cast contains i
def move (g : Bool) (r : Code) : Code := (moveR g r.1,moveR g r.2)
theorem mov_bij : ∀ g,Function.Bijective (moveA g) := by decide +kernel
theorem mov_ind : ∀ g q i,ind (moveQ g q) (moveA g i)=ind q i := by decide +kernel
theorem mov_part : ∀ g u i,part (moveR g u) (moveA g i)=part u i := by decide +kernel
theorem mov_freq (g : Bool) (r : Code) (i : Fin 16) : freq (move g r) (moveA g i)=freq r i := by
  simp [move,freq,mov_part]
theorem mov_dem (g : Bool) (r : Code) (q : Fin 96) : demand (move g r) (moveQ g q)=demand r q := by
  unfold demand
  rw [←(mov_bij g).sum_comp (fun i=>freq (move g r) i*ind (moveQ g q) i)]
  simp only [mov_freq,mov_ind]
theorem move_imp (g : Bool) (r : Code) (h : Impossible r) : Impossible (move g r) := by
  intro x sumle contains cuts
  apply h (fun i=>x (moveA g i))
  · simpa only [(mov_bij g).sum_comp] using sumle
  · intro i
    simpa only [mov_freq] using contains (moveA g i)
  · intro q
    have e:=cuts (moveQ g q)
    rw [←(mov_bij g).sum_comp (fun i=>ind (moveQ g q) i*x i),mov_dem] at e
    simpa only [mov_ind] using e
theorem flip_imp (r : Code) (h : Impossible r) : Impossible r.swap := by
  intro x sumle contains cuts
  have e : freq r.swap=freq r := by funext i; exact Nat.add_comm _ _
  apply h x sumle
  · simpa only [e] using contains
  · intro q
    simpa only [demand,e] using cuts q
def step (k : ℕ) (r : Code) : Code :=
  if k=0 then r else if k=1 then move false r else if k=2 then move true r else r.swap
theorem step_imp (k : ℕ) (r : Code) (h : Impossible r) : Impossible (step k r) := by
  unfold step
  split
  · exact h
  split
  · exact move_imp false r h
  split
  · exact move_imp true r h
  · exact flip_imp r h
def follow : ℕ → ℕ → Code → Code
  | 0,_,r=>r
  | n+1,w,r=>step (w%4) (follow n (w/4) r)
theorem follow_imp (n w : ℕ) (r : Code) (h : Impossible r) : Impossible (follow n w r) := by
  induction n generalizing w with
  | zero => exact h
  | succ n ih => exact step_imp _ _ (ih (w/4))
theorem coverage : ∀ i j : Fin 17,follow depth (witness i j).2 (seed (witness i j).1)=(i,j) := by decide +kernel
theorem all_impossible (r : Code) : Impossible r := by
  obtain ⟨i,j⟩:=r
  rw [←coverage i j]
  exact follow_imp depth (witness i j).2 (seed (witness i j).1) (seed_impossible (witness i j).1)
end TernaryPF.Rare

/- TerBound -/
namespace TernaryPF
open Finset
open scoped BigOperators
variable {J : Type*} [DecidableEq J]
theorem mult_sum (s : Finset J) (a : J→Fin 16) : ∑i,mult s a i=s.card := by
  simpa [mult] using sum_card_fiberwise_eq_card_filter s univ a
theorem mult_hit (s : Finset J) (a : J→Fin 16) (q : Fin 96) :
    ∑i,ind q i*mult s a i=(selected s a q).card := by
  simp_rw [mult,Finset.card_filter,mul_sum]
  rw [sum_comm,sel_sum]
  apply sum_congr rfl
  intro t _
  simp [mul_ite]
theorem rare_exists (s : Finset J) (b : J→Fin 16) (size : s.card≤27) :
    ∃u,balanced u=true ∧ mult s b u≤2 := by
  by_contra! h
  let B:=univ.filter (fun i=>balanced i=true)
  have ge : ∀i∈B,3 ≤ mult s b i := by
    intro i hi
    exact h i (mem_filter.mp hi).2
  have lo:=sum_le_sum ge
  have cards : B.card=10:=bal_card
  have lim : (∑i∈B,mult s b i) ≤ s.card := by
    rw [←mult_sum s b]
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _=>Nat.zero_le _)
  simp only [sum_const,cards,smul_eq_mul] at lo
  omega
theorem part_some (a i : Fin 16) : Rare.part a.castSucc i=if a=i then 1 else 0 := by simp [Rare.part,Fin.ext_iff]
theorem part_none (i : Fin 16) : Rare.part 16 i=0 := by
  have h : 16 ≠ i.val := by omega
  simpa [Rare.part] using (show (if (16:ℕ)=i.val then 1 else 0)=0 by simp [h])
theorem encode (t : Finset J) (a : J→Fin 16) (h : t.card≤2) :
    ∃ r : Rare.Code, ∀i,Rare.freq r i=mult t a i := by
  by_cases he : t.card=0
  · have ht:=card_eq_zero.mp he
    exact ⟨(16,16),by simp [Rare.freq,part_none,mult,ht]⟩
  by_cases hs : t.card=1
  · obtain ⟨v,rfl⟩:=card_eq_one.mp hs
    refine ⟨((a v).castSucc,16),?_⟩
    intro i
    simp only [Rare.freq,part_some,part_none,add_zero,mult,Finset.card_filter,sum_singleton]
  have h2 : t.card=2 := by omega
  obtain ⟨v,w,ne,rfl⟩:=card_eq_two.mp h2
  refine ⟨((a v).castSucc,(a w).castSucc),?_⟩
  intro i
  simp only [Rare.freq,part_some,mult,Finset.card_filter,sum_insert (show v∉({w}:Finset J) by simpa using ne),sum_singleton]
theorem three_lower {s : Finset J} {a b e : J→Fin 16} {c : J→ZMod 3} (h : Three s a b e c) : 28 ≤ s.card := by
  by_contra! no
  have lim : s.card≤27 := by omega
  obtain ⟨u,bu,small⟩:=rare_exists s b lim
  let t:=s.filter (fun j=>b j=u)
  obtain ⟨r,freq⟩:=encode t a small
  apply Rare.all_impossible r (mult s a) (by simpa only [mult_sum] using lim)
  · intro i
    rw [freq]
    exact card_le_card (filter_subset_filter (fun j=>a j=i) (filter_subset _ _))
  · intro q
    rw [mult_hit]
    have h2:=three_to_two h q
    have lo:=two_lower h2
    by_cases eq : (selected s a q).card=10
    · have one:=two_rigidity h2 eq u bu
      have ist : mult (selected s a q) b u=(selected t a q).card := by
        unfold mult selected t
        congr 1
        ext j
        simp [and_left_comm,and_assoc,and_comm]
      have unit : (∑i,Rare.freq r i*ind q i)=1 := by
        simpa only [freq,mul_comm,mult_hit,ist] using (show (selected t a q).card=1 from ist ▸ one)
      simp [Rare.demand,unit,eq]
    · have eleven : 11 ≤ (selected s a q).card := by omega
      unfold Rare.demand
      split <;> omega
def Four (s : Finset J) (a b e f : J→Fin 16) (c : J→ZMod 3) :=
  ∀ i j k l,∑t∈s,(((c t*col (a t) i)*col (b t) j)*col (e t) k)*col (f t) l=1
theorem four_to_three {s : Finset J} {a b e f : J→Fin 16} {c : J→ZMod 3} (h : Four s a b e f c) (q : Fin 96) :
    Three (selected s a q) b e f (weight c q a) := by
  intro j k l
  unfold Four at h
  simpa only [←mul_assoc,h,mul_one,normalized] using
    contract s a c (fun t=>(col (b t) j*col (e t) k)*col (f t) l) q
theorem four_lower {s : Finset J} {a b e f : J→Fin 16} {c : J→ZMod 3} (h : Four s a b e f c) : 70 ≤ s.card := by
  have lower (j : Fin 15) : 28 ≤ (selected s a (pair j)).card := three_lower (four_to_three h (pair j))
  have hsum:=sum_le_sum (s:=(univ : Finset (Fin 15))) (fun j _=>lower j)
  simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at hsum
  have e:=incidence s a
  omega
end TernaryPF

/- TerUpper -/
namespace TernaryPF
open Finset
open scoped BigOperators
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
def positions : Fin 6 → Fin 3 → ℕ := ![![0,4,8],![0,5,7],![1,3,8],![1,5,6],![2,3,7],![2,4,6]]
def parity : Fin 6 → ZMod 3 := ![1,2,2,1,1,2]
def signLabel (m : Fin 512) : Fin 16 := Fin.ofNat 16 (25712106728014859309374236047791046225113823302897984815664687699210229710054614438225066237941653839692336918415253581387741787695165355812559463336540771393890368878077530144547047750186979225942464139681734755205567247641724519958515840209095183347217968252927094785922380695204988228421926918896270211460543943815132362318372202637249806384193068209710568385602135622665784259046551677852677994167492179196705762176233906468001073492381613575908159479307241710675385330334933767575964544711076426549845057341846404980493352677573304837534636412947760413115790964492012455008858557304807543533804887178485145918140 >>> (4*m.val))
def realize : Fin 16 → Fin 512 := ![485,481,491,495,489,493,487,483,500,496,506,510,504,508,502,498]
def edgeProfile (m : Fin 512) (i : Fin 6) : ZMod 3 :=
  parity i * ∏j : Fin 3, if m.val.testBit (positions i j) then 2 else 1
def oneA : Fin 4 → Fin 16 := ![3,5,6,7]
def twoA : Fin 10 → Fin 16 := ![3,5,6,7,9,10,11,12,13,14]
def th0 : Fin 28 → Fin 16 := ![3,5,9,14,3,3,5,5,3,5,9,9,14,9,14,14,6,10,6,13,11,10,12,12,13,11,7,7]
def th1 : Fin 28 → Fin 16 := ![3,5,9,14,5,9,3,9,14,14,14,3,5,5,9,3,10,13,11,6,12,12,6,7,7,13,10,11]
def th2 : Fin 28 → Fin 16 := ![3,5,9,14,9,14,14,3,5,9,3,5,3,14,5,9,13,6,12,10,6,7,11,10,11,7,12,13]
def th3 : Fin 28 → ZMod 3 := ![2,2,2,1,2,1,1,2,1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
def fo0 : Fin 70 → Fin 16 := ![13,6,12,11,11,10,6,12,7,10,10,6,13,11,7,13,6,7,13,13,6,12,11,9,9,12,7,10,6,14,14,12,10,7,10,14,9,11,11,5,5,7,13,5,12,3,3,3,5,9,3,14,3,3,5,5,3,9,9,14,14,5,14,9,12,7,13,11,6,10]
def fo1 : Fin 70 → Fin 16 := ![11,12,10,6,13,7,13,6,13,6,12,11,9,7,10,6,14,12,10,7,10,14,9,11,13,11,11,5,9,12,6,7,13,5,14,10,6,12,3,7,10,3,5,13,3,7,11,12,5,9,3,14,5,9,3,14,14,5,3,3,5,9,9,14,12,7,13,11,6,10]
def fo2 : Fin 70 → Fin 16 := ![6,10,6,13,9,13,11,14,10,12,14,9,11,12,5,9,12,11,7,5,14,10,6,13,6,7,3,7,13,6,10,3,5,13,6,12,11,3,7,10,13,12,10,7,11,11,12,7,5,9,3,14,14,5,9,3,9,3,14,5,9,14,3,5,12,7,13,11,6,10]
def fo3 : Fin 70 → Fin 16 := ![9,14,14,9,6,5,9,10,5,14,6,13,6,3,13,11,10,3,5,10,12,6,13,6,11,3,12,13,11,10,12,11,7,10,12,6,13,7,12,13,7,11,7,10,7,12,7,11,5,9,3,14,9,14,14,9,5,14,5,9,3,3,5,3,12,7,13,11,6,10]
def fo4 : Fin 70 → ZMod 3 := ![2,1,1,2,2,2,2,1,2,1,1,2,2,2,2,2,1,2,2,2,1,1,2,2,2,2,2,2,2,1,1,2,2,2,1,1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1,1]

theorem one_upper : One univ oneA (fun _=>1) := by unfold One; decide +kernel
theorem two_upper : Two univ twoA twoA (fun _=>1) := by unfold Two; decide +kernel
end TernaryPF

/- TerThree -/
namespace TernaryPF
open Finset
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
theorem thRow0 : ∀ j k, ∑t : Fin 28,((th3 t*col (th0 t) 0)*col (th1 t) j)*col (th2 t) k=1 := by decide +kernel
theorem thRow1 : ∀ j k, ∑t : Fin 28,((th3 t*col (th0 t) 1)*col (th1 t) j)*col (th2 t) k=1 := by decide +kernel
theorem thRow2 : ∀ j k, ∑t : Fin 28,((th3 t*col (th0 t) 2)*col (th1 t) j)*col (th2 t) k=1 := by decide +kernel
theorem thRow3 : ∀ j k, ∑t : Fin 28,((th3 t*col (th0 t) 3)*col (th1 t) j)*col (th2 t) k=1 := by decide +kernel
theorem thRow4 : ∀ j k, ∑t : Fin 28,((th3 t*col (th0 t) 4)*col (th1 t) j)*col (th2 t) k=1 := by decide +kernel
theorem thRow5 : ∀ j k, ∑t : Fin 28,((th3 t*col (th0 t) 5)*col (th1 t) j)*col (th2 t) k=1 := by decide +kernel
theorem three_upper : Three univ th0 th1 th2 th3 := by
  intro i
  fin_cases i
  · exact thRow0
  · exact thRow1
  · exact thRow2
  · exact thRow3
  · exact thRow4
  · exact thRow5
end TernaryPF

/- TerEdges -/
namespace TernaryPF
open Finset
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
theorem col_to_edge : ∀ a i,edgeProfile (realize a) i=col a i := by decide +kernel
theorem edgeCoord0 : ∀ m,edgeProfile m 0=edgeProfile m 0*col (signLabel m) 0 := by decide +kernel
theorem edgeCoord1 : ∀ m,edgeProfile m 1=edgeProfile m 0*col (signLabel m) 1 := by decide +kernel
theorem edgeCoord2 : ∀ m,edgeProfile m 2=edgeProfile m 0*col (signLabel m) 2 := by decide +kernel
theorem edgeCoord3 : ∀ m,edgeProfile m 3=edgeProfile m 0*col (signLabel m) 3 := by decide +kernel
theorem edgeCoord4 : ∀ m,edgeProfile m 4=edgeProfile m 0*col (signLabel m) 4 := by decide +kernel
theorem edgeCoord5 : ∀ m,edgeProfile m 5=edgeProfile m 0*col (signLabel m) 5 := by decide +kernel
theorem edge_to_col (m : Fin 512) (i : Fin 6) : edgeProfile m i=edgeProfile m 0*col (signLabel m) i := by
  fin_cases i
  · exact edgeCoord0 m
  · exact edgeCoord1 m
  · exact edgeCoord2 m
  · exact edgeCoord3 m
  · exact edgeCoord4 m
  · exact edgeCoord5 m
end TernaryPF

/- TerFour -/
namespace TernaryPF
open Finset
set_option maxRecDepth 100000
set_option maxHeartbeats 10000000
theorem foRow0 : ∀ j k l, ∑t : Fin 70,(((fo4 t*col (fo0 t) 0)*col (fo1 t) j)*col (fo2 t) k)*col (fo3 t) l=1 := by decide +kernel
theorem foRow1 : ∀ j k l, ∑t : Fin 70,(((fo4 t*col (fo0 t) 1)*col (fo1 t) j)*col (fo2 t) k)*col (fo3 t) l=1 := by decide +kernel
theorem foRow2 : ∀ j k l, ∑t : Fin 70,(((fo4 t*col (fo0 t) 2)*col (fo1 t) j)*col (fo2 t) k)*col (fo3 t) l=1 := by decide +kernel
theorem foRow3 : ∀ j k l, ∑t : Fin 70,(((fo4 t*col (fo0 t) 3)*col (fo1 t) j)*col (fo2 t) k)*col (fo3 t) l=1 := by decide +kernel
theorem foRow4 : ∀ j k l, ∑t : Fin 70,(((fo4 t*col (fo0 t) 4)*col (fo1 t) j)*col (fo2 t) k)*col (fo3 t) l=1 := by decide +kernel
theorem foRow5 : ∀ j k l, ∑t : Fin 70,(((fo4 t*col (fo0 t) 5)*col (fo1 t) j)*col (fo2 t) k)*col (fo3 t) l=1 := by decide +kernel
theorem four_upper : Four univ fo0 fo1 fo2 fo3 fo4 := by
  intro i
  fin_cases i
  · exact foRow0
  · exact foRow1
  · exact foRow2
  · exact foRow3
  · exact foRow4
  · exact foRow5
end TernaryPF

/- TerExact -/
namespace TernaryPF
open Finset
def sizes₁ : Set ℕ := {n | ∃ (a : Fin n → Fin 16) (c : Fin n → ZMod 3), One univ a c}
def sizes₂ : Set ℕ := {n | ∃ (a b : Fin n → Fin 16) (c : Fin n → ZMod 3), Two univ a b c}
def sizes₃ : Set ℕ := {n | ∃ (a b e : Fin n → Fin 16) (c : Fin n → ZMod 3), Three univ a b e c}
def sizes₄ : Set ℕ := {n | ∃ (a b e f : Fin n → Fin 16) (c : Fin n → ZMod 3), Four univ a b e f c}

theorem exact_counts : IsLeast sizes₁ 4 ∧ IsLeast sizes₂ 10 ∧
    IsLeast sizes₃ 28 ∧ IsLeast sizes₄ 70 := by
  refine ⟨⟨⟨oneA, _, one_upper⟩, ?_⟩, ⟨⟨twoA, twoA, _, two_upper⟩, ?_⟩,
    ⟨⟨th0, th1, th2, th3, three_upper⟩, ?_⟩,
    ⟨⟨fo0, fo1, fo2, fo3, fo4, four_upper⟩, ?_⟩⟩
  · rintro n ⟨a, c, h⟩
    simpa using one_lower h
  · rintro n ⟨a, b, c, h⟩
    simpa using two_lower h
  · rintro n ⟨a, b, e, c, h⟩
    simpa using three_lower h
  · rintro n ⟨a, b, e, f, c, h⟩
    simpa using four_lower h
end TernaryPF
#print axioms TernaryPF.exact_counts
#print axioms TernaryPF.edge_to_col