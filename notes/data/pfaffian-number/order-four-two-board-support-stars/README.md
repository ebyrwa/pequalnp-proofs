# The 6,400 minimum two-board supports are pairs of three-edge stars

For twice the product of two independent K₃,₃ permanents modulo eight, every shortest signed-determinant formula has six terms. Its support is the set of six signing pairs that occur. Up to independent permutations of the six matching coordinates and an exchange of boards, there are exactly **three support types**. Their labeled sizes are **400, 2,400 and 3,600**. On one board all 20 minimum supports are equivalent. The coefficient and support counts themselves were previously established. [Minimum-formula structure](https://github.com/ebyrwa/pequalnp-proofs/blob/7d38e7e634c889ea2054b963bc735d3ddf3f5858/notes/data/pfaffian-number/order-four-minimum-coefficients-and-signings/README.md) · [Previous enumeration of optimal formulas and supports](https://github.com/ebyrwa/pequalnp-proofs/blob/d6c730a6ac5343dffb326ab384aa6c4772162db0/notes/data/pfaffian-number/enumeration-of-minimum-formulas-mod-eight/README.md)

The support classification applies to every feasible scalar of additive order four over any commutative ring with identity. The coefficient count of 64 per two-board support below is specific to target two modulo eight.

## The shape follows from nine parity equations

In a shortest formula, three of the six matching rows on each board have the same sign across each term. Normalize each signing to be positive on those three reference matchings, absorbing overall signs into its coefficient. Call the other three matchings U. A signing has odd parity, so only four choices remain. They are the single-negative signs at each of the three members of U and the sign D that is negative at all three. For one board there are four distinct terms, so all four labels must occur. There are exactly binom(6,3)=20 such supports.

For two boards write Gᵢⱼ=1 when that pair of labels occurs, and zero otherwise. Combining duplicate pairs would shorten a minimum formula, so G is a four-by-four zero-one matrix with six ones. Every term coefficient is odd modulo eight. For each exceptional matching i on the first board and j on the second, take the mixed difference of the four matching evaluations using i or the reference and j or the reference. Each evaluation equals two. The difference is four times the sum of the coefficients negative at i and at j. This sum is even. The negative labels at i are i and D, so

    Gᵢⱼ + GᵢD + GDⱼ + GDD = 0 modulo two.

Thus Gᵢⱼ is the exclusive OR of a row bit and a column bit. If a of the four row bits and b of the column bits equal one, the number of edges is a(4−b)+(4−a)b. This equals six only for (a,b)=(1,1) or (3,3). Flipping every bit interchanges these descriptions. Every support consists of **two disjoint three-edge stars**. The center of each star is the one degree-three label on its board and is joined to the three degree-one labels on the other board. The two centers are not joined.

Each board now uses all four labels. Its three singleton labels identify U without choosing a reference. Each singleton has a unique exceptional matching even when the entire signing is negated. D is balanced, with three signs of each kind. Repeated reference coordinates, changes of normalization, and complements of balanced representatives do not identify any additional labeled supports.

## Which graphs occur?

For each fixed pair of triples U there are four choices of center on each board, giving sixteen graphs. The verifier tests the sixteen distinct matching equations for each graph modulo eight. All sixteen graphs occur, each with 64 coefficient assignments. This also gives an independent count of 20²·16=6,400 labeled supports. If a different matching is used as the fixed reference, some coefficient signs change. Negation permutes the odd residues modulo eight and preserves the count.

For a general scalar r of order four, any minimum formula projects to a minimum modulo-eight formula on the same support by the rigidity theorem. For the converse, feasibility gives an element a with 4a=2r. Then 8a=0 and b=r−2a satisfies 2b=0. Multiply a modulo-eight solution's integer coefficients by a and add b to one coefficient. Its sign at every matching evaluates b to the same element, so this gives target r. Every coefficient still has nonzero fourfold multiple 2r, and all signing sites remain. [General existence and minimum size](https://github.com/ebyrwa/pequalnp-proofs/blob/8f29468d3830a0e0738cd0b9343e8960011d67b5/notes/data/pfaffian-number/order-four-all-rings-exact-linear/README.md)

## Two symmetry groups

Under arbitrary matching-coordinate permutations, a local center is either D or a singleton. The local counts are 20 and 60, respectively. The three possibilities after an exchange of boards give the full orbit sizes.

| Centers | Labeled supports |
| --- | ---: |
| Both D | 400 |
| One D, one singleton | 2,400 |
| Both singleton | 3,600 |

Under vertex relabelings of the actual K₃,₃ graphs, the answer is **two orbits on one board and fifteen on two boards**, including an exchange of boards. To see the difference, label matchings by permutations in S₃. Row and column permutations act by left and right multiplication, and transposition acts by inversion. The resulting group has order 72 and preserves the partition into three even and three odd matchings, up to exchange. It is the full group preserving that unordered partition, which also has order 72.

A triple U either consists entirely of one parity (two choices) or meets the two parities in sizes two and one (eighteen choices). For a triple of one parity, the center types are D and singleton. For a mixed triple they are D, a singleton from the majority parity, and the singleton from the minority parity. There are five local types. Independent graph operations and a board exchange give the fifteen unordered pairs of types.

## Replay

Run `python3 -B verify.py` with Python 3. The verifier enumerates all 8,008 six-edge graphs, tests the coefficient assignments for each surviving graph and computes the orbit sizes under both symmetry groups.


