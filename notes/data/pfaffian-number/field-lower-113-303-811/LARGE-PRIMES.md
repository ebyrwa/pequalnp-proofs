# Extension to prime characteristics at least 113

The four-, five-, and six-board lower bounds 113, 303, and 811 also hold over every field of prime characteristic at least 113. The color enumeration in the main proof holds in every characteristic outside two and three. Only the last two histograms require a new argument.

Orient each singleton column to have coordinate sum four. Fix a field of characteristic `p ≥ 113`. Every term in either remaining 42-term slice has a nonzero coefficient. Its label triple is distinct. Otherwise merging or removing terms would give a formula of length at most 41 with at most 14 singletons on each axis. The three-board lower bound is 41, and every formula of length 41 has at least 22 singletons on each axis. [Earlier field-independent proof](previous/UNIFORM.md)

Write `w=8c` for a scaled original coefficient. Under the all-ones contraction on a singleton axis, four times the normalized projected coefficient equals `w/3`. At 13 terms the oriented singleton-singleton entries of the projected formula have seven quarter-weights of one and one of two. The five other quarter-weights have absolute value one. Here a quarter-weight means four times a coefficient. At 14 terms with nine singleton-singleton entries and a simple support, all nine of their quarter-weights are one. The other five quarter-weights have absolute value one. The verifier solves the 53 candidate support systems over the rationals. For its chosen Gaussian pivots and inconsistency witnesses, only two and three divide the necessary numerators or denominators. The same classifications and weights follow in the stated characteristics. The complete support list comes from the published two-board proof. [Support classification and attribution](thin/README.md)

## The 13,13,13 histogram

There are eight all-singleton terms. All have a positive integer lift of `w`, seven equal to three and one equal to six. The twelve terms containing one or two singletons have lifts of absolute value three. The other 22 terms have only balanced labels.

## The 14,14,14 histogram

There are nine all-singleton terms. If a contraction has a repeated projected pair, there is exactly one such pair. Merging it gives the 13-term optimum with eight singleton-singleton entries. Since the raw contraction has nine, both terms of the pair are singleton on all three axes. Thus each of the twelve terms with one or two singletons has a unique projected position on a singleton axis. Its lift has absolute value three.

An all-singleton term with a unique projected position on some axis has lift three or six. Call such a term fixed. Any other all-singleton term must belong to the repeated pair on every axis. It has three distinct partners, one for each axis. Each partner agrees with it in two coordinates and differs in the third. There is only one repeated pair on each axis, so all three partners are fixed and there is at most one term without a fixed value. The weight sum on each repeated pair is three or six. Subtracting one fixed partner's lift gives a lift of minus three, zero, or three. Zero is impossible.

The sum of the nine lifted all-singleton weights is 27 in the field, by any singleton contraction. Its absolute value is at most 54 as an integer, so it equals 27 over the integers. A negative lift would require a partner of weight six on all three axes. These three partners are distinct. But one negative lift among nine forces exactly two weights of six to sum to 27. Hence all nine lifts are three. The remaining 21 terms have only balanced labels.

## The integer obstruction on a line

In either histogram the all-singleton weights are positive, with sum 27. The other twelve singleton-bearing terms have weights of absolute value three. All these weights are integers divisible by three. Apply the five-coordinate transformation from the thin-slice proof, and select any fixed pivot on each board. A balanced column maps to an unsigned edge up to sign. An oriented singleton maps to zero or to a vector with four ones and one zero. [Coordinate transformation](thin/README.md)

There are 25 lines parallel to a fixed axis. Every balanced triple meets four lines. There are at most 22 balanced triples, so some line meets at most three. Choose an integer vector `z` on its five coordinates that kills these unsigned edges. If they miss a vertex, take the indicator of that vertex. If they cover all five, they form one isolated edge and a two-edge path. Put one on both leaves, minus one at the center, and zeros elsewhere. The entries of `z` sum to one. Its pairing with an unsigned edge has absolute value at most two. Its pairing with a transformed oriented singleton is zero, one, or two.

Evaluate the transformed formula on this line against `z`. The target is eight after scaling. All balanced triples vanish. The all-singleton terms contribute an integer between zero and 54. The twelve terms with one or two singletons contribute an integer of absolute value at most 72. The integer residual `D` therefore satisfies

```text
−118 ≤ D ≤ 80,    D ≡ 2 (mod 3),    D ≡ 0 (mod p).
```

For primes greater than 118, this would force `D=0`. At `p=113`, the only multiples in the interval are −113 and zero. Neither is two modulo three. This rules out both histograms in every prime characteristic of at least 113.
