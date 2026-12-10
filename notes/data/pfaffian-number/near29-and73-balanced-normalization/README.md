# Pair multiplicities at lengths 29 and 72, and balanced normalization at length 73

For the product of the permanents of independent K₃,₃ boards over F₃, the following statements count the original nonzero terms, including repetitions.

- In a three-board formula of length 29, a specified pair of projective signing labels on two boards occurs **at most twice**. A board using singletons has exactly two singleton occurrences. They have different singleton labels, have opposite coefficients when oriented as below, and agree on both other boards.
- In a four-board formula of length 72, any specified pair of projective signing labels occurs **at most four times**.
- Every four-board formula of length 73 can be rewritten at exactly the same length using only balanced signings. A raw formula may have a nonzero scalar defect before this rewriting. Any such defect has four sites on one line, with exactly four singleton occurrences on the marked board.

## Terms and earlier results

Write u=(1,1,1,1,1,1), H={v : Σvᵢ=0}, and P for the 6×16 matrix of normalized signing vectors. An overall sign is recorded in the coefficient. A balanced signing has three minus signs. The remaining projective signings can be oriented as sⱼ=u+eⱼ. Then Σsⱼ=1 in F₃. An ordinary cut uses a covector with two entries +1 and four entries −1, up to normalization. Its support on the ten balanced labels is one of fifteen blocks of four. Each balanced label appears in six blocks. Each pair of different labels appears in two.

Three known facts enter the proof. The two-board optimum has ten terms, uses all ten balanced labels on each board, and has simple pair projections. A length-11 formula splits one term of an optimum. Three-board optima have 28 terms and simple projections onto every pair of boards. The four-board length-72 argument also uses the grouped-coefficient theorem at length 72 and the unique completion of nine seven-term fibers. [Two- and three-board classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/b0f4066bf1dfc7211471dc230154a9ace9d96e41/notes/data/pfaffian-number/TernaryStructure.md) · [Length-11 classification and 70-term signed distances](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/previous/near/README.md) · [Length-72 grouped coefficients](https://github.com/ebyrwa/pequalnp-proofs/blob/7a990679ebea85c8fc6cb18e79f1ce640ce1560e/notes/data/pfaffian-number/four-board-72-balanced-groups/README.md) · [Nine-fiber completion](https://github.com/ebyrwa/pequalnp-proofs/blob/19747ef5de56914cde1ddfbfedf870158bda8f78/notes/data/pfaffian-number/nine-seven-term-fibers-rigid/README.md)

## The pair bound at 29

For each possible degree vector x on one board, consider all normalized cuts f with f(u)=1. The raw size is L(f)=Σ_{f(Pₗ)≠0} xₗ. The degree enumerator obtains 536 orbits at length 29 with all cuts of size at least 10. In 491 orbits, cuts of size 10 or 11 together see every used label. In the other 45 they miss just one used label.

Fix a board B. Singleton B-terms cannot be selected by a length-10 or length-11 restriction on another board. Consequently all singleton B-terms have one common pair of other labels. Contract B by coordinate sum. The resulting tensor is zero and the common tail is nonzero, so the signed sum of their scalar coefficients is zero. Their summed B-vector belongs to H. This proves that each grouped B-vector is in H, including those in groups that also have balanced terms.

Replace just the singleton terms in their common fiber by balanced terms of the same total count. This is possible because every vector in H has a shortest balanced expansion equal in length to its unrestricted shortest expansion. The checker verifies this equality on all 243 such vectors. A nonempty expansion can be lengthened one term at a time by replacing a with −a−a. Zero has a two-term or three-term balanced expansion, and a zero singleton sum cannot consist of one singleton vector. The replacement keeps any existing balanced terms.

If some pair of labels already occurs at least three times, it is possible to preserve the existence of such a pair while normalizing. When a marked singleton label is changed, all its occurrences lie at their common pair on the other two boards. That pair still occurs at least three times after the replacement. If a marked label is balanced, its existing occurrences remain. Each step removes singletons from one board and preserves the labels on the other boards. Hence a counterexample would yield an entirely balanced counterexample.

In a balanced counterexample each label in the repeated pair must escape all cuts of size 10 or 11 on its own board. Otherwise the other label would occur at least three times on a two-board slice of one of those sizes. Seven of the 536 degree orbits are balanced and have an escaping label. Its total degree is 4, 5 or 6.

Fix the escaping label on the second board. Across the ten labels on the first board let m count its occurrences. Its total is 4, 5 or 6, and at the escaping label on the first board it has at least three occurrences. The checker lists the 1,995 possibilities across the seven degree orbits. For a block of size n on the first board and resulting second-board label count z, its two-board slice must satisfy 4z+2n≥24 and 4(n−z)≥36. The six second-board blocks through that label select at least four terms each, as do the nine blocks avoiding it. Every potential m violates one of these inequalities.

Finally, singleton terms on B share their pair on the other boards, so there can be at most two of them and their scalar coefficients must be opposite. If their labels were identical, they would cancel to give a 27-term three-board formula, below the minimum 28.

## The pair bound at 72

Fix the pair of boards whose multiplicity is in question. On each of the two other boards use the existing length-72 theorem to replace singleton terms by balanced terms within each fixed tail. The singleton sum within such a tail belongs to H. The previous padding argument preserves the length at every tail. Thus every occurrence of the specified pair is preserved, including when one of its labels is a singleton.

There are five balanced degree orbits on either of the two other boards. For four of these orbits the following test already excludes five occurrences of the pair. Allocate five terms across the ten labels of that other board. A size-28 block may select at most one, by simplicity of three-board optima. A size-29 block may select at most two, by the result above. Every allocation fails at least one cut.

The remaining degree orbit has a marked label of degree 9 and nine labels of degree 7. Only the case where both other boards have this orbit remains. By the earlier nine-fiber theorem, each marked board has a unique 70-term completion of the 63 terms off its marked label. Each completion differs on at most 9+7 positions from the reduced 72-term coefficient list. Two different optima differ on at least 84 positions. The two completions must therefore be the same optimum. Outside the intersection of the two marked fibers, the raw terms of the given formula agree exactly with this optimum. The optimum has at most one term in that intersection by pair simplicity. The 72-term formula has at most three there, and the original pair in question occurs at most once outside. This proves the bound four.

## The four-site exception at 73

Fix a marked board B. The scalar defect D is the array on its three other projective labels obtained by taking the coordinate sum of each grouped B-vector. Its actual matching tensor is zero. A nonzero entry requires at least one raw singleton B-term. When D is zero, all singleton terms can be replaced by balanced ones within their original tails at the same length.

For any other board A, let I contain the used labels missed by every size-28 cut. All singleton B-terms are supported on I in that coordinate. Every size-29 cut on A sends B to a three-board formula with zero scalar defect, by the result above. Therefore every A-line of D lies in the right kernel K of the rows (fP)|I for cuts of size 29. Consequently D lies in the tensor product of the three codes K. This follows by extending a basis of each code to a basis of the ambient space.

The checker obtains 72 possible raw degree orbits at length 73. In 64 the code is zero. In six it is generated by a coordinate vector, whose actual signing is nonzero. In the remaining two it is generated by a word on all four labels of I, and this word evaluates to zero. No degree vector has more than 13 singleton occurrences.

If D is nonzero, it is a nonzero multiple of the product of three generators. At least one of them is a four-site word, since D evaluates to zero. At most one is a four-site word since two would require at least 16 singleton occurrences. Thus there is a single varying board with four sites. All raw singleton terms on B use those four labels on the varying board. Each of the four labels is hit by some size-29 cut that also hits a second one. All four carry a singleton term. If any of the labels carried two, that cut would select at least three singleton occurrences on B. The length-29 result excludes this. There are therefore exactly four singleton occurrences in total.

At most four singleton label types then occur on B. Pick two unused matching positions and choose v with minus signs at just those two positions. Replace every sⱼ by v+eⱼ, a balanced signing. The tensor change is (v−u) times the evaluated signed sum of singleton tails, which is zero by coordinate-sum contraction. This leaves all other boards unchanged. Applying the construction successively to each board gives an all-balanced expression of exactly 73 terms. The theorem classifies the shape of a possible nonzero defect. It does not assert that every defect shape is attained.

## Replay

Python 3, NumPy and a C++20 compiler are required. The checker uses WSL on Windows.

~~~sh
python verify.py --work work
~~~

The checker generates the degree vectors from the project's block parity inversion. It uses no stored tables or solvers.
