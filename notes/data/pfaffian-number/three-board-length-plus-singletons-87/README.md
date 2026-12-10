# Singleton counts at lengths 43 through 46

For three independently weighted copies of K₃,₃, let n be the number of signed-determinant products in a formula. Let S count singleton signing labels across its three axes, with multiplicity. For n from 43 through 46, **n + S ≥ 87**. The bound holds over any field of characteristic zero and any field of prime characteristic greater than 216,064.

| Terms n | 43 | 44 | 45 | 46 |
|---|---:|---:|---:|---:|
| Minimum required singleton occurrences S | 44 | 43 | 42 | 41 |

The proof classifies the simple two-board supports of size fifteen that admit a solution with every coefficient nonzero. There are **412 support orbits** under independent matching-coordinate permutations and exchange of the two boards. In 410 orbits the coefficients are unique and quarter-integral. The other two orbits each have a one-parameter family. Four coefficients vary, and the eleven fixed coefficients are quarter-integral. The largest absolute fixed coefficient over all 412 orbits is 3/4.

## Classification on two boards

Use the six matching coordinates on each board. The target vector u has six entries equal to one. Each normalized signing label has first entry positive and an odd number of minus signs. A singleton has one exceptional sign, up to overall orientation. A balanced label has three signs of each kind. The earlier fifteen-term proof classified all seventeen color signatures. It also gave coefficients for several signatures. The present search uses its margin and cut enumeration and checks every signature through the final linear equations. [Earlier fifteen-term classification and verifier](https://github.com/ebyrwa/pequalnp-proofs/blob/36c8f58540f87066149be6d1b6d680d94ab5b60f/notes/data/pfaffian-number/fifteen/README.md)

A simple support consists of fifteen distinct pairs of labels. To enumerate it, choose the raw margin on each board and the split between the two colors of the opposite label. The four-term cut tests restrict the possible pairs. Independent permutations of the six matching coordinates, followed by board exchange when applicable, give a canonical form. The search tests 45,014 margin pairs and 1,682,024 splits. The necessary cut tests leave 16,939 labeled graphs.

The augmented matching matrix has 36 rows and sixteen columns, including the target. If its rank is sixteen modulo 101, it also has rank sixteen over the rationals and the proposed support is impossible. All other graphs go to the exact check. The 3,459 distinct canonical candidates include 3,047 supports that force at least one coefficient to be zero. Exact row reduction finds 410 with a unique full-support formula and two with a one-parameter family. A parameter value outside the finite set of zeros gives a full-support formula in characteristic zero. In either family, exactly two of the variable positions have two singleton labels. The other two variable positions each have one singleton label. The verifier records which axis carries it.

## Removing forced coefficients

Every exact three-board expression needs at least 28 terms whose coefficients are outside 3Z₍₃₎, where Z₍₃₎ consists of rationals with denominator prime to three. This bound also applies when the other coefficients are irrational. It follows from 96 integer covectors lifting the minimal ternary cut supports and the earlier 23-leaf integer obstruction to 27 terms. [Perturbation theorem and standalone certificate](https://github.com/ebyrwa/pequalnp-proofs/blob/ba6f33744f1cf32cda182a6dcdb0fc9c09edf0cd/notes/data/pfaffian-number/rational-residual-ternary-28/README.md)

Contract one axis with the all-ones covector, then divide by six to restore the target on the other two axes. This multiplies the coefficient of each surviving term by ±2/3. Thus a fixed quarter-integer on a normalized two-board contraction gives an original coefficient in 3Z₍₃₎. Write W = 8c for the original coefficient in eighth units. At every such fixed position W is a multiple of three with absolute value at most nine.

At raw contraction size thirteen the unique optimal two-board support fixes all thirteen coefficients. At fourteen distinct positions every feasible full support fixes all fourteen. Our source uses the published four color signatures at fourteen as a conservative list. A repeated pair can split one coefficient of a thirteen-term formula between two raw positions of the same color. Both raw positions may then be exceptional. [Thirteen-term optimum and fourteen-term cut enumeration](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md) · [Exact fourteen-term coefficients](https://github.com/ebyrwa/pequalnp-proofs/blob/ba6f33744f1cf32cda182a6dcdb0fc9c09edf0cd/notes/data/pfaffian-number/rational-residual-ternary-28/README.md)

At fifteen distinct positions use the classification above. For a repeated pair, combine the coefficients at each position. The reduced support has thirteen or fourteen nonzero positions. Starting from a fourteen-position support, a single repeated position leaves at most two exceptions in its color. Starting from a thirteen-position support, two extra slots leave at most two exceptions per extra slot, in the color of that slot. This also covers three terms at the same position and a new pair that cancels. The thirteen-position support has every color.

For each raw histogram on three axes count terms in the eight classes BBB through SSS. A single all-ones contraction with at most fifteen terms limits the number of exceptions in each of its four affected classes. For each possible set of three local types, retain at most the smallest applicable exception count in each global class. Every term outside the retained sets can be removed because at least one local classification fixes its coefficient.

Each axis population is at least thirteen. Each pair contains at least four terms with two singleton labels, by two all-ones contractions and the one-board lower bound. At least one term has three singleton labels. For populations of size thirteen through fifteen use the previously classified full signatures to generate the global histograms. The program tests every histogram with n + S below 87. In each, fewer than 28 terms can remain after the forced removals.

## Large-prime extension

A nonzero d-by-d minor of a sign matrix is divisible by 2ᵈ⁻¹. Subtract its first row from every other row to see this. Hadamard's inequality gives the absolute upper bound dᵈ⁄². For d ≤ 16 the odd part is therefore at most 131,072. Over every larger prime all ranks in the two-board matching equations agree with their rational ranks, including the augmented ranks. The fixed coefficients in each family reduce from the rationals. The color and support classifications used for exclusions therefore remain valid in the stated range.

In such a field, remove only terms with a forced coefficient W = 8c equal to the residue of an integer divisible by three with absolute value at most nine. Construct the integer residual by subtracting these integer multiples of atom tensors from 8u⊗³. Its reduction modulo three is 2u⊗³. A support of at most 27 remaining atoms misses some product of three integer unit cuts by the combinatorial perturbation proof. Each unit cut has sum of absolute values at most eight. The residual value at the missed product is a nonzero integer modulo three. Its absolute value is at most (8 + 46×9)×8³ = 216,064. It cannot vanish in a field of prime characteristic above that bound, whereas every remaining atom vanishes there. This proves the claimed extension.

## Replay

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. The verifier uses their standard libraries.

1. Open a terminal in this directory.
2. Run `python3 -B replay.py`.
3. Check that the last line starts with `PASS`.

Use `--work PATH` to retain the complete support enumeration. Use `--previous PATH` to read an existing complete output of the included enumerator.
