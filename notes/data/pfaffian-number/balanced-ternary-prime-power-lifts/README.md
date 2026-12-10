# What a balanced ternary formula costs to lift

For the unit target on five independent K₃,₃ boards over Z/3ᵗ, t≥2, suppose every term with coefficient nonzero modulo three uses balanced signings on all boards. **At least 123 additional terms have coefficients divisible by three but nonzero modulo nine. The formula therefore has at least 307 terms.** This applies to both published minimum 184-term ternary formulas, for every choice of lifts of their coefficients. A formula whose reduction uses singleton signings lies outside this conclusion. [Exact five-board ternary minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md) · [Original 184-term witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md)

There are also two explicit lifts, valid over the dyadic rationals and hence at every odd precision. A minimum ten-term two-board ternary formula needs exactly five added terms for a lift modulo nine, and the same **15-term formula** works at every higher precision. A minimum 28-term three-board ternary formula has a **64-term lift** with 36 added words consisting entirely of singleton signings. That many added words are necessary when every added signing on every board is a singleton.

## Reading the first digit

Collect equal normalized signing words. The sixteen one-board signing columns have first matching coordinate one and an odd number of negative signs. Ten are balanced and have coordinate sum zero. The other six can be oriented as sⱼ=u−2eⱼ, where u is the all-one vector. Their coordinate sums are four. The coordinate sum of the target is six.

Apply coordinate sum on one marked board, modulo nine. All terms whose coefficients are units modulo three vanish because their marked signing is balanced. The terms with coefficients exactly divisible by three can now be divided by three. Up to multiplication by a fixed nonzero ternary scalar, the remaining terms that use a singleton on the marked board give a prime-field formula for the target on the other boards. This assertion holds for every marked board of the original formula.

For two boards there must be at least four such terms on each of the two possible marked boards. If there were just four added words, all four would have singleton signings on both boards. But the six columns sⱼ form a basis over F₃: their matrix is J−2I and its inverse exists modulo three. The coordinates of u in this basis are all nonzero because the sum of the six columns is 4u. Therefore four singleton columns cannot give the one-board target. This proves the lower bound of five additions. Every two-board minimum ternary formula is a matching-coordinate relabeling of the diagonal ten-term formula. The witness in `two.json` has that diagonal leading part and five additions with coefficient ±3/4. Relabeling gives a lift of every minimum. [Two-board orbit classification](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

The three-board witness in `three.json` has denominator 32, with unit words on the earlier 28-term optimum with degrees (1,3,…,3). All 36 additions have coefficients ±3/32. Marking any board and keeping its singleton terms gives all 36 ordered singleton pairs on the others. Conversely the above basis argument shows that the two-board target has all 36 coordinates nonzero in this tensor basis. Thus any lift of an all-balanced three-board reduction using only all-singleton additional words needs 36 of them. The verifier checks both integer witnesses directly on every matching tuple. [The 28-term ternary source orbits](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md)

## The five-board count

Write a pair of prices as (price of a singleton, price of a balanced signing). On the marked board the trace operation above gives prices T=(1,0). On each of three other boards, contract by a uniformly relabeled covector taking value one on the ternary target. Use either a covector that sees one of the six singletons and all ten balanced labels or an ordinary covector that sees two of the six singletons and four of the ten balanced labels. The mean survival prices are respectively A=(1/6,1) and B=(1/3,2/5). The choices on different boards are independent.

One board then remains. The coordinatewise minimal possible pairs of singleton and balanced counts in any ternary one-board formula are (0,4), (2,3), (3,1) and (6,0). The verifier obtains these four pairs by adding each of the sixteen possible signings with coefficient zero, one or two. It follows that either terminal price W=(1/6,1/2) or V=(5/21,2/7) charges at least one to a formula for that target.

Average each of the following rows uniformly over permutations of the five boards. Its expected charge on the additional words is at least one by the successive projections. Multiply each inequality by the indicated weight.

| Prices on the five boards | Weight |
|---|---:|
| T, A, A, A, W | 39/139 |
| T, A, A, B, W | 5535/556 |
| T, B, B, B, W | 4275/2224 |
| T, B, B, B, V | 15330/139 |

An added word with k singleton coordinates pays the mean product of its five prices, computed over the possible k positions. For k=0,…,5 the verifier checks that its total charge over the four weighted rows is at most one. The weights sum to 272319/2224, greater than 122. Thus at least 123 added words are necessary. Reduction modulo three gives at least 184 further words with unit coefficients.

## Replay

The witness format lists normalized signing indices followed by an integer coefficient numerator. Each file supplies its common denominator. The checker uses the Python standard library. Run `python -B verify.py` in this directory.
