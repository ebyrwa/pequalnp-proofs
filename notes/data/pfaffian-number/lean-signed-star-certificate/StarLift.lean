import StarData

namespace StarLift
theorem signed_rule (e : Edge) (i j k : Site) :
    4*map4 (W e) i j k = 16*T e i j k +
      (if exceptional e then 3*error16 i j k + 24*Z k else 0) := by
  have enumerate : ∀ a : Site, a=0 ∨ a=1 ∨ a=2 ∨ a=3 ∨ a=4 ∨ a=5 := by decide +kernel
  have split := enumerate i
  rcases split with rfl | rfl | rfl | rfl | rfl | rfl
  · rw [data_at_0]; exact rules_at_0 e j k
  · rw [data_at_1]; exact rules_at_1 e j k
  · rw [data_at_2]; exact rules_at_2 e j k
  · rw [data_at_3]; exact rules_at_3 e j k
  · rw [data_at_4]; exact rules_at_4 e j k
  · rw [data_at_5]; exact rules_at_5 e j k
#print axioms signed_rule
end StarLift
#print axioms StarLift.preserves_target
#print axioms StarLift.kills_singleton
#print axioms StarLift.star_destinations
#print axioms StarLift.errors_1_1
