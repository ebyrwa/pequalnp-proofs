# Denominators of coefficients on the real length-41 checkpoint

For every minimal three-board real formula whose color histogram and label margins occur in the supplied length-41 checkpoint, **each coefficient is an integer multiple of 1/8**. This conclusion allows arbitrarily large numerators. The known 45-term formula uses only numerators ±1 and ±2. The separate 42-term result for those four coefficients then implies that a hypothetical 41-term formula on this checkpoint contains an integer numerator of absolute value at least three.

The archive contains 57 histograms, 314 distinct margins and 587,980 rooted triples. The replay checks all these triples from the attached public input. Its scope depends on the earlier search that produced this list. It does not reconstruct that earlier search. The unrestricted real minimum remains between 41 and 45. [Public checkpoint, input hash and provenance](https://github.com/ebyrwa/pequalnp-proofs/blob/8b354ddedc64ed13f0681c332e3e18a9c082edad/notes/data/pfaffian-number/real41-sparse-three-obstruction/README.md) · [Earlier unrestricted lower bound and short-slice classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

## The integer lattice

There are 16 normalized signing columns a on one board, with six entries ±1, first entry one, and an odd number of negative entries. Let u be the vector of ones. Use the rational linear map

    T(x) = (x₀, (x₁−x₀)/2, …, (x₄−x₀)/2, (Σx−4x₀)/4).

Write v(a)=T(a). These columns and 2T(u) are integral. If the coefficients are c, write W=8c. The transformed formula is

    Σ W v(a)⊗v(b)⊗v(d) = (2T(u))⊗(2T(u))⊗(2T(u)).

A minimal support is linearly independent over the rationals. Any dependence would allow one coefficient to be removed. The unique coefficients on that support are rational because its equations are rational. [Signing dictionary and normalization](https://github.com/ebyrwa/pequalnp-proofs/blob/972c45dceb6949cc067f8b495e3016609ca0b518/notes/data/pfaffian-number/odd-coefficient-binary-tensors/README.md)

Suppose some W has a prime p in its denominator. Select all terms F for which the power of p in the reduced denominator is greatest. The largest power is positive. Multiply the whole integer-target identity by that power of p and reduce modulo p. The terms in F give a linear dependence with all coefficients nonzero. The same columns are linearly independent over the rationals.

A set of independent integer columns is primitive if it stays independent modulo every prime. Equivalently, the greatest common divisor of its maximal minors is one. The verifier computes these divisors in the 6×16 signing dictionary. Every independent set of at most five labels is primitive. The only exceptions among six independent labels are the 16 size-six design blocks. Each has divisor two, and every five-label subset is primitive. In particular, independence modulo two implies independence over every field for any subset of this dictionary. This last implication only concerns the one-board dictionary.

## How many times can one label occur?

In a two-board real formula with n raw terms, any label on either board occurs **at most n−11 times**. The 16 design blocks have six labels each. Every label belongs to six blocks, and every distinct pair belongs to exactly two. Fix a label a. The ten blocks that omit a each retain a one-board formula of length at least four. Each occurrence whose label differs from a belongs to four of those ten blocks. At least ten occurrences therefore differ from a.

If exactly ten differed, each cut would retain four terms. Every four-term one-board formula uses three singleton labels and one balanced label. To verify the necessary statement, the program enumerates the 20 four-label supports that meet all 127 signed cuts. They all have this color pattern, and no smaller support meets the cuts. Counting singleton occurrences on the opposite board across the ten cuts gives 30. Counting them by their source terms gives a multiple of four. Thus at least eleven terms differ from a. [Real one- and two-board signing problem of Pant and Singh](https://arxiv.org/abs/2609.22928)

In all 314 supplied margins, the largest single-label count is seven. For every label with at least six occurrences, some signed cut through that label retains at most 16 raw terms. If one pair of labels recurred six times in a three-board formula, cut one of the two boards in this way. The resulting two-board formula would contain the other label at least six times in at most 16 terms. This violates the bound. Thus **no fixed pair of labels occurs six times** on these margins.

## Small two-board dependences

A rationally independent collection of at most seven distinct two-board signing tensors is primitive unless it contains a fixed label paired with an exceptional six-block. Here is a proof that applies to every prime.

Choose a smallest dependent subset modulo p, with n terms and nonzero coefficients. If all terms have the same label on one board, the other labels are independent over the rationals. The one-board minor computation gives the stated exception. Otherwise let r and s be the ranks of the participating labels on the two boards over the field. Writing the relation as B diag(w) Cᵀ=0 shows r+s≤n. On either board the participating labels cannot be independent: independence would split the relation into smaller individual-label groups. Any three distinct labels are independent modulo every prime. Thus both ranks are at least three. As n≤7, one rank is three.

A rank-three set of participating labels contains exactly four distinct labels. It must contain more than three by dependence. Five would have rational rank at most three, since ranks on all subsets of size at most five agree over the rationals and modulo p. The same five labels would then have binary rank at most three. All normalized binary columns are distinct with first coordinate one, so a binary subspace of dimension three contains at most four of them. The four participating labels therefore have a unique circuit, meaning a unique dependence up to scale, and it lifts to the rationals with full support.

Group the original terms by these four labels. Their four weighted opposite-board sums have the form λᵢ z with λᵢ the circuit coefficients. The common vector z is nonzero, by minimality. One group contains just one term, because there are at most seven terms. Hence z is proportional to a single opposite label y. Every group contains at most four terms. Whether y lies in the span of its labels is determined by ranks of at most five labels and carries over to the rationals. Express y on each group over the rationals and use the rational circuit coefficients. This gives a nonzero rational dependence among the original support columns, a contradiction.

It follows that on each board, the source labels of F must be dependent modulo p. Otherwise the relation on F splits into individual-label fibers on the other two boards. Each fiber has at most seven terms. The preceding argument excludes a dependence there because a fixed pair never occurs six times. Each selected source-label subset is therefore also dependent modulo two.

## What the 13- and 14-term cuts force

The ordinary 15 size-six cuts come from covectors with four entries +1 and two entries −1. Such a covector takes value two on u and absolute value four on each retained label. A two-board coefficient after contraction is therefore ±2c for a term occurring alone in its projected position. In a raw 13-term cut, the short-slice classification gives integer quarter-coefficients throughout. Therefore no term of F occurs on that cut.

In a raw 14-term cut, 14 distinct projected positions again have integer quarter-coefficients. If a position repeats, there must be exactly 13 distinct positions because the two-board minimum is 13. Their merged coefficients are fixed quarter-integers. Thus a 14-term cut meets F in either zero or precisely two terms. In the latter case, they have the same two opposite labels. Their labels on the source board must differ because the original support is simple. [Exact 13- and 14-term weights](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/weights.py)

For each margin, enumerate all binary-dependent subsets of source labels missed by 13-term cuts. Require each 14-term cut to meet this subset in zero or two labels. Join every such pair into a component. Each label of a nontrivial component occurs just once in F. All terms of that component lie on one line, with the same opposite labels. The component's source columns must be rationally independent because the original support is independent. Each component has size at most five by the pair repetition bound.

A term cannot belong to nontrivial components on two axes. Its two fixed opposite labels already recur once per member of the first component, whereas a label in a component occurs just once. Thus the component terms on the three axes are disjoint. Their fixed opposite labels must be free labels, outside the components, with enough raw capacity for the whole component. The number of terms in F is shared by all three margins and must include all these disjoint components. These necessary counts reduce 587,980 rooted triples to 282, with 6,359 detailed choices of label subsets.

Every surviving board has a single nontrivial component. Write (t,f) for its number of component labels and free labels. The sorted three-board shapes and their counts follow.

| Three board shapes | Count |
|---|---:|
| (2,2), (2,2), (2,2) | 1 |
| (2,2), (2,2), (3,1) | 40 |
| (2,2), (2,2), (5,1) | 15 |
| (2,2), (3,1), (3,1) | 941 |
| (3,1), (3,1), (3,1) | 5,362 |

## The free-label cube

Each board's component forms one line in F. All other terms on that board use its free labels. Take the quotient by the span of those free labels. Only that line survives in the relation. The weighted sum of its component labels must therefore belong to the free-label span over the field.

Except for six configurations discussed below, the complete local set of component and free labels has a one-dimensional relation space over every field. The verifier finds a primitive basis after deleting a free label. Each nonzero coefficient in the primitive integer relation is ±1, since the determinants of the other independent bases have divisor one as well. A zero coefficient on a component label would already contradict the nonzero residue on that term. Replace the weighted line by its corresponding sum of free labels using this integer relation.

There are one or two free labels per axis. They are independent over every field. After independent sign choices for them on each board, the reduced matrix has point columns and at most three line columns on the free-label cube. Each line column has either one entry or two entries at the endpoints of an edge, of equal sign. Multiply alternating cube rows by −1. Each two-entry column becomes an oriented incidence column of a bipartite graph, up to its overall sign. This matrix, with any point columns, is totally unimodular. The verifier also tests every square minor involving the three possible edge columns of a full binary cube. Point columns reduce a minor by expansion.

Any modular dependence after this reduction gives a rational one. Expanding the three lines by the same integer relations produces a nonzero rational dependence on the original support. This contradicts minimality.

The six exceptional configurations share the histogram (7,3,3,1,4,1,1,21) and margin IDs (290356,289972,289972). One local six-label set has divisor two. Only p=2 can change its rank. The program tries every free pair of anchors for the three component lines and every subset of remaining free points. It checks support simplicity, source-label coverage, raw label capacities and the eight raw color counts. Only two supports meet those conditions in the six configurations combined. Neither gives zero when its signing tensors are summed modulo two. Every nonzero scalar modulo two equals one. This excludes the last possible denominator.

## Replay

The calculation uses Python 3.10 or later and the standard library. It uses the unchanged 25,097-byte public checkpoint input. Its SHA-256 appears in the manifest.

1. Open a terminal in this directory.
2. Run `python3 replay.py`.
3. Check that the last line starts with `PASS`.

The replay produces all local minors, cuts, component lists, reduced-cube checks and exceptional support tests from source. The term bound and the 13- and 14-term coefficient tables are the earlier results cited above.
