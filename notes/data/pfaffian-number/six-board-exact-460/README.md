# Six independent K₃,₃ boards have exact Pfaffian number 460 modulo three

Two explicit 460-term signed edge-mask formulas attain the cut lower bound. Both represent the permanent of six independent K₃,₃ boards over the field of three elements. The exact count also holds for every target scalar of additive order three or six in a commutative ring. The previous published six-board formula had 490 terms. [Earlier 490-term construction](https://github.com/ebyrwa/pequalnp-proofs/blob/b6d9e3bcde5a69deae366e72a2ca6a28222a72bb/notes/data/pfaffian-number/six456/README.md)

## Upper bound and replay

Each witness contains 460 rows, with six decimal edge masks per row and one mask per board. Bit 3i+j marks a negative sign on edge (i,j), using vertex indices 0, 1 and 2. A determinant matching contributes its permutation sign times its three edge signs. All external coefficients are one. The verifier sums all 460 products using integer arithmetic and checks that the result is one modulo three at every one of the 46,656 matching tuples.

Use Python 3.10 or later. Run the following command in the packet directory.

~~~sh
python -B verify.py
python -B colors.py
~~~

Both witnesses have 460 distinct projective six-board sites. Every board uses all ten balanced signing labels, each exactly 46 times. The two filenames identify the marked triangle classes in the construction below. The formulas are inequivalent under independent matching-coordinate permutations and board permutations. The first formula has three integer matching coefficients of absolute value 460. The second has maximum absolute value 268. Absolute coefficient magnitudes are invariant under these symmetries.

## Lower bound and scope

A local signing is a vector of six matching signs. Up to an overall sign, the sixteen possible determinant signings consist of ten balanced vectors (three plus signs) and six singleton vectors (one exceptional sign). For each unordered matching pair {i,j}, use the integral functional

    Lᵢⱼ(x) = Σₖ xₖ − 2(xᵢ+xⱼ).

It has four positive and two negative coefficients. Its value on the all-one target is 2. Its value on each balanced signing is nonzero for exactly six of the fifteen pairs, and on each singleton signing for exactly five. Every nonzero signing value is +4 or −4. Thus the sizes of the fifteen children of any N-term six-board formula sum to at most 6N, even when coefficients come from a commutative ring.

For a target scalar r of additive order three or six, each child targets 2r of additive order three. The published five-board theorem requires at least 184 terms for each child, including arbitrary ring coefficients. Therefore 6N ≥ 15·184 = 2760 and N ≥ 460. [Five-board field theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Five-board arbitrary-ring order-three theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/275fb64c0a526f4b16fa297abffc9f82a5f89fdb/notes/data/pfaffian-number/five-board-order-three-exact-184/README.md)

When 3r = 0, multiply all 460 coefficients of either integer certificate by r. Every matching coefficient becomes r. If r has order six, first use 4r at every term. Then add 3r to one coefficient. Every term evaluates to +1 or −1 and 3r = −3r, so this adds 3r at each matching. The resulting target is 7r = r. [Fixed-support order-six transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/fc11cd35d39b8706e2c24101eb37814a4f5c07f9/notes/data/pfaffian-number/order-six-and-universal-boards-through-nine/README.md)

## Construction

The starting point was ebyrwa's published five-board orbit-12 witness with 184 terms. The signed-overlap calculation for the two known five-board orbits supplied its physical symmetry action. Search for three transforms of orbit 12 with a common signed set K of 46 sites. The three exclusive sets then have 138 sites each. The search produced two marked triangle classes under symmetries of the fixed word. [Source five-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Signed-overlap calculation](https://github.com/ebyrwa/pequalnp-proofs/blob/fd9a2b69a1087916ce55eb6445ae5f6f58801c76/notes/data/pfaffian-number/five-board-184-sharp-signed-overlaps/README.md)

Use positions a,b,c on the new board to index the triangle. On each common site use the signing (+++---). On an exclusive site, assign two plus signs and one negative sign to a,b,c. The two positive coordinates identify the triangle edge for the unique source word that uses the site. Assign one positive sign and two negative signs to the remaining three coordinates d,e,f. Those three choices give three colors.

Let K also denote the signed sum of the common five-board columns. The exclusive columns have total zero over the field of three elements. Each of the three source words equals the five-board target u, and their sum uses the common columns three times. For a fixed color, its new matching row equals −K plus twice the signed sum of the exclusive sites of that color. Each color must therefore have signed sum (u+K)/2. In each marked class the 414 exclusive columns have rank 410. Enumerating the 81 ternary solutions of the color equation gives exactly three zero-one solutions. Each has 138 sites, and together they form a partition. They determine all six coordinates of the new board. The supplied masks directly certify the resulting two formulas. The second checker reconstructs the marked triangle and all its color solutions from each mask file alone.
