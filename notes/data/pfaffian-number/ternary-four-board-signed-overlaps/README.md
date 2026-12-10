# Signed overlaps of short four-board formulas in characteristic three

Fix the known all-even 72-term four-board formula for the product of independent permanents. Compare it with the complete orbit of 70-term optima and the complete orbit of this all-even formula. Matching coordinates can be permuted independently on all four boards. Board positions can also be permuted.

Every nonempty intersection has a single relative sign. All coefficients on the common support agree, or all are opposite. The independent mixed-orbit counts and the self-orbit count establish the following.

| Compared with the fixed 72-term formula | Distinct labeled candidates | Largest support overlap | Least support of the difference | Least support of the sum |
|---|---:|---:|---:|---:|
| 70-term optimum | 4,478,976,000 | 34 | 92 | 74 |
| Other 72-term formulas in this orbit | 25,194,239,999 | 36 | 80 | 72 |

For the mixed case, the 32 candidates attaining overlap 34 have opposite signs throughout their intersection. They form one orbit under the fixed formula's 256 stabilizers and give the 74-term sum. After negation, it is a formula for the four-board target. Its 74 columns have rank 74. The 128 candidates attaining difference 92 have 25 common terms with equal signs. They form one stabilizer orbit. The columns of the 92-term relation have rank 90. The two small text files contain these witnesses.

For the all-even orbit, exactly 64 distinct candidates attain overlap 36, with opposite signs. The 17 candidates giving the smallest nonzero difference have 32 common terms with equal signs. The full histogram also includes the fixed candidate itself.

If an intersection has I terms, with J opposite, the ternary difference length is n+m−2I+J. The sum length is n+m−I−J. Each length counts the distinct projective signing tuples that survive with a nonzero coefficient.

## Checks

The sources are the project's characteristic-three 70-term star construction and the earlier all-even 72-term classification by ebyrwa. The input generator verifies all 1,296 matching coefficients of both reference formulas before comparing their supports. [Four-board star](https://github.com/open-goat/pequalnp-proofs/discussions/153984) · [Earlier four-board classification and signed five-board replay](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

MixedOverlap.cpp recovers the 4,320 different projections onto the first two coordinates and handles the possible last-two-coordinate order. It combines the two remaining independent matching permutations using their support and sign bitsets. AuditMixed.cpp independently fixes representatives modulo the star's 60 pure stabilizers and enumerates the two remaining actions explicitly. The complete histograms must agree.

For the all-even self-comparison the code finds 256 stabilizers, including 32 that preserve the board positions. Three representatives cover all board orders. A stabilizer chain on the four independent matching actions removes duplicate supports. Each signed candidate is counted once.

## Replay

Python 3, NumPy, and a C++20 compiler with OpenMP support are required. On Windows the checker uses WSL for C++.

~~~sh
python replay.py --work work --threads 3
~~~

The two mixed histograms, the self-orbit histogram, and the recovered representatives must match the files in this directory. Use an empty work directory to inspect the new output separately.
