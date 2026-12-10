# A lower bound that survives perturbations divisible by three

Let u be the vector of six ones. Each signing of K₃,₃ supplies a six-entry matching-sign vector. Absorb its overall sign into the coefficient. This leaves sixteen columns with first entry positive and an odd number of negative entries. A formula on r boards expresses a tensor as a linear combination of products of r such columns.

Let Z₍₃₎ denote the rational numbers whose denominators are prime to three. Let T have entries in Z₍₃₎. Suppose its entrywise reduction modulo three is a nonzero scalar multiple of u⊗ʳ. Even if a formula for T uses arbitrary coefficients in a field of characteristic zero, it needs at least the following numbers of terms.

| Boards | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Terms | 4 | 10 | 28 | 70 | 175 | 438 |

In particular, in any expression for u⊗³ in characteristic zero, at least 28 terms have coefficients outside 3Z₍₃₎. Indeed, removing the terms with coefficients in 3Z₍₃₎ leaves a tensor satisfying the hypothesis. This applies also when retained coefficients have denominators divisible by three, or lie outside the rationals.

## Lifting the zero sets

For each covector over the field of three elements that is nonzero on u, form the set of signing labels on which it is nonzero. There are 96 inclusion-minimal such sets. For **each of the 96**, an integer covector has exactly that set as its support on the signing columns and has coordinate sum prime to three. Enumerating the integer vectors with coordinates between −3 and 3 verifies this. Among those vectors the minimum sum of absolute values is six for the 15 six-label sets, two for the 15 eight-label sets, and eight for the 66 eleven-label sets.

Applying one such integer covector to T preserves the assumed congruence on the remaining boards. It also kills each term outside its support, exactly over the coefficient field. The verifier for the earlier characteristic-three result checks the same nonzero supports. The argument below explains why its integer counting certificate still applies. [Original characteristic-three counts, certificate and contributors](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

On one board any three labels miss a lifted support. Their proposed combination vanishes under that integer covector. The value on T reduces to a nonzero residue.

On two boards use the 15 covectors that have two negative coordinates and four positive coordinates. Each has coordinate sum two. A singleton signing label survives in five of these cuts and a balanced label survives in six. Each contraction needs at least four terms. With k terms, this gives 6k ≥ 15×4, hence k ≥ 10. If k = 10 all labels on either axis are balanced. The four terms in each cut have total multiplicity four. Two different balanced labels occur together in exactly two cuts. Summing the six cuts through a fixed balanced label of multiplicity x gives 24 = 6x + 2(10−x). Each balanced label thus occurs once.

On three boards suppose there are at most 27 terms. Some balanced label on the second axis occurs at most twice. Let R record the first-axis labels of its occurrences. Let x be the complete first-axis multiplicity vector. For every lifted support C the surviving two-board projection needs at least ten terms. When exactly ten survive, that selected balanced label must occur once. Thus the sum of x over C is at least ten, with one more required when the number of entries of R in C differs from one. The verifier checks all eight symmetry classes for R. The 23 leaves of the earlier integer certificate exclude x of sum at most 27.

For each further board the fifteen two-negative-coordinate cuts give at least 15L surviving occurrences when the preceding bound is L. Each term contributes at most six occurrences. The new lower bound is the ceiling of 5L/2.

## Consequence for a 43-term formula

Consider an exact three-board formula of length 43 in characteristic zero. If one axis has thirteen singleton occurrences, each other axis must have at least fifteen.

Contract an axis with the all-ones covector. Divide by six to restore the target. Its singleton columns contribute a factor of ±2/3 and its balanced columns disappear. If the raw contraction has length 13, the two-board minimum forces thirteen distinct projected pairs. Every coefficient is an integer multiple of a quarter, so all thirteen original coefficients lie in 3Z₍₃₎. The opposite axes each have nine singleton occurrences in this projection. [Exact 13-term classification](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

For a 14-term contraction, at least twelve original coefficients lie in 3Z₍₃₎. If a projected pair repeats, merging it leaves the 13-term minimum. Only its two components may fail the claim. On a support of fourteen distinct pairs the quarter-integral coefficients follow by solving the finite list of cut-admissible supports. The included checker verifies all 52 supports, with sixteen feasible full supports. [Earlier complete 14-support enumeration](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

Two 13-singleton axes therefore force 13+13−9 = 17 such terms. A 13-singleton axis and a 14-singleton axis force at least 13+12−9 = 16. A 43-term formula permits at most 43−28 = 15. The same exclusion applies to any shorter formula.

## Replay

Use Python 3.10 or later. The verifier uses the standard library.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check that the last line starts with `PASS`.

To regenerate the fourteen-pair support list, use a C++20 compiler and run `python -B replay.py --regenerate`.
