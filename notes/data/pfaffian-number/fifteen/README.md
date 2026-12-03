# The 17 singleton-count signatures of 15-term two-copy formulas

Consider two independently weighted copies of $K_{3,3}$ over a field of characteristic other than two or three. On each board, call a normalized determinant column **singleton** if its six matching signs contain one exceptional sign. Write $(a,b,c)$ for the number of singleton occurrences on the two boards and the number of terms that have singleton labels on both. Exchange the boards so that $a\le b$.

Exactly **17 signatures** occur in a formula with 15 nonzero terms. A projected formula may repeat a pair of labels. The table lists every possible $c$ for each pair $(a,b)$.

| $a$ | $b$ | Possible $c$ |
|---:|---:|---|
| 4 | 4 | 3 |
| 7 | 7 | 6 |
| 7 | 9 | 6 |
| 7 | 11 | 6 |
| 8 | 10 | 7 |
| 8 | 11 | 7 |
| 9 | 9 | 6, 7, 8 |
| 9 | 10 | 7, 8 |
| 9 | 11 | 8 |
| 10 | 10 | 7, 8, 9 |
| 10 | 11 | 9 |
| 11 | 11 | 10 |

Ten signatures come from splitting one term of a 14-term formula. All four possible color classes occur in each 14-term signature, so the split can add any one color pair. The seven additional signatures are $(4,4,3),(7,7,6),(7,9,6),(7,11,6),(9,9,6),(9,9,7),(10,10,7)$. Each has a witness with quarter-integer coefficients whose nonzero numerators have absolute value at most three. These witnesses therefore work over every field in the statement. The real two-copy minimum of 13 is due to Priyanshu Pant and Ranveer Singh. [Pant and Singh](https://arxiv.org/abs/2609.22928) · [13- and 14-term classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

The two-copy optimum under the additional condition $a\le4$ is exactly 15. There are two simple support orbits at that optimum, using independent permutations of the six matching coordinates and exchange of boards. Their three two-singleton entries all have oriented weight $+3/4$. Orienting a singleton label means choosing its overall sign to make the sum of its six coordinates positive. At $a=7$, the numbers of simple support orbits for $b=7,9,11$ are eight, five, and four.

## Weights when exactly six pairs are singleton

There are 22 support orbits with six two-singleton entries. The table gives the six coefficients after orienting the singleton columns and multiplying each coefficient by four. In positive characteristic, interpret these integers in the field.

| Singleton counts on the two boards | Weights in quarter units | Support orbits |
|---|---|---:|
| 7, 7 | 1, 1, 1, 2, 2, 2 | 8 |
| 7, 9 | 1, 1, 1, 2, 2, 2 | 5 |
| 7, 11 | 1, 1, 1, 2, 2, 2 | 4 |
| 9, 9 | 1, 1, 1, 2, 2, 2 | 1 |
| 9, 9 | 1, 1, 1, 1, 2, 3 | 4 |

Every formula with thirteen or fourteen terms has at least seven two-singleton entries. Combining a repeated pair or eliminating a coefficient along a linear dependence would produce a shorter formula with at most six such entries. Thus the fifteen support columns are independent in every field where the formula exists, and they determine the coefficients uniquely.

The full signature table leaves four possibilities for the singleton counts. The original low-count search already lists every support orbit for the three possibilities beginning with seven. For the remaining pair of counts, nine and nine, the additional search retains every candidate through the exact linear check. Five of the 177 candidate orbits give formulas. Their quarter-integer coefficients solve all 36 matching equations in every permitted field. The rank checks below exclude additional supports in other permitted characteristics.

## Verification

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. Run the following command in this directory. Set <code>CXX</code> to select a different compiler.

~~~sh
python3 replay15.py --work-dir ./replay-output
~~~

The search fixes both 16-entry label-count vectors up to the matching-coordinate permutations. For each vector it enumerates how many occurrences at each label are paired to singleton labels on the opposite board. It identifies equivalent assignments under the permutations preserving that vector. The replay uses the same 127 cuts as the earlier minimum-formula proof. A set supporting a one-copy formula must hit every cut. In particular, the four entries of a size-four projection must hit four distinct labels forming one of twenty admissible sets.

Using these constraints, the C++ component enumerates simple bipartite supports with 15 edges. A repeated pair combines to a shorter formula. A dependence among the fifteen columns also gives a shorter formula by eliminating a coefficient. Since a two-copy formula needs at least thirteen terms, the original signature must then be obtainable by adding one color pair to a 14-term signature or two to the 13-term signature. Both possibilities are among the ten signatures already listed.

For $a\le7$, the search retains all 43 candidate support orbits and the exact linear check accepts 19. For $a\ge8$, the search skips the ten known signatures. It retains 1,281 supports while testing the other signatures. When a modular rank calculation suggests a witness, the C++ search can stop checking that signature. The Python replay verifies each such witness exactly in every permitted field.

For each necessary exclusion, the replay either proves dependence over the rationals or finds a nonzero full-size integer minor of the matrix formed by the support and the target. In the latter case, it tests the ranks directly modulo each prime divisor of that determinant greater than three. Every other permitted characteristic preserves the exclusion. The replay uses only standard libraries and prints the complete table.
