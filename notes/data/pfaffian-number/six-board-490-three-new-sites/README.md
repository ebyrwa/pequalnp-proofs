# A shorter six-board formula needs four new sites on every five-board projection

Fix the published 490-term star formula for six independent K₃,₃ permanents over F₃. Delete any one of its six signing labels in every term. The resulting 490 five-board sites are all distinct. **Every formula shorter than 490 terms must use at least four five-board sites outside this set.** This holds separately for each choice of the deleted board and for every symmetry copy of the star. All sixteen projective signing labels are allowed. The unrestricted six-board minimum remains open. [Original edge masks and Lean certificate](https://github.com/ebyrwa/pequalnp-proofs/blob/b6d9e3bcde5a69deae366e72a2ca6a28222a72bb/notes/data/pfaffian-number/six456/README.md)

This proof uses the 490-term construction archived by ebyrwa, based on the project's seven-term star substitution. The verifier rebuilds its ten seven-term blocks and checks all 46,656 matching coefficients. It verifies the cyclic rotations of either triple of boards and the interchange of the two triples. These symmetries act transitively on the six choices of a deleted board, so it suffices to delete the last one.

## The old 490 sites

Group a candidate formula by its first five projective signing labels. Each five-board site t has a six-coordinate final-board coefficient yₜ. Its cost is the minimum number of allowed signed columns summing to yₜ. The cost of zero is zero. Minimizing these costs separately can only shorten a formula.

The matching vectors of the 490 old sites span a space U of rank 485 over F₃. The verifier obtains five independent scalar relations by exact elimination. For each original final-board label, the witness uses 49 sites. Each of the five relations, after dividing out the original term sign, is constant on every such 49-site class. Thus in any formula supported on the old sites, yₜ divided by the old term sign is constant on each class. This follows by subtracting the original assignment and applying the scalar kernel to each of the six output coordinates.

The sum of the minimized costs is consequently a multiple of 49. A value below 490 would be at most 441, below the earlier unrestricted six-board lower bound of 456. Thus arbitrarily changing every coefficient on the original projection cannot shorten the formula. [Six-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/b6d9e3bcde5a69deae366e72a2ca6a28222a72bb/notes/data/pfaffian-number/six456/README.md)

## Up to three new sites

For the 16⁵ possible five-board tuples, evaluate their matching tensors under forty specified linear forms annihilating U. The verifier constructs the forms with a fixed seed and checks their vanishing on all 490 old sites by exact integer arithmetic modulo three. Only the old sites have signature zero. All 1,048,086 remaining signatures are distinct even up to sign. A collision under the full quotient would be visible under these linear forms. The result rules out a dependence modulo U on one or two distinct new sites.

For three new sites we first separate the leading three boards from the trailing two. The 70 leading triples of the old formula span a subspace L of rank 65. Only these 70 leading triple atoms belong to L. The 4,026 other leading atoms have nonzero signatures distinct up to sign modulo L. The verifier checks this using forty more annihilating forms. Every old five-board atom belongs to L tensored with the matching space of the trailing two boards.

Any three distinct trailing pair tensors are linearly independent over F₃. More generally, three distinct normalized projective sign-product tensors cannot have a dependence. If three signed ±1 columns with coefficients absorbed into their signs sum to zero at each matching, then their three values must be equal at each matching. This makes their projective columns equal.

A ternary relation among three new sites modulo U has all three coefficients nonzero. If their trailing pairs are distinct, pass to the quotient by L on the leading side. Independence on the trailing side requires every leading triple to belong to L. If there are just two different trailing pairs, the isolated leading triple must belong to L. The other two must also belong to L, by the absence of proportional nonzero leading signatures. Their leading triples must differ since their trailing pairs agree and the full sites are distinct.

If all trailing pairs agree, either all three leading triples belong to L or all three lie outside L. Indeed, with one or two outside, the nonzero leading signatures could not cancel. When all three are outside they have a signed three-term relation modulo L.

These cases give two finite searches. In the first search all three leading triples lie in L. The C++ verifier tests every signed pair of new five-board sites with these prefixes and looks up the possible third signature. It finds 14,700 candidate triples. In the second search all three leading triples lie outside L. The verifier finds 3,240 candidate triples of leading signatures. It tests all 256 common trailing pairs against the five-board signatures, leaving 22,050 candidates. Projective sign and ordering fix the first coefficient and prevent repeated counting.

The final checker examines all 36,750 candidates on their actual signing columns. Each triple varies on just one axis. Its signed sum equals a single old site up to sign. Every old site occurs 75 times as such a replacement. These are exact coordinate-line identities; no conclusion relies on the random forms being injective on the entire quotient.

Suppose a formula uses exactly three new sites. Their quotient columns have rank at least two, since every pair is independent. If the three are independent, all three final-board coefficients vanish. If they are dependent, their kernel is a line. Coordinatewise application of that line shows that the three final-board vectors are the same vector up to the three signs of the relation. Transfer this one vector to the old site given by the coordinate-line identity. This removes the three new sites while preserving the matching tensor. The transfer costs at most one copy of the vector; the three new sites had cost three copies. The resulting old-only formula cannot be shorter than 490.

## Replay

The calculation requires Python 3, NumPy and a C++20 compiler. Windows replay uses WSL. The verifier reconstructs all source data.

~~~sh
python -B verify.py --work work
~~~
