import Mathlib

namespace StarLift
open Finset
abbrev Site := Fin 6
abbrev Label := Fin 16
abbrev Edge := Fin 10
set_option maxRecDepth 25000
set_option maxHeartbeats 5000000


def C : Label → Site → ℤ := ![![1,1,1,1,1,(-1)],![1,1,1,1,(-1),1],![1,1,1,(-1),1,1],![1,1,1,(-1),(-1),(-1)],![1,1,(-1),1,1,1],![1,1,(-1),1,(-1),(-1)],![1,1,(-1),(-1),1,(-1)],![1,1,(-1),(-1),(-1),1],![1,(-1),1,1,1,1],![1,(-1),1,1,(-1),(-1)],![1,(-1),1,(-1),1,(-1)],![1,(-1),1,(-1),(-1),1],![1,(-1),(-1),1,1,(-1)],![1,(-1),(-1),1,(-1),1],![1,(-1),(-1),(-1),1,1],![1,(-1),(-1),(-1),(-1),(-1)]]

def labels : Edge → Label := ![3,5,9,14,6,10,13,12,11,7]

def orientation : Edge → ℤ := ![(-1),1,1,1,1,1,1,(-1),1,1]

def W (e : Edge) (i : Site) := orientation e * C (labels e) i

def exceptional : Edge → Bool := ![false,false,false,true,false,false,true,false,true,true]

def Z := C 0

def inverse : Site → Site → ℤ := ![![2,0,0,0,0,2],![0,(-1),(-1),1,1,0],![0,1,(-1),1,(-1),0],![2,(-2),0,0,0,0],![2,(-1),(-1),(-1),1,0],![(-2),1,1,1,1,(-2)]]

def input (r j : Site) : ℤ := ![1,W 0 j,W 1 j,W 2 j,W 4 j,Z j] r

theorem inverse_exact : ∀ i j : Site, (∑ k : Site, inverse i k * input j k) = (if i=j then 4 else 0) := by decide +kernel

def subA : Edge → Fin 7 → Edge := ![![0,1,2,3,4,5,6],![1,0,2,3,4,7,8],![2,0,1,3,5,7,9],![3,0,1,2,6,8,9],![4,0,5,6,1,7,8],![5,0,4,6,2,7,9],![6,0,4,5,3,8,9],![7,1,4,8,2,5,9],![8,1,4,7,3,6,9],![9,2,5,7,3,6,8]]

def subB : Edge → Fin 7 → Edge := ![![0,3,1,2,5,6,4],![1,2,3,0,8,4,7],![2,3,0,1,7,9,5],![3,1,2,0,9,6,8],![4,6,0,5,7,8,1],![5,4,6,0,9,2,7],![6,5,0,4,8,9,3],![7,8,1,4,5,9,2],![8,4,7,1,9,3,6],![9,7,2,5,6,8,3]]

def subC : Edge → Fin 7 → Edge := ![![0,2,3,1,6,4,5],![1,3,0,2,7,8,4],![2,1,3,0,9,5,7],![3,2,0,1,8,9,6],![4,5,6,0,8,1,7],![5,6,0,4,7,9,2],![6,4,5,0,9,3,8],![7,4,8,1,9,2,5],![8,7,1,4,6,9,3],![9,5,7,2,8,3,6]]

def T (e : Edge) (i j k : Site) : ℤ := ∑ s : Fin 7, W (subA e s) i * W (subB e s) j * W (subC e s) k

def output (r i j k : Site) : ℤ := ![1,T 0 i j k,T 1 i j k,T 2 i j k,T 4 i j k,0] r

def map4 (f : Site → ℤ) (i j k : Site) : ℤ := ∑ r : Site, output r i j k * ∑ h : Site, inverse r h * f h

theorem map_on_input (s i j k : Site) : map4 (input s) i j k = 4*output s i j k := by
  simp only [map4, inverse_exact]
  simp [mul_comm]

theorem preserves_target (i j k : Site) : map4 (input 0) i j k = 4 := by rw [map_on_input]; rfl

theorem kills_singleton (i j k : Site) : map4 (input 5) i j k = 0 := by rw [map_on_input]; rfl

def defect16 (i j k : Site) : ℤ := 4*map4 (W 3) i j k - 16*T 3 i j k - 24*Z k

theorem rules_at_0 : ∀ (e : Edge) (j k : Site), 4*map4 (W e) 0 j k = 16*T e 0 j k + (if exceptional e then defect16 0 j k + 24*Z k else 0) := by decide +kernel

theorem rules_at_1 : ∀ (e : Edge) (j k : Site), 4*map4 (W e) 1 j k = 16*T e 1 j k + (if exceptional e then defect16 1 j k + 24*Z k else 0) := by decide +kernel

theorem rules_at_2 : ∀ (e : Edge) (j k : Site), 4*map4 (W e) 2 j k = 16*T e 2 j k + (if exceptional e then defect16 2 j k + 24*Z k else 0) := by decide +kernel

theorem rules_at_3 : ∀ (e : Edge) (j k : Site), 4*map4 (W e) 3 j k = 16*T e 3 j k + (if exceptional e then defect16 3 j k + 24*Z k else 0) := by decide +kernel

theorem rules_at_4 : ∀ (e : Edge) (j k : Site), 4*map4 (W e) 4 j k = 16*T e 4 j k + (if exceptional e then defect16 4 j k + 24*Z k else 0) := by decide +kernel

theorem rules_at_5 : ∀ (e : Edge) (j k : Site), 4*map4 (W e) 5 j k = 16*T e 5 j k + (if exceptional e then defect16 5 j k + 24*Z k else 0) := by decide +kernel

def errA : Fin 70 → Label := ![0,0,0,0,0,2,4,2,8,1,15,1,15,4,8,8,15,1,4,2,8,1,15,8,2,4,2,15,1,4,10,11,9,5,13,0,0,0,0,0,15,4,8,4,1,1,15,2,8,2,1,15,2,8,4,6,14,4,3,15,12,8,2,1,7,5,9,13,10,11]

def errB : Fin 70 → Label := ![0,0,0,0,0,2,4,2,8,1,15,1,15,4,8,8,15,1,4,2,1,4,2,2,15,1,8,4,8,15,10,11,9,5,13,0,0,0,0,0,15,4,8,4,1,1,15,2,8,2,1,15,2,8,4,15,4,14,8,6,1,3,7,12,2,5,9,13,10,11]

def errC : Fin 70 → Label := ![7,3,6,12,14,3,12,6,12,3,7,14,14,6,7,3,6,12,14,7,6,7,12,14,12,7,14,3,6,3,14,3,6,7,12,10,13,9,5,11,13,5,9,11,9,5,11,10,10,13,13,9,5,11,10,6,14,14,3,6,12,3,7,12,7,5,9,13,10,11]

def weight : Fin 70 → ℤ := ![(-8),8,8,8,(-8),8,8,8,8,8,(-8),(-8),(-8),8,(-8),(-4),(-4),(-4),4,4,2,(-2),(-2),(-2),(-2),(-2),(-2),(-2),2,(-2),(-4),4,4,(-4),4,(-6),6,(-6),(-6),6,6,(-6),(-6),6,(-6),(-6),6,(-6),(-6),6,12,(-12),(-12),12,(-12),6,(-6),(-6),(-6),6,(-6),(-6),(-6),(-6),(-6),6,6,(-6),6,(-6)]

def error16 (i j k : Site) : ℤ := ∑ s : Fin 70, weight s * C (errA s) i * C (errB s) j * C (errC s) k

theorem data_at_0 : ∀ (j k : Site), 3*error16 0 j k = defect16 0 j k := by decide +kernel

theorem data_at_1 : ∀ (j k : Site), 3*error16 1 j k = defect16 1 j k := by decide +kernel

theorem data_at_2 : ∀ (j k : Site), 3*error16 2 j k = defect16 2 j k := by decide +kernel

theorem data_at_3 : ∀ (j k : Site), 3*error16 3 j k = defect16 3 j k := by decide +kernel

theorem data_at_4 : ∀ (j k : Site), 3*error16 4 j k = defect16 4 j k := by decide +kernel

theorem data_at_5 : ∀ (j k : Site), 3*error16 5 j k = defect16 5 j k := by decide +kernel

def exceptionalLabel : Label → Bool := ![false,false,false,false,false,false,false,true,false,false,false,true,false,true,true,false]

theorem star_destinations : ∀ e : Edge, ((univ : Finset (Fin 7)).filter (fun s => exceptional (subC e s))).card = (if exceptional e then 4 else 2) := by decide +kernel

theorem errors_0_0 : ((univ : Finset (Fin 70)).filter (fun s => (weight s % 3 ≠ 0) ∧ exceptionalLabel (errC s) = false)).card = 21 := by decide +kernel

theorem errors_0_1 : ((univ : Finset (Fin 70)).filter (fun s => (weight s % 3 ≠ 0) ∧ exceptionalLabel (errC s) = true)).card = 14 := by decide +kernel

theorem errors_1_0 : ((univ : Finset (Fin 70)).filter (fun s => (weight s % 3 = 0 ∧ weight s % 9 ≠ 0) ∧ exceptionalLabel (errC s) = false)).card = 21 := by decide +kernel

theorem errors_1_1 : ((univ : Finset (Fin 70)).filter (fun s => (weight s % 3 = 0 ∧ weight s % 9 ≠ 0) ∧ exceptionalLabel (errC s) = true)).card = 14 := by decide +kernel

#print axioms preserves_target

#print axioms errors_1_1

end StarLift
