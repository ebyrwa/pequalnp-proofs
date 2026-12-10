# A five-board and a three-board marked join has sharp raw cost 508

Consider two formulas for products of independent K₃,₃ permanents over F₃, one on five boards and one on three. Mark a board on each side and suppose it uses only balanced signings. Use one formula as the source. On the other side, require that grouping by the marked label specifies a linear map on the balanced matching hyperplane with the prescribed target image. Substituting the map for the marked board yields a six-board formula. In either direction the least possible cost before combining repeated six-board words is **508**. The construction here attains 508 distinct words. The known balanced four-board/four-board join gives 490. [Four-board/four-board join](https://github.com/ebyrwa/pequalnp-proofs/blob/81233753ca4eacf8fdcf2f280f8d66eeace5f3c5/notes/data/pfaffian-number/six-board-balanced-marked-join-490/README.md)

The proof also gives a sharp five-board bound with no restriction on the length. On a balanced marked board, **at least 162 terms avoid any one specified label**. The other four boards may use all sixteen signings. In particular, a label in a 184-term formula with a balanced marked board can occur at most 22 times.

## Nine cuts outside one label

Fix a balanced signing h. It splits the six matching positions into two triples according to sign. The nine ordinary cuts that miss h correspond to the nine edges across this split. The other nine balanced labels arise by swapping one position from each triple. Index both sets by a 3×3 grid. The incidence between a cut and a label is one exactly when their sites share one grid coordinate. Each ordinary cut retains at least 70 terms on the four remaining boards. Thus the count t outside h satisfies 4t≥630. [Four-board minimum and signed star classification](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

Write the nine cut lengths as 70+eᵢⱼ, so Σe=4t−630. If xᵢⱼ is the multiplicity at a label outside h, summing the cut equations by rows and columns gives

    2xᵢⱼ = 350−2t + Σₖ eᵢₖ + Σₖ eₖⱼ − eᵢⱼ.

The verifier enumerates the nonnegative excesses for 158≤t≤161 up to row and column permutations and transposition. It retains nonnegative integral label counts. The coefficient on h is absent from all nine cuts and all of their sums and differences.

Each raw cut of size 70 or 71 reduces to a signed 70-term star. A 71-list splits one star site into two identical sites with the opposite sign. For two such cuts f,g let p and m count their shared input terms with equal and opposite signs. Let I count common sites of their star centers, N those with opposite signs. Put δ=2(|f|+|g|−140). Unspoiled raw occurrences at distinct star sites give

    I−N ≥ p−δ,   N ≥ m−δ,   I ≥ p+m−δ.

The weights of the sum and difference of the centers also give 140−I−N≤|f+g| and 140−2I+N≤|f−g|, where the right sides count active raw input terms. The bundled project histogram supplies every possible (I,N), including the identical-center case (70,0). No independence assumption about the grouped tails is required. [Signed overlap data and short-cut tests](https://github.com/ebyrwa/pequalnp-proofs/blob/f5cd2e4cbe3a8e04b248f9afa2f84d11d646a08d/notes/data/pfaffian-number/five-board-183-lower/README.md)

| t | Integral grid orbits | After the signed pair tests |
|---:|---:|---:|
| 158 | 1 | 0 |
| 159 | 11 | 0 |
| 160 | 71 | 0 |
| 161 | 382 | 3 |

Each remaining grid has a triangle of cuts with lengths 70,72,72. Their normalized signed covectors sum to zero on every balanced input label. Each pair in the triangle has more than eight compulsory opposite raw matches. The previously proved 70–72 triangle test then requires all three centers to be even 72-term words, contradicting the 70-term cut. It applies before combining projected terms and allows the other boards to use singleton signings. This proves t≥162. The 184-term witness with a distinguished label of multiplicity 22 attains it.

## Counting a join

Let b₀,…,b₉ denote the ten balanced signing labels. Orient them so their first matching coordinate is positive. If grouping a map gives signed tensors T(bᵢ), let yᵢ be the number of output words at label i. The sum of the bᵢ⊗T(bᵢ) is the original formula supplying the map. For a source with marked degrees xᵢ the raw cost is Σxᵢyᵢ. Write s for the total size on the three-board side and n for the five-board size. The known minima give s≥28 and n≥184.

If s=28, there are two orbits on the three-board side. The first has degree one at one label and three at all others. Its cost against the five-board side is n+2t≥184+324=508. The second has degree two everywhere and two extra occurrences on an ordinary four-label cut. Its cost is at least 2n+2·70≥508. These arguments apply in both directions because the marked list on the map side is itself a representation of the source permanent. [Three-board orbit classification](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Exact five-board minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md)

For s≥29 use the covering polyhedron P={X≥0 : AX≥1}, where A is the fifteen-by-ten ordinary-cut incidence matrix. The source degree vector divided by the minimum on its unmarked boards belongs to P. Every signed representation of the one-board target on a support U implies Σᵢ∈ᵁ yᵢ≥D, where D is the unmarked target minimum of the map side. The earlier vertex calculation proves that every nonuniform vertex X of P has X·y≥3D/4. The unique uniform vertex has entries 1/4. Recession directions are nonnegative. [Exact vertices and packing certificates](https://github.com/ebyrwa/pequalnp-proofs/blob/81233753ca4eacf8fdcf2f280f8d66eeace5f3c5/notes/data/pfaffian-number/six-board-balanced-marked-join-490/README.md)

For a five-board source, every nonuniform vertex gives cost at least 70·3·10/4=525. The uniform vertex gives at least 70·29/4=507.5. The integral cost is at least 508.

For a three-board source take its polyhedron in actual counts, 10P. Intersect it with Σx≥29. The uniform vertex, of total 25, is the only old vertex removed. Every remaining old vertex gives at least 10·3·70/4=525. A new vertex lies where an edge from the removed uniform vertex meets the plane Σx=29. At the uniform vertex all fifteen incidence inequalities are tight and all coordinates are positive. An edge direction d can therefore be found by choosing nine independent tight rows, imposing their annihilation, normalizing Σd=1 and checking Ad≥0. The sum is positive for every nonzero feasible direction because the incidence matrix has full column rank and every column has sum six.

There are two orbits of directions. The intersection point is x=(5/2)1+4d. For both orbits the verifier gives nonnegative multipliers for signed one-board supports with total multiplier six. Along with half the inequality Σy≥184, their coordinatewise loads fit inside x, proving x·y≥6·70+184/2=512. The computation uses exact rational arithmetic. This completes the reverse-direction lower bound.

## Attainment and replay

The supplied three-board and five-board lists both give linear maps on their first marked axes. The checker groups their signed words, verifies each required map and target by ternary elimination, and joins their equal first labels. It obtains 508 distinct words and checks all 46,656 six-board matching coefficients. This single pair therefore attains 508 in either orientation. [Five-board witness source and map construction](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md)

Run `python3 -B verify.py` with Python 3.10 or later and NumPy. It reconstructs the grid cases, tests the two rational direction orbits and verifies the explicit join.
