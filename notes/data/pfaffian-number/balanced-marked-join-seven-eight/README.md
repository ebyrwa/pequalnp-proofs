# Sharp raw marked-join costs on seven boards and split bounds on eight

Every balanced marked substitution built from smaller formulas on three and six boards or four and five boards gives at least **1,288 raw terms** on seven boards. Both directions are included. The known 46-term substitution attains 1,288. On eight boards the corresponding bound is 3,220, attained by the four- and six-board split. The five- and five-board split costs at least 3,337, and the three- and seven-board split costs at least 3,222.

| Number of output boards | Sizes of the two inputs | Certified minimum raw length |
|---:|---|---:|
| 7 | 3+6 or 4+5 | 1,288 |
| 8 | 3+7 | 3,222 |
| 8 | 4+6 | 3,220 |
| 8 | 5+5 | 3,337 |

Each bound applies to either assignment of the input and map. Arbitrary input lengths and all linear maps in the stated model are covered. Duplicate expansions can combine across different marked labels. When either side has a simple projection after its marked axis is deleted, two different labels cannot produce coincident joined words, and the bound also holds after collecting reduced expansions. [Uniform 46-term map and constructions](https://github.com/ebyrwa/pequalnp-proofs/blob/2540748b492600751bdbcad24956e8bf8b618467/notes/data/pfaffian-number/six-board-uniform-substitution-rate/README.md)

## Counting the two sides

Let s be the size of the source formula and let t be one more than the number of boards produced by the substitution map. These two inputs produce s+t−2 boards. Write u for the six-entry matching target, B for the ten balanced signing vectors with first entry positive, and H for their span over F₃. Only the source's marked board must be balanced. The map T is linear on H and takes u to the target on t−1 boards. For label i let xᵢ count its occurrences on the marked source board. Let yᵢ be the length of the chosen expression for T(bᵢ). The raw expansion has length x·y.

Let hⱼ be a lower bound for the unrestricted target on j boards. Each of the fifteen ordinary detection supports retains at least a=hₛ₋₁ source terms. Also Σxᵢ≥L=hₛ. On the map side a signed representation of u by balanced labels gives an expression for the t−1-board target. Each of the 87 minimal representation supports therefore has y-sum at least b=hₜ₋₁. There is another global bound. Direct calculation gives

    Σᵢ bᵢ⊗bᵢ = u⊗u     over F₃.

Applying T to the second factor gives a t-board formula of length Σyᵢ. Hence Σyᵢ≥N=hₜ. The replay uses lower bounds 10, 28, 70, 184, 460 and 1,152 on two through seven boards. [Small exact values](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Five-board exact value](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Six-board exact value](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Seven-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md)

## Finite rational proof

The earlier marked-join calculation enumerated the nonnegative covering polyhedron P defined by the fifteen inequalities with right side one. It has 283 vertices in five matching-coordinate orbits. The supplied vertex enumeration reproduces the result from 12,856 square systems with exact arithmetic. The nonnegative orthant is the recession cone. [Original vertex proof and six-board bound](https://github.com/ebyrwa/pequalnp-proofs/blob/81233753ca4eacf8fdcf2f280f8d66eeace5f3c5/notes/data/pfaffian-number/six-board-balanced-marked-join-490/README.md)

Intersect aP with the additional inequality Σxᵢ≥L. Only the uniform old vertex u₀=(a/4,…,a/4) can have sum less than L. The other four vertex orbits remain. Each new vertex on Σxᵢ=L is the intersection with an old edge. If the edge is bounded it joins u₀ to an old vertex. If it is unbounded it has a coordinate direction. It suffices to test all four segment types and one coordinate-ray type, even if some candidate segments are not edges. For L=Σu₀ these five intersection candidates all equal u₀. The recession directions cannot lower x·y because y is nonnegative.

For each candidate x the certificate lists nonnegative rational weights on the valid y inequalities. The sum of their coefficient vectors is coordinatewise at most x. Summing their right sides proves the displayed bound for x·y. The checker performs this test on all nine directed input pairs and nine candidate vectors. It uses no numerical solver.

## Replay

Use Python 3.10 or later. Run the following command in the packet directory.

~~~sh
python -B verify.py
~~~
