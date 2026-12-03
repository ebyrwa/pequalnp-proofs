import TernaryComplete
namespace PfaffianUnitCuts
open Finset TernaryPF
open scoped BigOperators
set_option maxRecDepth 60000
set_option maxHeartbeats 5000000
def sign : Fin 16 → Fin 6 → ℤ := ![![1,1,1,1,1,-1],![1,1,1,1,-1,1],![1,1,1,-1,1,1],![1,1,1,-1,-1,-1],![1,1,-1,1,1,1],![1,1,-1,1,-1,-1],![1,1,-1,-1,1,-1],![1,1,-1,-1,-1,1],![1,-1,1,1,1,1],![1,-1,1,1,-1,-1],![1,-1,1,-1,1,-1],![1,-1,1,-1,-1,1],![1,-1,-1,1,1,-1],![1,-1,-1,1,-1,1],![1,-1,-1,-1,1,1],![1,-1,-1,-1,-1,-1]]
def witness : Fin 96 → Fin 6 → ℤ := ![![-1,1,-1,1,1,1],![-1,1,1,-1,1,1],![1,1,1,1,-1,-1],![-1,1,1,1,-1,1],![1,1,1,-1,1,-1],![1,1,-1,1,1,-1],![-1,1,1,1,1,-1],![1,1,1,-1,-1,1],![1,1,-1,1,-1,1],![1,1,-1,-1,1,1],![1,-1,-1,1,1,1],![1,-1,1,-1,1,1],![1,-1,1,1,-1,1],![1,-1,1,1,1,-1],![-1,-1,1,1,1,1],![0,1,1,0,0,0],![0,1,0,1,0,0],![0,1,0,0,1,0],![0,1,0,0,0,1],![1,1,0,0,0,0],![1,0,1,0,0,0],![1,0,0,1,0,0],![0,0,0,0,1,1],![1,0,0,0,1,0],![0,0,0,1,0,1],![0,0,1,0,0,1],![1,0,0,0,0,1],![0,0,0,1,1,0],![0,0,1,0,1,0],![0,0,1,1,0,0],![1,-1,-1,-1,1,3],![1,1,3,-1,-1,-1],![1,-1,-1,1,3,-1],![1,1,-1,3,-1,-1],![1,1,-1,-1,3,-1],![-1,1,3,-1,-1,1],![-1,1,-1,3,-1,1],![-1,1,-1,-1,3,1],![1,-1,-1,3,1,-1],![1,1,-1,-1,-1,3],![-1,-1,3,1,-1,1],![1,-1,-1,1,-1,3],![-1,1,3,-1,1,-1],![-1,1,-1,3,1,-1],![-1,1,-1,-1,1,3],![-1,1,3,1,-1,-1],![-1,1,-1,1,3,-1],![-1,1,-1,1,-1,3],![-1,1,1,3,-1,-1],![-3,1,1,1,1,1],![1,1,1,1,1,-3],![1,1,1,1,-3,1],![-1,1,1,-1,3,-1],![1,1,1,-3,1,1],![-1,1,1,-1,-1,3],![3,1,1,-1,-1,-1],![-1,-1,3,1,1,-1],![1,1,-3,1,1,1],![3,1,-1,1,-1,-1],![3,1,-1,-1,1,-1],![3,1,-1,-1,-1,1],![1,-1,1,3,-1,-1],![3,-1,1,1,-1,-1],![-1,3,1,1,-1,-1],![1,-1,1,-1,3,-1],![3,-1,1,-1,1,-1],![-1,3,1,-1,1,-1],![1,-1,1,-1,-1,3],![-1,-1,1,1,-1,3],![-1,-1,1,-1,1,3],![3,-1,-1,1,1,-1],![-1,3,-1,1,1,-1],![-1,-1,-1,1,1,3],![1,-1,3,-1,-1,1],![1,-1,-1,3,-1,1],![1,-1,-1,-1,3,1],![3,-1,1,-1,-1,1],![-1,3,1,-1,-1,1],![-1,-1,1,1,3,-1],![-1,-1,1,-1,3,1],![3,-1,-1,1,-1,1],![-1,3,-1,1,-1,1],![-1,-1,-1,1,3,1],![1,-1,3,-1,1,-1],![-1,-1,1,3,-1,1],![-1,-1,1,3,1,-1],![3,-1,-1,-1,1,1],![-1,3,-1,-1,1,1],![-1,-1,-1,3,1,1],![1,-1,3,1,-1,-1],![1,-3,1,1,1,1],![1,3,1,-1,-1,-1],![1,3,-1,1,-1,-1],![-1,-1,3,-1,1,1],![1,3,-1,-1,1,-1],![1,3,-1,-1,-1,1]]
theorem target_value : ∀ q, ∑i, witness q i=2 := by decide +kernel
theorem outside : ∀ q a, hit q a=false → ∑i, witness q i * sign a i=0 := by decide +kernel

variable {R J : Type*} [CommRing R] [DecidableEq J]
def Represents {n : ℕ} (s : Finset J) (a : J → Fin n → Fin 16) (c : J → R) (r : R) : Prop :=
  ∀ x : Fin n → Fin 6, ∑t∈s, c t * ∏j, (sign (a t j) (x j) : R) = r

theorem hits {n : ℕ} {s : Finset J} {a : J → Fin n → Fin 16} {c : J → R} {r : R}
    (h : Represents s a c r) (hn : (2:R)^n * r ≠ 0) (q : Fin n → Fin 96) :
    ∃ t ∈ s, ∀ j, hit (q j) (a t j)=true := by
  by_contra! no
  apply hn
  have two (j : Fin n) : ∑ i, (witness (q j) i : R)=2 := by
    simpa only [Int.cast_sum,Int.cast_ofNat] using congrArg (fun z : ℤ => (z:R)) (target_value (q j))
  have cap (t : J) (ht : t∈s) : ∏j, (∑i, (witness (q j) i : R)*(sign (a t j) i : R))=0 := by
    obtain ⟨j,hj⟩:=no t ht
    apply Finset.prod_eq_zero (mem_univ j)
    have hh : hit (q j) (a t j)=false := by simpa using hj
    simpa only [Int.cast_sum,Int.cast_mul,Int.cast_zero] using congrArg (fun z : ℤ => (z:R)) (outside (q j) (a t j) hh)
  calc
    (2:R)^n*r = (∏ j, ∑i, (witness (q j) i:R))*r := by simp [two]
    _ = ∑x : Fin n → Fin 6, (∏ j,(witness (q j) (x j):R))*r := by rw [Fintype.prod_sum,sum_mul]
    _ = ∑x : Fin n → Fin 6, ∑t∈s, (∏ j,(witness (q j) (x j):R))*(c t*∏j,(sign (a t j) (x j):R)) := by
      apply sum_congr rfl
      intro x _
      rw [← mul_sum,h x]
    _ = ∑t∈s, c t*∏j, (∑i, (witness (q j) i:R)*(sign (a t j) i:R)) := by
      rw [sum_comm]
      apply sum_congr rfl
      intro t _
      rw [Fintype.prod_sum,mul_sum]
      apply sum_congr rfl
      intro x _
      rw [prod_mul_distrib]
      ring
    _ = 0 := sum_eq_zero (fun t ht=>by rw [cap t ht,mul_zero])

def Covers₂ (s : Finset J) (a b : J→Fin 16) :=
  ∀ q p, ∃ t ∈ selected s a q, hit p (b t)=true
def Covers₃ (s : Finset J) (a b e : J→Fin 16) :=
  ∀ q, Covers₂ (selected s a q) b e
def Covers₄ (s : Finset J) (a b e f : J→Fin 16) :=
  ∀ q, Covers₃ (selected s a q) b e f
theorem one_lower {s : Finset J} {a : J→Fin 16} (one : ∀ q, ∃ t ∈ s, hit q (a t)=true) : 4 ≤ s.card := by
  have more (x y z : Fin 16) : ∃t∈s,a t≠x ∧ a t≠y ∧ a t≠z := by
    obtain ⟨j,hx,hy,hz⟩:=triple_cover x y z
    obtain ⟨t,ht,ok⟩:=one (core j)
    exact ⟨t,ht,fun e => by simp [e,hx] at ok,fun e => by simp [e,hy] at ok,fun e => by simp [e,hz] at ok⟩
  obtain ⟨t,ht,_⟩:=more 0 0 0
  obtain ⟨u,hu,ut,_,_⟩:=more (a t) (a t) (a t)
  obtain ⟨v,hv,vt,vu,_⟩:=more (a t) (a u) (a u)
  obtain ⟨w,hw,wt,wu,wv⟩:=more (a t) (a u) (a v)
  have ne {x y : J} (h : a x≠a y) : x≠y := fun e=>h (congrArg a e)
  calc
    4=({w,v,u,t}:Finset J).card := by simp [ne ut,ne vt,ne vu,ne wt,ne wu,ne wv]
    _ ≤ s.card := card_le_card (show ({w,v,u,t}:Finset J) ⊆ s by simp [Finset.insert_subset_iff,ht,hu,hv,hw])
theorem two_lower {s : Finset J} {a b : J→Fin 16} (h : Covers₂ s a b) : 10 ≤ s.card := by
  have lower (j : Fin 15) : 4 ≤ (selected s a (pair j)).card := one_lower (h (pair j))
  have hsum := Finset.sum_le_sum (s:=(univ : Finset (Fin 15))) (fun j _=>lower j)
  simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at hsum
  have e:=incidence s a
  omega
theorem two_rigidity {s : Finset J} {a b : J→Fin 16} (h : Covers₂ s a b)
    (size : s.card=10) (u : Fin 16) (hu : balanced u=true) : mult s a u=1 := by
  have low (j : Fin 15) : 4 ≤ (selected s a (pair j)).card := one_lower (h (pair j))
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
theorem three_lower {s : Finset J} {a b e : J→Fin 16} (h : Covers₃ s a b e) : 28 ≤ s.card := by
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
    have h2:=h q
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
theorem four_lower {s : Finset J} {a b e f : J→Fin 16} (h : Covers₄ s a b e f) : 70 ≤ s.card := by
  have lower (j : Fin 15) : 28 ≤ (selected s a (pair j)).card := three_lower (h (pair j))
  have hsum:=sum_le_sum (s:=(univ : Finset (Fin 15))) (fun j _=>lower j)
  simp only [sum_const,card_univ,Fintype.card_fin,smul_eq_mul] at hsum
  have e:=incidence s a
  omega

theorem universal_four {s : Finset J} {a : J → Fin 4 → Fin 16} {c : J → R} {r : R}
    (h : Represents s a c r) (h16 : (2:R)^4*r≠0) : 70 ≤ s.card := by
  apply four_lower (a:=fun t=>a t 0) (b:=fun t=>a t 1) (e:=fun t=>a t 2) (f:=fun t=>a t 3)
  intro q₀ q₁ q₂ q₃
  obtain ⟨t,ht,ok⟩:=hits h h16 ![q₀,q₁,q₂,q₃]
  exact ⟨t,mem_filter.mpr ⟨mem_filter.mpr ⟨mem_filter.mpr ⟨ht,ok 0⟩,ok 1⟩,ok 2⟩,ok 3⟩
theorem universal_one {s : Finset J} {a : J → Fin 1 → Fin 16} {c : J → R} {r : R}
    (h : Represents s a c r) (hn : (2:R)^1*r≠0) : 4 ≤ s.card := by
  apply one_lower (a:=fun t=>a t 0)
  intro q
  obtain ⟨t,ht,ok⟩:=hits h hn ![q]
  exact ⟨t,ht,ok 0⟩
theorem universal_two {s : Finset J} {a : J → Fin 2 → Fin 16} {c : J → R} {r : R}
    (h : Represents s a c r) (hn : (2:R)^2*r≠0) : 10 ≤ s.card := by
  apply two_lower (a:=fun t=>a t 0) (b:=fun t=>a t 1)
  intro q p
  obtain ⟨t,ht,ok⟩:=hits h hn ![q,p]
  exact ⟨t,mem_filter.mpr ⟨ht,ok 0⟩,ok 1⟩
theorem universal_three {s : Finset J} {a : J → Fin 3 → Fin 16} {c : J → R} {r : R}
    (h : Represents s a c r) (hn : (2:R)^3*r≠0) : 28 ≤ s.card := by
  apply three_lower (a:=fun t=>a t 0) (b:=fun t=>a t 1) (e:=fun t=>a t 2)
  intro q p k
  obtain ⟨t,ht,ok⟩:=hits h hn ![q,p,k]
  exact ⟨t,mem_filter.mpr ⟨mem_filter.mpr ⟨ht,ok 0⟩,ok 1⟩,ok 2⟩

theorem transfer_at_three {n : ℕ} {r : R} (hr : 3*r=0) {s : Finset J}
    {a : J → Fin n → Fin 16} {w : J → ZMod 3} (h : Represents s a w 1) :
    ∃ c : J → R, Represents s a c r := by
  let f : ℤ →+ R := {
    toFun := fun z=> (z:R)*r
    map_zero' := by simp
    map_add' := by intro z v; push_cast; ring }
  let g : {f : ℤ →+ R // f (3:ℕ)=0} := ⟨f, by simpa [f] using hr⟩
  let φ := ZMod.lift 3 g
  have h₁ : φ 1=r := by simpa [φ,g,f] using ZMod.lift_coe 3 g (1:ℤ)
  refine ⟨fun t=>φ (w t),?_⟩
  intro x
  calc
    _ = ∑t∈s, φ (w t * ∏j,(sign (a t j) (x j):ZMod 3)) := by
      apply sum_congr rfl
      intro t _
      have hh:=φ.map_zsmul (∏ j,sign (a t j) (x j)) (w t)
      simpa only [zsmul_eq_mul,Int.cast_prod,mul_comm] using hh.symm
    _ = r := by rw [←map_sum,h x,h₁]

end PfaffianUnitCuts
#print axioms PfaffianUnitCuts.universal_four

#print axioms PfaffianUnitCuts.transfer_at_three
