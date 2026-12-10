import Lean.Elab.Tactic.Omega

namespace CutDesign.Certificate298
set_option maxRecDepth 16000
set_option maxHeartbeats 4000000

theorem impossible (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : Nat)
    (total : v0 + v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14 + v15 ≤ 9)
    (cut0 : 3 ≤ v3 + v5 + v6 + v7 + v8 + v15)
    (cut1 : 3 ≤ v3 + v4 + v9 + v10 + v11 + v15)
    (cut2 : 3 ≤ v2 + v5 + v9 + v12 + v13 + v15)
    (cut3 : 3 ≤ v1 + v6 + v10 + v12 + v14 + v15)
    (cut4 : 3 ≤ v0 + v7 + v11 + v13 + v14 + v15)
    (cut5 : 3 ≤ v3 + v4 + v8 + v12 + v13 + v14)
    (cut6 : 3 ≤ v2 + v5 + v8 + v10 + v11 + v14)
    (cut7 : 3 ≤ v1 + v6 + v8 + v9 + v11 + v13)
    (cut8 : 3 ≤ v0 + v7 + v8 + v9 + v10 + v12)
    (cut9 : 3 ≤ v2 + v4 + v6 + v7 + v9 + v14)
    (cut10 : 3 ≤ v1 + v4 + v5 + v7 + v10 + v13)
    (cut11 : 3 ≤ v0 + v4 + v5 + v6 + v11 + v12)
    (cut12 : 3 ≤ v1 + v2 + v3 + v7 + v11 + v12)
    (cut13 : 3 ≤ v0 + v2 + v3 + v6 + v10 + v13)
    (cut14 : 3 ≤ v0 + v1 + v3 + v5 + v9 + v14)
    (cut15 : 1 ≤ v0 + v1 + v2 + v4 + v8 + v15)
    : False := by
  by_cases branch1 : v10 ≤ 0
  ·
    by_cases branch2 : v2 ≤ 1
    ·
      by_cases branch3 : v6 ≤ 1
      ·
        by_cases branch4 : v0 ≤ 0
        ·
          by_cases branch5 : v3 ≤ 0
          ·
            by_cases branch6 : v2 ≤ 0
            ·
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut13) cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v4))) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch3))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch4) (Nat.mul_le_mul_left 4 branch5)) (Nat.mul_le_mul_left 2 branch6))))
              omega
            · have lower6 : 1 ≤ v2 := Nat.lt_of_not_ge branch6
              by_cases branch8 : v4 ≤ 0
              ·
                by_cases branch9 : v6 ≤ 0
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut9) (Nat.add_le_add cut11 (Nat.mul_le_mul_left 3 cut13)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch2))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch4) (Nat.mul_le_mul_left 2 branch5)) (Nat.mul_le_mul_left 4 branch9))))
                  omega
                · have lower9 : 1 ≤ v6 := Nat.lt_of_not_ge branch9
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut3) (Nat.add_le_add cut5 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 lower6)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch8) (Nat.mul_le_mul_left 2 lower9))))
                  omega
              · have lower8 : 1 ≤ v4 := Nat.lt_of_not_ge branch8
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut13) cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 4 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch2) (Nat.mul_le_mul_left 2 branch3))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch4) (Nat.mul_le_mul_left 4 branch5)) (Nat.mul_le_mul_left 2 lower8))))
                omega
          · have lower5 : 1 ≤ v3 := Nat.lt_of_not_ge branch5
            by_cases branch13 : v2 ≤ 0
            ·
              by_cases branch14 : v1 ≤ 0
              ·
                by_cases branch15 : v3 ≤ 1
                ·
                  by_cases branch16 : v4 ≤ 0
                  ·
                    by_cases branch17 : v5 ≤ 1
                    ·
                      by_cases branch18 : v6 ≤ 0
                      ·
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut9 cut11) (Nat.add_le_add cut13 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch13) (Nat.mul_le_mul_left 2 branch16)))) (Nat.mul_le_mul_left 2 branch18))
                        omega
                      · have lower18 : 1 ≤ v6 := Nat.lt_of_not_ge branch18
                        by_cases branch20 : v9 ≤ 0
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut8) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch4) (Nat.mul_le_mul_left 2 branch15)))) (Nat.mul_le_mul_left 2 branch20))
                          omega
                        · have lower20 : 1 ≤ v9 := Nat.lt_of_not_ge branch20
                          by_cases branch22 : v8 ≤ 0
                          ·
                            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut6 cut8) (Nat.add_le_add cut13 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch4) (Nat.mul_le_mul_left 2 branch13)))) (Nat.mul_le_mul_left 2 branch22))
                            omega
                          · have lower22 : 1 ≤ v8 := Nat.lt_of_not_ge branch22
                            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add cut6 (Nat.mul_le_mul_left 2 cut10))) (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch14)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower20) (Nat.mul_le_mul_left 2 lower22))))
                            omega
                    · have lower17 : 2 ≤ v5 := Nat.lt_of_not_ge branch17
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut3) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v4)) (Nat.mul_le_mul_left 4 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch4) (Nat.mul_le_mul_left 2 lower17))))
                      omega
                  · have lower16 : 1 ≤ v4 := Nat.lt_of_not_ge branch16
                    by_cases branch26 : v5 ≤ 0
                    ·
                      by_cases branch27 : v6 ≤ 0
                      ·
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut11) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch15) (Nat.mul_le_mul_left 2 branch26)))) (Nat.mul_le_mul_left 2 branch27))
                        omega
                      · have lower27 : 1 ≤ v6 := Nat.lt_of_not_ge branch27
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut2) (Nat.mul_le_mul_left 3 cut6)) (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10))) (Nat.add_le_add (Nat.add_le_add cut12 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower5) (Nat.mul_le_mul_left 2 branch13))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower16) (Nat.mul_le_mul_left 4 branch26)) (Nat.mul_le_mul_left 4 lower27))))
                        omega
                    · have lower26 : 1 ≤ v5 := Nat.lt_of_not_ge branch26
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut3) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower16) (Nat.mul_le_mul_left 2 lower26))))
                      omega
                · have lower15 : 2 ≤ v3 := Nat.lt_of_not_ge branch15
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v2)) (Nat.mul_le_mul_left 4 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch14) (Nat.mul_le_mul_left 2 lower15))))
                  omega
              · have lower14 : 1 ≤ v1 := Nat.lt_of_not_ge branch14
                by_cases branch32 : v5 ≤ 0
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 (Nat.mul_le_mul_left 2 cut6)) (Nat.add_le_add cut8 cut9)) (Nat.add_le_add (Nat.add_le_add cut10 cut11) (Nat.add_le_add cut13 (Nat.mul_le_mul_left 3 total)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower5) (Nat.mul_le_mul_left 2 branch13))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower14) (Nat.mul_le_mul_left 2 branch32))))
                  omega
                · have lower32 : 1 ≤ v5 := Nat.lt_of_not_ge branch32
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut3) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v4))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower14) (Nat.mul_le_mul_left 2 lower32))))
                  omega
            · have lower13 : 1 ≤ v2 := Nat.lt_of_not_ge branch13
              by_cases branch35 : v7 ≤ 1
              ·
                by_cases branch36 : v3 ≤ 1
                ·
                  by_cases branch37 : v5 ≤ 0
                  ·
                    by_cases branch38 : v1 ≤ 0
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut3 cut6) (Nat.add_le_add cut7 cut8)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut10) cut11) (Nat.add_le_add cut14 (Nat.mul_le_mul_left 3 total)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower5) (Nat.mul_le_mul_left 2 lower13))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch37) (Nat.mul_le_mul_left 2 branch38))))
                      omega
                    · have lower38 : 1 ≤ v1 := Nat.lt_of_not_ge branch38
                      by_cases branch40 : v4 ≤ 0
                      ·
                        by_cases branch41 : v1 ≤ 1
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 3 cut10)) (Nat.add_le_add cut11 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 4 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower13) (Nat.mul_le_mul_left 2 branch35))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch37) (Nat.mul_le_mul_left 2 branch40)) (Nat.mul_le_mul_left 2 branch41))))
                          omega
                        · have lower41 : 2 ≤ v1 := Nat.lt_of_not_ge branch41
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut8 cut9))) (Nat.add_le_add (Nat.add_le_add cut11 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower41))))
                          omega
                      · have lower40 : 1 ≤ v4 := Nat.lt_of_not_ge branch40
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut2) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut11) (Nat.add_le_add cut13 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 branch4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch37) (Nat.mul_le_mul_left 2 lower38))) (Nat.mul_le_mul_left 2 lower40)))
                        omega
                  · have lower37 : 1 ≤ v5 := Nat.lt_of_not_ge branch37
                    by_cases branch45 : v1 ≤ 0
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 lower5)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower13) (Nat.mul_le_mul_left 2 branch45))))
                      omega
                    · have lower45 : 1 ≤ v1 := Nat.lt_of_not_ge branch45
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut3) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v4))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower37) (Nat.mul_le_mul_left 2 lower45))))
                      omega
                · have lower36 : 2 ≤ v3 := Nat.lt_of_not_ge branch36
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut3 cut4) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) cut9) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut10) cut11))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch1) (Nat.mul_le_mul_left 2 lower13))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch35) (Nat.mul_le_mul_left 4 lower36))))
                  omega
              · have lower35 : 2 ≤ v7 := Nat.lt_of_not_ge branch35
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut2) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut3) cut5)) (Nat.add_le_add (Nat.add_le_add cut6 cut7) (Nat.add_le_add cut10 cut11))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut13 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 5 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0)))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v8)) (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower13) (Nat.mul_le_mul_left 4 lower35)))))
                omega
        · have lower4 : 1 ≤ v0 := Nat.lt_of_not_ge branch4
          by_cases branch50 : v1 ≤ 0
          ·
            by_cases branch51 : v3 ≤ 0
            ·
              by_cases branch52 : v2 ≤ 0
              ·
                by_cases branch53 : v6 ≤ 0
                ·
                  by_cases branch54 : v0 ≤ 1
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut9) (Nat.add_le_add cut11 (Nat.mul_le_mul_left 3 cut13)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 branch51))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch52) (Nat.mul_le_mul_left 4 branch53)) (Nat.mul_le_mul_left 2 branch54))))
                    omega
                  · have lower54 : 2 ≤ v0 := Nat.lt_of_not_ge branch54
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut3)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut7 cut9))) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower54))))
                    omega
                · have lower53 : 1 ≤ v6 := Nat.lt_of_not_ge branch53
                  by_cases branch57 : v4 ≤ 0
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut3) (Nat.add_le_add cut5 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v2))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 lower4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower53) (Nat.mul_le_mul_left 2 branch57))))
                    omega
                  · have lower57 : 1 ≤ v4 := Nat.lt_of_not_ge branch57
                    by_cases branch59 : v0 ≤ 1
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut13) cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 4 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch3) (Nat.mul_le_mul_left 4 branch51))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch52) (Nat.mul_le_mul_left 2 lower57)) (Nat.mul_le_mul_left 2 branch59))))
                      omega
                    · have lower59 : 2 ≤ v0 := Nat.lt_of_not_ge branch59
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut3)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut7 cut9))) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower59))))
                      omega
              · have lower52 : 1 ≤ v2 := Nat.lt_of_not_ge branch52
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut5)) (Nat.add_le_add (Nat.add_le_add cut7 cut10) (Nat.add_le_add cut12 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 lower4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch50) (Nat.mul_le_mul_left 2 branch51))) (Nat.mul_le_mul_left 2 lower52)))
                omega
            · have lower51 : 1 ≤ v3 := Nat.lt_of_not_ge branch51
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v2))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 lower4)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch50) (Nat.mul_le_mul_left 2 lower51))))
              omega
          · have lower50 : 1 ≤ v1 := Nat.lt_of_not_ge branch50
            by_cases branch64 : v2 ≤ 0
            ·
              by_cases branch65 : v3 ≤ 1
              ·
                by_cases branch66 : v7 ≤ 0
                ·
                  by_cases branch67 : v1 ≤ 1
                  ·
                    by_cases branch68 : v5 ≤ 1
                    ·
                      by_cases branch69 : v3 ≤ 0
                      ·
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut9) (Nat.add_le_add cut12 cut13)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch3)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch64) (Nat.mul_le_mul_left 2 branch66)))) (Nat.mul_le_mul_left 2 branch69))
                        omega
                      · have lower69 : 1 ≤ v3 := Nat.lt_of_not_ge branch69
                        by_cases branch71 : v4 ≤ 0
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut9) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut10) cut12))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 4 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower4) (Nat.mul_le_mul_left 4 branch66))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch67) (Nat.mul_le_mul_left 2 branch68)) (Nat.mul_le_mul_left 2 branch71))))
                          omega
                        · have lower71 : 1 ≤ v4 := Nat.lt_of_not_ge branch71
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut2) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut9) (Nat.add_le_add cut12 cut13))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 lower50)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch64) (Nat.mul_le_mul_left 2 branch66))) (Nat.mul_le_mul_left 2 lower71)))
                          omega
                    · have lower68 : 2 ≤ v5 := Nat.lt_of_not_ge branch68
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut3) (Nat.add_le_add cut4 cut5)) (Nat.add_le_add (Nat.add_le_add cut8 cut9) (Nat.add_le_add cut12 (Nat.mul_le_mul_left 2 cut13)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v8))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch1) (Nat.mul_le_mul_left 2 lower50))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch65) (Nat.mul_le_mul_left 4 lower68))))
                      omega
                  · have lower67 : 2 ≤ v1 := Nat.lt_of_not_ge branch67
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut8 cut9))) (Nat.add_le_add (Nat.add_le_add cut11 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower67))))
                    omega
                · have lower66 : 1 ≤ v7 := Nat.lt_of_not_ge branch66
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut2) (Nat.add_le_add cut3 (Nat.mul_le_mul_left 2 cut6))) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v4))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 2 lower50)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch64) (Nat.mul_le_mul_left 2 lower66))))
                  omega
              · have lower65 : 2 ≤ v3 := Nat.lt_of_not_ge branch65
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add cut4 (Nat.mul_le_mul_left 2 cut6))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut7) (Nat.mul_le_mul_left 2 cut8)) (Nat.add_le_add cut9 (Nat.mul_le_mul_left 2 cut10)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut11 (Nat.mul_le_mul_left 6 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v2)) (Nat.mul_le_mul_left 2 (Nat.zero_le v4)))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower4) (Nat.mul_le_mul_left 6 lower65)))))
                omega
            · have lower64 : 1 ≤ v2 := Nat.lt_of_not_ge branch64
              by_cases branch78 : v3 ≤ 0
              ·
                by_cases branch79 : v0 ≤ 1
                ·
                  by_cases branch80 : v9 ≤ 0
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut8) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch78) (Nat.mul_le_mul_left 2 branch79)))) (Nat.mul_le_mul_left 2 branch80))
                    omega
                  · have lower80 : 1 ≤ v9 := Nat.lt_of_not_ge branch80
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut5)) (Nat.add_le_add (Nat.add_le_add cut6 cut10) (Nat.add_le_add cut12 cut13))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 branch1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower4) (Nat.mul_le_mul_left 2 branch78))) (Nat.mul_le_mul_left 2 lower80)))
                    omega
                · have lower79 : 2 ≤ v0 := Nat.lt_of_not_ge branch79
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut3)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut7 cut9))) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower79))))
                  omega
              · have lower78 : 1 ≤ v3 := Nat.lt_of_not_ge branch78
                by_cases branch84 : v1 ≤ 1
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut10)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 4 branch1)))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower4) (Nat.mul_le_mul_left 2 lower64)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower78) (Nat.mul_le_mul_left 2 branch84))))
                  omega
                · have lower84 : 2 ≤ v1 := Nat.lt_of_not_ge branch84
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut8 cut9))) (Nat.add_le_add (Nat.add_le_add cut11 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower84))))
                  omega
      · have lower3 : 2 ≤ v6 := Nat.lt_of_not_ge branch3
        by_cases branch87 : v3 ≤ 0
        ·
          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut5) (Nat.add_le_add cut6 cut8)) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add cut13 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch1) (Nat.mul_le_mul_left 2 lower3))) (Nat.mul_le_mul_left 2 branch87)))
          omega
        · have lower87 : 1 ≤ v3 := Nat.lt_of_not_ge branch87
          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut2) (Nat.add_le_add cut3 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 (Nat.mul_le_mul_left 2 cut6)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut10)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 5 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v1)) (Nat.mul_le_mul_left 2 (Nat.zero_le v2)))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch1) (Nat.mul_le_mul_left 4 lower3)) (Nat.mul_le_mul_left 2 lower87))))
          omega
    · have lower2 : 2 ≤ v2 := Nat.lt_of_not_ge branch2
      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut7) (Nat.add_le_add cut8 cut10))) (Nat.add_le_add (Nat.add_le_add cut11 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower2))))
      omega
  · have lower1 : 1 ≤ v10 := Nat.lt_of_not_ge branch1
    by_cases branch91 : v2 ≤ 0
    ·
      by_cases branch92 : v5 ≤ 0
      ·
        by_cases branch93 : v6 ≤ 0
        ·
          by_cases branch94 : v0 ≤ 0
          ·
            by_cases branch95 : v3 ≤ 1
            ·
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut11) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch93) (Nat.mul_le_mul_left 2 branch94)))) (Nat.mul_le_mul_left 2 branch95))
              omega
            · have lower95 : 2 ≤ v3 := Nat.lt_of_not_ge branch95
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut2) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut7 cut9) (Nat.add_le_add cut10 cut11))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch92) (Nat.mul_le_mul_left 2 branch93))) (Nat.mul_le_mul_left 2 lower95)))
              omega
          · have lower94 : 1 ≤ v0 := Nat.lt_of_not_ge branch94
            by_cases branch98 : v3 ≤ 0
            ·
              by_cases branch99 : v0 ≤ 1
              ·
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut11) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch93) (Nat.mul_le_mul_left 2 branch98)))) (Nat.mul_le_mul_left 2 branch99))
                omega
              · have lower99 : 2 ≤ v0 := Nat.lt_of_not_ge branch99
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut3)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut7 cut9))) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower99))))
                omega
            · have lower98 : 1 ≤ v3 := Nat.lt_of_not_ge branch98
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut2) (Nat.add_le_add cut3 cut6)) (Nat.add_le_add (Nat.add_le_add cut7 cut9) (Nat.add_le_add cut10 cut11))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch93) (Nat.mul_le_mul_left 2 lower94))) (Nat.mul_le_mul_left 2 lower98)))
              omega
        · have lower93 : 1 ≤ v6 := Nat.lt_of_not_ge branch93
          by_cases branch103 : v3 ≤ 0
          ·
            by_cases branch104 : v0 ≤ 0
            ·
              by_cases branch105 : v1 ≤ 0
              ·
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add cut14 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch103) (Nat.mul_le_mul_left 2 branch104)))) (Nat.mul_le_mul_left 2 branch105))
                omega
              · have lower105 : 1 ≤ v1 := Nat.lt_of_not_ge branch105
                by_cases branch107 : v1 ≤ 1
                ·
                  by_cases branch108 : v6 ≤ 1
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut11) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch103) (Nat.mul_le_mul_left 2 branch104)))) (Nat.mul_le_mul_left 2 branch108))
                    omega
                  · have lower108 : 2 ≤ v6 := Nat.lt_of_not_ge branch108
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut5)) (Nat.add_le_add (Nat.add_le_add cut6 cut10) (Nat.add_le_add cut12 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch92) (Nat.mul_le_mul_left 2 branch103))) (Nat.mul_le_mul_left 2 lower108)))
                    omega
                · have lower107 : 2 ≤ v1 := Nat.lt_of_not_ge branch107
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut8 cut9))) (Nat.add_le_add (Nat.add_le_add cut11 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower107))))
                  omega
            · have lower104 : 1 ≤ v0 := Nat.lt_of_not_ge branch104
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut5)) (Nat.add_le_add (Nat.add_le_add cut6 cut10) (Nat.add_le_add cut12 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower93) (Nat.mul_le_mul_left 2 branch103))) (Nat.mul_le_mul_left 2 lower104)))
              omega
          · have lower103 : 1 ≤ v3 := Nat.lt_of_not_ge branch103
            by_cases branch113 : v4 ≤ 0
            ·
              by_cases branch114 : v1 ≤ 0
              ·
                by_cases branch115 : v0 ≤ 0
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut10 cut11) (Nat.add_le_add cut14 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch113) (Nat.mul_le_mul_left 2 branch114)))) (Nat.mul_le_mul_left 2 branch115))
                  omega
                · have lower115 : 1 ≤ v0 := Nat.lt_of_not_ge branch115
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 3 cut2)) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut6) cut9)) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v4)) (Nat.mul_le_mul_left 4 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch92) (Nat.mul_le_mul_left 2 lower93))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower103) (Nat.mul_le_mul_left 4 lower115))))
                  omega
              · have lower114 : 1 ≤ v1 := Nat.lt_of_not_ge branch114
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut2)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut6) cut9)) (Nat.add_le_add (Nat.add_le_add cut10 cut11) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch91) (Nat.mul_le_mul_left 4 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower103) (Nat.mul_le_mul_left 2 lower114))))
                omega
            · have lower113 : 1 ≤ v4 := Nat.lt_of_not_ge branch113
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut2)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut6) cut10)) (Nat.add_le_add (Nat.add_le_add cut12 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch91) (Nat.mul_le_mul_left 4 branch92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower93) (Nat.mul_le_mul_left 2 lower113))))
              omega
      · have lower92 : 1 ≤ v5 := Nat.lt_of_not_ge branch92
        by_cases branch120 : v1 ≤ 0
        ·
          by_cases branch121 : v3 ≤ 0
          ·
            by_cases branch122 : v0 ≤ 0
            ·
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add cut14 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch120) (Nat.mul_le_mul_left 2 branch121)))) (Nat.mul_le_mul_left 2 branch122))
              omega
            · have lower122 : 1 ≤ v0 := Nat.lt_of_not_ge branch122
              by_cases branch124 : v4 ≤ 0
              ·
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut9)) (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 4 branch121)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower122) (Nat.mul_le_mul_left 2 branch124))))
                omega
              · have lower124 : 1 ≤ v4 := Nat.lt_of_not_ge branch124
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut5) (Nat.add_le_add cut7 (Nat.mul_le_mul_left 2 cut12))) (Nat.add_le_add (Nat.add_le_add cut13 (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 branch120)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch121) (Nat.mul_le_mul_left 2 lower124))))
                omega
          · have lower121 : 1 ≤ v3 := Nat.lt_of_not_ge branch121
            by_cases branch127 : v4 ≤ 0
            ·
              by_cases branch128 : v8 ≤ 0
              ·
                by_cases branch129 : v0 ≤ 0
                ·
                  by_cases branch130 : v6 ≤ 0
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut9 cut11) (Nat.add_le_add cut13 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch127) (Nat.mul_le_mul_left 2 branch129)))) (Nat.mul_le_mul_left 2 branch130))
                    omega
                  · have lower130 : 1 ≤ v6 := Nat.lt_of_not_ge branch130
                    by_cases branch132 : v3 ≤ 1
                    ·
                      by_cases branch133 : v6 ≤ 1
                      ·
                        by_cases branch134 : v9 ≤ 0
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut7 cut8) (Nat.add_le_add cut14 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch120)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch128) (Nat.mul_le_mul_left 2 branch129)))) (Nat.mul_le_mul_left 2 branch134))
                          omega
                        · have lower134 : 1 ≤ v9 := Nat.lt_of_not_ge branch134
                          by_cases branch136 : v7 ≤ 0
                          ·
                            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut9 cut10) (Nat.add_le_add cut12 cut15)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch120) (Nat.mul_le_mul_left 2 branch127)))) (Nat.mul_le_mul_left 2 branch136))
                            omega
                          · have lower136 : 1 ≤ v7 := Nat.lt_of_not_ge branch136
                            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut6) (Nat.add_le_add cut7 cut12)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut15) (Nat.mul_le_mul_left 3 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 branch91)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 2 branch120)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch127) (Nat.mul_le_mul_left 4 branch128))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower130) (Nat.mul_le_mul_left 2 lower134)) (Nat.mul_le_mul_left 2 lower136))))
                            omega
                      · have lower133 : 2 ≤ v6 := Nat.lt_of_not_ge branch133
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut4 cut5) (Nat.add_le_add cut7 cut8)) (Nat.add_le_add (Nat.add_le_add cut12 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut15) (Nat.mul_le_mul_left 3 total)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch120) (Nat.mul_le_mul_left 2 branch128))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch129) (Nat.mul_le_mul_left 2 lower133))))
                        omega
                    · have lower132 : 2 ≤ v3 := Nat.lt_of_not_ge branch132
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut4 cut5) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut15)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 lower92)))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch128) (Nat.mul_le_mul_left 2 branch129)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower130) (Nat.mul_le_mul_left 2 lower132))))
                      omega
                · have lower129 : 1 ≤ v0 := Nat.lt_of_not_ge branch129
                  by_cases branch141 : v6 ≤ 0
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 3 cut3)) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut7) cut9)) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v2))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v4)) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch120) (Nat.mul_le_mul_left 2 lower121))) (Nat.add_le_add (Nat.mul_le_mul_left 4 lower129) (Nat.mul_le_mul_left 4 branch141))))
                    omega
                  · have lower141 : 1 ≤ v6 := Nat.lt_of_not_ge branch141
                    by_cases branch143 : v7 ≤ 0
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut9 cut10) (Nat.add_le_add cut12 total)) (Nat.add_le_add (Nat.add_le_add (Nat.zero_le v8) (Nat.zero_le v15)) (Nat.add_le_add branch91 branch120))) (Nat.add_le_add (Nat.add_le_add branch127 lower129) (Nat.mul_le_mul_left 2 branch143)))
                      omega
                    · have lower143 : 1 ≤ v7 := Nat.lt_of_not_ge branch143
                      by_cases branch145 : v9 ≤ 0
                      ·
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 3 cut2)) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut9) cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v8)) (Nat.mul_le_mul_left 2 lower1)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch91) (Nat.mul_le_mul_left 2 lower121))) (Nat.add_le_add (Nat.mul_le_mul_left 4 lower129) (Nat.mul_le_mul_left 4 branch145))))
                        omega
                      · have lower145 : 1 ≤ v9 := Nat.lt_of_not_ge branch145
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut6) (Nat.add_le_add cut7 cut12)) (Nat.add_le_add (Nat.add_le_add cut15 (Nat.mul_le_mul_left 3 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 lower1)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 2 branch128)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower129) (Nat.mul_le_mul_left 2 lower141))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower143) (Nat.mul_le_mul_left 2 lower145))))
                        omega
              · have lower128 : 1 ≤ v8 := Nat.lt_of_not_ge branch128
                by_cases branch148 : v15 ≤ 0
                ·
                  by_cases branch149 : v9 ≤ 0
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut2) (Nat.add_le_add cut9 total)) (Nat.add_le_add (Nat.add_le_add (Nat.zero_le v0) (Nat.zero_le v1)) (Nat.add_le_add branch91 branch127))) (Nat.add_le_add (Nat.add_le_add lower128 branch148) (Nat.mul_le_mul_left 2 branch149)))
                    omega
                  · have lower149 : 1 ≤ v9 := Nat.lt_of_not_ge branch149
                    by_cases branch151 : v6 ≤ 0
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut3 cut7) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut9) cut11)) (Nat.add_le_add (Nat.add_le_add cut12 (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch91) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower128) (Nat.mul_le_mul_left 4 branch151))))
                      omega
                    · have lower151 : 1 ≤ v6 := Nat.lt_of_not_ge branch151
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 cut3) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut4) cut12)) (Nat.add_le_add (Nat.add_le_add cut15 (Nat.mul_le_mul_left 3 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v4)) (Nat.mul_le_mul_left 2 lower1)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 2 lower121)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower128) (Nat.mul_le_mul_left 2 branch148))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower149) (Nat.mul_le_mul_left 2 lower151))))
                      omega
                · have lower148 : 1 ≤ v15 := Nat.lt_of_not_ge branch148
                  by_cases branch154 : v9 ≤ 0
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 cut7) (Nat.add_le_add cut9 cut12)) (Nat.add_le_add (Nat.add_le_add cut14 (Nat.mul_le_mul_left 2 total)) (Nat.add_le_add (Nat.zero_le v0) (Nat.zero_le v4)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) branch91) (Nat.add_le_add branch120 lower128)) (Nat.add_le_add lower148 (Nat.mul_le_mul_left 2 branch154))))
                    omega
                  · have lower154 : 1 ≤ v9 := Nat.lt_of_not_ge branch154
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut4 cut5) (Nat.add_le_add cut9 cut11)) (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower128) (Nat.mul_le_mul_left 2 lower148))) (Nat.mul_le_mul_left 2 lower154)))
                    omega
            · have lower127 : 1 ≤ v4 := Nat.lt_of_not_ge branch127
              by_cases branch157 : v0 ≤ 0
              ·
                by_cases branch158 : v10 ≤ 1
                ·
                  by_cases branch159 : v8 ≤ 0
                  ·
                    by_cases branch160 : v9 ≤ 0
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut7 cut8) (Nat.add_le_add cut14 total)) (Nat.add_le_add (Nat.add_le_add (Nat.zero_le v2) (Nat.zero_le v15)) (Nat.add_le_add branch120 lower127))) (Nat.add_le_add (Nat.add_le_add branch157 branch159) (Nat.mul_le_mul_left 2 branch160)))
                      omega
                    · have lower160 : 1 ≤ v9 := Nat.lt_of_not_ge branch160
                      by_cases branch162 : v14 ≤ 0
                      ·
                        by_cases branch163 : v6 ≤ 0
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut3 cut6) (Nat.add_le_add cut9 cut13)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch158) (Nat.mul_le_mul_left 2 branch162)))) (Nat.mul_le_mul_left 2 branch163))
                          omega
                        · have lower163 : 1 ≤ v6 := Nat.lt_of_not_ge branch163
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut3 (Nat.mul_le_mul_left 2 cut4)) (Nat.add_le_add cut5 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v2))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower127) (Nat.mul_le_mul_left 2 branch157)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch162) (Nat.mul_le_mul_left 2 lower163))))
                          omega
                      · have lower162 : 1 ≤ v14 := Nat.lt_of_not_ge branch162
                        by_cases branch166 : v6 ≤ 0
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut0) (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut7) cut8)) (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v2)) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch120) (Nat.mul_le_mul_left 4 lower127))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch159) (Nat.mul_le_mul_left 2 lower162)) (Nat.mul_le_mul_left 4 branch166))))
                          omega
                        · have lower166 : 1 ≤ v6 := Nat.lt_of_not_ge branch166
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 cut4) (Nat.add_le_add cut12 (Nat.mul_le_mul_left 2 total))) (Nat.add_le_add (Nat.add_le_add (Nat.zero_le v0) (Nat.zero_le v1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v8)) (Nat.mul_le_mul_left 2 lower1)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add lower92 lower121) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower127) lower160)) (Nat.add_le_add lower162 (Nat.mul_le_mul_left 2 lower166))))
                          omega
                  · have lower159 : 1 ≤ v8 := Nat.lt_of_not_ge branch159
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 cut3) (Nat.add_le_add cut4 cut7)) (Nat.add_le_add (Nat.add_le_add cut9 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower121) (Nat.mul_le_mul_left 2 lower127))) (Nat.mul_le_mul_left 2 lower159)))
                    omega
                · have lower158 : 2 ≤ v10 := Nat.lt_of_not_ge branch158
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 cut3) (Nat.add_le_add cut4 cut7)) (Nat.add_le_add (Nat.add_le_add cut9 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v8)) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower121) (Nat.mul_le_mul_left 2 lower127))) (Nat.mul_le_mul_left 2 lower158)))
                  omega
              · have lower157 : 1 ≤ v0 := Nat.lt_of_not_ge branch157
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 cut3) (Nat.add_le_add cut4 cut7)) (Nat.add_le_add (Nat.add_le_add cut9 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v8))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower121) (Nat.mul_le_mul_left 2 lower127))) (Nat.mul_le_mul_left 2 lower157)))
                omega
        · have lower120 : 1 ≤ v1 := Nat.lt_of_not_ge branch120
          by_cases branch172 : v3 ≤ 0
          ·
            by_cases branch173 : v4 ≤ 0
            ·
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut9)) (Nat.add_le_add (Nat.add_le_add cut12 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 2 lower120)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch172) (Nat.mul_le_mul_left 2 branch173))))
              omega
            · have lower173 : 1 ≤ v4 := Nat.lt_of_not_ge branch173
              by_cases branch175 : v0 ≤ 0
              ·
                by_cases branch176 : v1 ≤ 1
                ·
                  by_cases branch177 : v5 ≤ 1
                  ·
                    by_cases branch178 : v6 ≤ 0
                    ·
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut11) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch172)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch175) (Nat.mul_le_mul_left 2 branch177)))) (Nat.mul_le_mul_left 2 branch178))
                      omega
                    · have lower178 : 1 ≤ v6 := Nat.lt_of_not_ge branch178
                      by_cases branch180 : v9 ≤ 0
                      ·
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut2) (Nat.add_le_add cut4 cut7)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v2))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower173) (Nat.mul_le_mul_left 2 branch175)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower178) (Nat.mul_le_mul_left 4 branch180))))
                        omega
                      · have lower180 : 1 ≤ v9 := Nat.lt_of_not_ge branch180
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut4) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut6)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut12) cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 lower1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 2 lower120))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch172) (Nat.mul_le_mul_left 2 lower173)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower178) (Nat.mul_le_mul_left 4 lower180)))))
                        omega
                  · have lower177 : 2 ≤ v5 := Nat.lt_of_not_ge branch177
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut3) (Nat.add_le_add cut4 (Nat.mul_le_mul_left 2 cut5))) (Nat.add_le_add (Nat.add_le_add cut7 cut8) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut9) (Nat.mul_le_mul_left 2 cut12)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut13) (Nat.mul_le_mul_left 6 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v0)) (Nat.mul_le_mul_left 2 (Nat.zero_le v8)))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 lower120)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch172) (Nat.mul_le_mul_left 6 lower177)))))
                    omega
                · have lower176 : 2 ≤ v1 := Nat.lt_of_not_ge branch176
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut8 cut9))) (Nat.add_le_add (Nat.add_le_add cut11 cut13) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower176))))
                  omega
              · have lower175 : 1 ≤ v0 := Nat.lt_of_not_ge branch175
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut5)) (Nat.add_le_add (Nat.add_le_add cut6 cut9) (Nat.add_le_add cut12 cut13))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 branch91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower120) (Nat.mul_le_mul_left 2 branch172))) (Nat.mul_le_mul_left 2 lower175)))
                omega
          · have lower172 : 1 ≤ v3 := Nat.lt_of_not_ge branch172
            by_cases branch186 : v0 ≤ 0
            ·
              by_cases branch187 : v6 ≤ 0
              ·
                by_cases branch188 : v9 ≤ 0
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut2) cut6) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut7) cut8)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut9) cut11) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 2 lower1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch91) (Nat.mul_le_mul_left 2 lower120))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 lower172) (Nat.mul_le_mul_left 2 branch187)) (Nat.mul_le_mul_left 4 branch188))))
                  omega
                · have lower188 : 1 ≤ v9 := Nat.lt_of_not_ge branch188
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut3) (Nat.add_le_add cut4 cut9)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut11) (Nat.mul_le_mul_left 2 cut13)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v8))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower120) (Nat.mul_le_mul_left 2 branch186)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch187) (Nat.mul_le_mul_left 2 lower188))))
                  omega
              · have lower187 : 1 ≤ v6 := Nat.lt_of_not_ge branch187
                by_cases branch191 : v9 ≤ 0
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 (Nat.mul_le_mul_left 2 cut2)) (Nat.add_le_add cut6 cut7)) (Nat.add_le_add (Nat.add_le_add cut8 (Nat.mul_le_mul_left 2 cut9)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch91) (Nat.mul_le_mul_left 2 lower120)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower172) (Nat.mul_le_mul_left 4 branch191))))
                  omega
                · have lower191 : 1 ≤ v9 := Nat.lt_of_not_ge branch191
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut4) cut5) (Nat.add_le_add cut8 cut11)) (Nat.add_le_add (Nat.add_le_add cut15 (Nat.mul_le_mul_left 3 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v2)) (Nat.mul_le_mul_left 2 lower1)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower92) (Nat.mul_le_mul_left 2 lower120)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower172) (Nat.mul_le_mul_left 2 branch186))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower187) (Nat.mul_le_mul_left 2 lower191))))
                  omega
            · have lower186 : 1 ≤ v0 := Nat.lt_of_not_ge branch186
              by_cases branch194 : v6 ≤ 0
              ·
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut0) cut2) (Nat.add_le_add cut3 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 (Nat.mul_le_mul_left 2 cut7)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut9) (Nat.mul_le_mul_left 2 cut11)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 5 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v2))) (Nat.add_le_add (Nat.mul_le_mul_left 4 lower1) (Nat.mul_le_mul_left 2 lower120))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower172) (Nat.mul_le_mul_left 2 lower186)) (Nat.mul_le_mul_left 4 branch194))))
                omega
              · have lower194 : 1 ≤ v6 := Nat.lt_of_not_ge branch194
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut2) (Nat.add_le_add cut4 cut5)) (Nat.add_le_add (Nat.add_le_add cut9 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v8))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower92)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower120) (Nat.mul_le_mul_left 2 lower186))) (Nat.mul_le_mul_left 2 lower194)))
                omega
    · have lower91 : 1 ≤ v2 := Nat.lt_of_not_ge branch91
      by_cases branch197 : v3 ≤ 0
      ·
        by_cases branch198 : v1 ≤ 0
        ·
          by_cases branch199 : v2 ≤ 1
          ·
            by_cases branch200 : v4 ≤ 0
            ·
              by_cases branch201 : v0 ≤ 0
              ·
                by_cases branch202 : v6 ≤ 0
                ·
                  by_cases branch203 : v5 ≤ 1
                  ·
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut11) (Nat.add_le_add cut13 cut14)) (Nat.add_le_add (Nat.add_le_add total (Nat.mul_le_mul_left 2 branch197)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch201) (Nat.mul_le_mul_left 2 branch202)))) (Nat.mul_le_mul_left 2 branch203))
                    omega
                  · have lower203 : 2 ≤ v5 := Nat.lt_of_not_ge branch203
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut5)) (Nat.add_le_add (Nat.add_le_add cut7 cut9) (Nat.add_le_add cut12 cut13))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch197) (Nat.mul_le_mul_left 2 branch202))) (Nat.mul_le_mul_left 2 lower203)))
                    omega
                · have lower202 : 1 ≤ v6 := Nat.lt_of_not_ge branch202
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut1)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut10)) (Nat.add_le_add (Nat.add_le_add cut12 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower91) (Nat.mul_le_mul_left 4 branch197)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch200) (Nat.mul_le_mul_left 2 lower202))))
                  omega
              · have lower201 : 1 ≤ v0 := Nat.lt_of_not_ge branch201
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut0) (Nat.mul_le_mul_left 3 cut1)) (Nat.add_le_add cut3 (Nat.mul_le_mul_left 3 cut5))) (Nat.add_le_add (Nat.add_le_add cut7 cut9) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut10) cut11))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut12 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 6 total) (Nat.mul_le_mul_left 4 lower91))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch197) (Nat.mul_le_mul_left 4 branch200)) (Nat.mul_le_mul_left 4 lower201))))
                omega
            · have lower200 : 1 ≤ v4 := Nat.lt_of_not_ge branch200
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut5) (Nat.add_le_add cut7 (Nat.mul_le_mul_left 2 cut12))) (Nat.add_le_add (Nat.add_le_add cut13 (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 4 branch197)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch198) (Nat.mul_le_mul_left 2 lower200))))
              omega
          · have lower199 : 2 ≤ v2 := Nat.lt_of_not_ge branch199
            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut7) (Nat.add_le_add cut8 cut10))) (Nat.add_le_add (Nat.add_le_add cut11 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower199))))
            omega
        · have lower198 : 1 ≤ v1 := Nat.lt_of_not_ge branch198
          by_cases branch210 : v0 ≤ 0
          ·
            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut4 cut5)) (Nat.add_le_add (Nat.add_le_add cut8 cut11) (Nat.add_le_add cut13 cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 lower91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch197) (Nat.mul_le_mul_left 2 lower198))) (Nat.mul_le_mul_left 2 branch210)))
            omega
          · have lower210 : 1 ≤ v0 := Nat.lt_of_not_ge branch210
            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut0) cut1) (Nat.add_le_add cut2 cut4)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut7) (Nat.add_le_add cut9 cut11))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut12 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 5 total) (Nat.mul_le_mul_left 4 lower1))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower91) (Nat.mul_le_mul_left 2 branch197)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower198) (Nat.mul_le_mul_left 2 lower210)))))
            omega
      · have lower197 : 1 ≤ v3 := Nat.lt_of_not_ge branch197
        by_cases branch213 : v5 ≤ 0
        ·
          by_cases branch214 : v0 ≤ 0
          ·
            have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut2) (Nat.add_le_add cut4 cut10)) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut11) (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v8))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower91)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch213) (Nat.mul_le_mul_left 2 branch214))))
            omega
          · have lower214 : 1 ≤ v0 := Nat.lt_of_not_ge branch214
            by_cases branch216 : v1 ≤ 0
            ·
              by_cases branch217 : v0 ≤ 1
              ·
                by_cases branch218 : v12 ≤ 0
                ·
                  by_cases branch219 : v3 ≤ 1
                  ·
                    by_cases branch220 : v2 ≤ 1
                    ·
                      by_cases branch221 : v4 ≤ 0
                      ·
                        by_cases branch222 : v6 ≤ 1
                        ·
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut2) (Nat.add_le_add cut3 cut5)) (Nat.add_le_add (Nat.add_le_add cut8 cut10) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut11) cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 lower91)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch213) (Nat.mul_le_mul_left 2 branch217))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch218) (Nat.mul_le_mul_left 2 branch221)) (Nat.mul_le_mul_left 2 branch222))))
                          omega
                        · have lower222 : 2 ≤ v6 := Nat.lt_of_not_ge branch222
                          have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut2) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut10) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut12) cut14))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower214) (Nat.mul_le_mul_left 2 branch218))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch219) (Nat.mul_le_mul_left 4 lower222))))
                          omega
                      · have lower221 : 1 ≤ v4 := Nat.lt_of_not_ge branch221
                        have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut2)) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut3) cut5)) (Nat.add_le_add (Nat.add_le_add cut6 (Nat.mul_le_mul_left 2 cut7)) (Nat.add_le_add cut8 cut10))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut12) cut14) (Nat.add_le_add (Nat.mul_le_mul_left 6 total) (Nat.mul_le_mul_left 4 lower214))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 branch216) (Nat.mul_le_mul_left 4 branch218)) (Nat.mul_le_mul_left 4 lower221))))
                        omega
                    · have lower220 : 2 ≤ v2 := Nat.lt_of_not_ge branch220
                      have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut3 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 cut7) (Nat.add_le_add cut8 cut10))) (Nat.add_le_add (Nat.add_le_add cut11 cut14) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower220))))
                      omega
                  · have lower219 : 2 ≤ v3 := Nat.lt_of_not_ge branch219
                    have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut2) cut3) (Nat.add_le_add cut4 cut6)) (Nat.add_le_add (Nat.add_le_add cut8 cut9) (Nat.add_le_add cut10 (Nat.mul_le_mul_left 2 cut11)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v8)) (Nat.mul_le_mul_left 2 branch213))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch218) (Nat.mul_le_mul_left 4 lower219))))
                    omega
                · have lower218 : 1 ≤ v12 := Nat.lt_of_not_ge branch218
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut6) (Nat.add_le_add cut7 (Nat.mul_le_mul_left 2 cut10))) (Nat.add_le_add (Nat.add_le_add cut11 (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower91) (Nat.mul_le_mul_left 4 branch213)) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch216) (Nat.mul_le_mul_left 2 lower218))))
                  omega
              · have lower217 : 2 ≤ v0 := Nat.lt_of_not_ge branch217
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 cut1) (Nat.add_le_add cut2 cut3)) (Nat.add_le_add (Nat.add_le_add cut5 cut6) (Nat.add_le_add cut7 cut9))) (Nat.add_le_add (Nat.add_le_add cut10 cut12) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 4 lower217))))
                omega
            · have lower216 : 1 ≤ v1 := Nat.lt_of_not_ge branch216
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut0) cut1) (Nat.add_le_add (Nat.mul_le_mul_left 4 cut2) (Nat.mul_le_mul_left 2 cut4))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut5) (Nat.mul_le_mul_left 3 cut6)) (Nat.add_le_add cut7 cut8))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut9) cut10) (Nat.add_le_add (Nat.mul_le_mul_left 3 cut11) (Nat.mul_le_mul_left 10 total))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 lower1) (Nat.mul_le_mul_left 4 lower197)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch213) (Nat.mul_le_mul_left 4 lower214))))) (Nat.mul_le_mul_left 8 lower216))
              omega
        · have lower213 : 1 ≤ v5 := Nat.lt_of_not_ge branch213
          by_cases branch231 : v6 ≤ 0
          ·
            by_cases branch232 : v1 ≤ 0
            ·
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut0 (Nat.mul_le_mul_left 2 cut3)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut7) cut9)) (Nat.add_le_add (Nat.add_le_add cut10 cut11) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v0))))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower91) (Nat.mul_le_mul_left 2 lower197)) (Nat.add_le_add (Nat.mul_le_mul_left 4 branch231) (Nat.mul_le_mul_left 2 branch232))))
              omega
            · have lower232 : 1 ≤ v1 := Nat.lt_of_not_ge branch232
              have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut4 cut5) (Nat.add_le_add cut7 cut8)) (Nat.add_le_add (Nat.add_le_add cut9 cut11) (Nat.add_le_add (Nat.mul_le_mul_left 3 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v15))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower197) (Nat.mul_le_mul_left 2 lower213))) (Nat.mul_le_mul_left 2 lower232)))
              omega
          · have lower231 : 1 ≤ v6 := Nat.lt_of_not_ge branch231
            by_cases branch235 : v0 ≤ 0
            ·
              by_cases branch236 : v8 ≤ 0
              ·
                by_cases branch237 : v9 ≤ 0
                ·
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut1 cut4) (Nat.add_le_add cut5 (Nat.mul_le_mul_left 2 cut7))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 3 cut8) (Nat.mul_le_mul_left 2 cut14)) (Nat.add_le_add (Nat.mul_le_mul_left 4 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v4))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v15)) (Nat.mul_le_mul_left 4 lower91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower213) (Nat.mul_le_mul_left 2 lower231))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 branch235) (Nat.mul_le_mul_left 2 branch236)) (Nat.mul_le_mul_left 4 branch237))))
                  omega
                · have lower237 : 1 ≤ v9 := Nat.lt_of_not_ge branch237
                  have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut4) cut5) (Nat.add_le_add cut8 cut11)) (Nat.add_le_add (Nat.add_le_add cut15 (Nat.mul_le_mul_left 3 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v1)) (Nat.mul_le_mul_left 2 lower1)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower91) (Nat.mul_le_mul_left 2 lower197)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower213) (Nat.mul_le_mul_left 2 lower231))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch235) (Nat.mul_le_mul_left 2 lower237))))
                  omega
              · have lower236 : 1 ≤ v8 := Nat.lt_of_not_ge branch236
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut2 (Nat.mul_le_mul_left 2 cut4)) (Nat.add_le_add cut8 cut11)) (Nat.add_le_add (Nat.add_le_add cut14 (Nat.mul_le_mul_left 3 total)) (Nat.add_le_add (Nat.mul_le_mul_left 2 (Nat.zero_le v1)) (Nat.mul_le_mul_left 2 (Nat.zero_le v4))))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) (Nat.mul_le_mul_left 2 lower91)) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower197) (Nat.mul_le_mul_left 2 lower231))) (Nat.add_le_add (Nat.mul_le_mul_left 2 branch235) (Nat.mul_le_mul_left 2 lower236))))
                omega
            · have lower235 : 1 ≤ v0 := Nat.lt_of_not_ge branch235
              by_cases branch241 : v9 ≤ 0
              ·
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 cut1) cut2) (Nat.add_le_add cut3 cut4)) (Nat.add_le_add (Nat.add_le_add cut5 (Nat.mul_le_mul_left 2 cut7)) (Nat.add_le_add (Nat.mul_le_mul_left 2 cut8) (Nat.mul_le_mul_left 2 cut9)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 5 total) (Nat.mul_le_mul_left 2 (Nat.zero_le v1))) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower91) (Nat.mul_le_mul_left 2 lower197))) (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 4 lower213) (Nat.mul_le_mul_left 2 lower235)) (Nat.mul_le_mul_left 4 branch241))))
                omega
              · have lower241 : 1 ≤ v9 := Nat.lt_of_not_ge branch241
                have bad := (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add cut4 cut5) (Nat.add_le_add cut12 (Nat.mul_le_mul_left 2 total))) (Nat.add_le_add (Nat.add_le_add (Nat.zero_le v1) (Nat.zero_le v4)) (Nat.add_le_add (Nat.zero_le v8) (Nat.zero_le v15)))) (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left 2 lower1) lower91) (Nat.add_le_add (Nat.mul_le_mul_left 2 lower213) (Nat.mul_le_mul_left 2 lower231))) (Nat.add_le_add lower235 (Nat.mul_le_mul_left 2 lower241))))
                omega

#print axioms impossible
end CutDesign.Certificate298
