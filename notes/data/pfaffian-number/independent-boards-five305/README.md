# Five independent boards require at least 305 terms

For the product of the permanents of five independently weighted K₃,₃ boards, every signed-determinant formula has at least **305 terms** over every field of characteristic zero and every field of prime characteristic greater than 216,064. The proof uses three-board singleton bounds at lengths 42, 43, 44 and 46. The same five-board conclusion holds over every field in which those bounds and the four-board lower bound of 114 hold.

A singleton signing has one exceptional sign among its six matching coordinates, up to overall sign. Count one occurrence for each board of a term bearing such a signing. The double-cut argument below gives two incompatible counts for a hypothetical 304-term formula. It would supply exactly 12,312 singleton occurrences on the three uncut boards, while its cuts require at least 12,399. [Earlier five-board lower bound of 304](https://github.com/ebyrwa/pequalnp-proofs/blob/96ec201d6cd8fb1aa4a07bb8baac3dc08ccaa2d4/notes/data/pfaffian-number/independent-boards-five304-ten41108/README.md)

## The design and the input bounds

Orient each signing by making its first matching-coordinate sign positive. The sixteen signing labels are the six-vectors with entries ±1 and an odd number of negative entries. Take sixteen covectors, one all-ones vector and fifteen vectors with −1 at a pair of coordinates and +1 elsewhere. Each covector detects six signing labels. Each label belongs to six blocks and each pair of labels belongs to two. The all-ones block consists of the six singleton labels. Write D for the sixteen-by-sixteen incidence matrix, with blocks as rows. Thus DᵀD=4I+2J, where J is the all-ones matrix.

Contracting a board by one of these covectors yields the same target on the remaining boards up to a nonzero scalar. It retains the original raw terms selected by that block. For two boards the minimum is 13. For three boards use the following lower bounds on the total number of singleton occurrences in an s-term raw formula:

| Number of raw terms s | 42 | 43 | 44 | 46 | 48 or more |
|---|---:|---:|---:|---:|---:|
| Minimum singleton occurrences used here | 52 | 44 | 43 | 41 | 39 |

The last entry follows by making an all-ones cut on each axis. Each resulting two-board formula requires 13 terms. The sharper entries are the project’s three-board singleton and residual-cut results. The four-board minimum is at least 114. The lower bound of 52 singleton occurrences at length 42 holds for primes at least five. The joint characteristic assumption stated above also gives the other three short-list bounds. [Four boards need 114 and a 42-term list needs 52 singleton occurrences](https://github.com/ebyrwa/pequalnp-proofs/blob/c091138743e3f1934131c73cc6bb4cce8e292d5c/notes/data/pfaffian-number/four-board-lower-114-three-board-52-singletons/README.md) � [Three-board lower bound of 42](https://github.com/ebyrwa/pequalnp-proofs/blob/0f6188958a972c5fde4e4a8cb360008b64fed8d6/notes/data/pfaffian-number/real-three-board-lower-42/README.md) · [Three-board length plus singleton occurrences is at least 87](https://github.com/ebyrwa/pequalnp-proofs/blob/64255053ce52972c1b2ff3649bb8d33c1737da36/notes/data/pfaffian-number/three-board-length-plus-singletons-87/README.md) � [Rational residual lower bound of 28](https://github.com/ebyrwa/pequalnp-proofs/blob/ba6f33744f1cf32cda182a6dcdb0fc9c09edf0cd/notes/data/pfaffian-number/rational-residual-ternary-28/README.md)

## Counting tight cuts

Suppose the five-board length is 304. The sixteen cut sizes on any axis sum to 6·304 = 16·114, so each equals 114. The invertible incidence identity then forces all sixteen raw label counts to be 19. Each of the five axes therefore has exactly 114 singleton occurrences.

Fix two axes A and B. Form a 16-by-16 table Z whose entry (a,j) counts terms in the A-block a whose B-label is j. Each row sums to 114. For every row, applying the sixteen B-blocks gives sixteen further cut sizes. Call such a double cut tight if its size is 42. Fix a row of Z and let T be its number of tight cuts. Let h₆ and h₉ count entries equal to six and nine within the row. The exact row calculation gives

    2T ≥ 12 + 3h₆ − 2h₉.

In every column of Z the analogous counts satisfy 3h₆ − 2h₉ ≥ 7. Summing the row inequality and then using the column inequality gives at least 152 tight double cuts.

Equality would force every column to have exactly one size-nine entry. Every row attaining equality has either zero or six such entries. The total would be both sixteen and a multiple of six. Thus at least **153 of the 256 double cuts** are tight.

## Verifying the two inequalities

In a row x of Z, every B-cut has at least 42 terms. Set δ=Dx−42·1. This is a nonnegative integer vector of sum 6·114−16·42 = 12. The design gives Dᵀδ = 4x−24·1. Conversely these equations recover x from δ. All admissible slack vectors can be found by choosing the first eight and last eight entries separately and matching the total and the sixteen coordinate residues modulo four. The verifier finds 2,152 labeled rows. The following are their nine possible triples.

| h₆ | h₉ | T | Number of labeled rows |
|---:|---:|---:|---:|
| 0 | 0 | 6 | 120 |
| 0 | 1 | 10 | 16 |
| 1 | 0 | 10 | 240 |
| 2 | 0 | 11 | 720 |
| 3 | 1 | 13 | 320 |
| 4 | 0 | 12 | 240 |
| 4 | 0 | 13 | 240 |
| 6 | 2 | 14 | 240 |
| 10 | 6 | 15 | 16 |

All row entries are between six and nine. Indeed Dᵀδ gives the lower bound six and the total slack twelve gives the upper bound nine. For a fixed B-label, let m list its joint counts with the individual A-labels. The column of Z is Dm and ∑m=19. Write this column as 6·1+ε. Each ε entry is between zero and three, ∑ε=18, and Dᵀε=4m+2·1. Matching the two halves and reconstructing m gives 5,376 admissible labeled columns.

| h₆ | h₉ | Number of labeled columns |
|---:|---:|---:|
| 3 | 1 | 320 |
| 4 | 0 | 240 |
| 5 | 3 | 960 |
| 6 | 2 | 3,120 |
| 8 | 4 | 720 |
| 10 | 6 | 16 |

## The contradiction

The row enumeration shows that the only possible double-cut lengths are 42, 43, 44, 46, 48, 50 and 54. At each of these lengths s, the three uncut boards need at least 87−s singleton occurrences. At s=42 they need seven more. Summing all 256 requirements gives at least

    256·87 − 36·304 + 7·153 = 12,399.

Each original term belongs to six choices of cut on each of A and B, which explains the factor 36. The three uncut axes each have exactly 114 singleton occurrences. Hence the actual total over all double cuts is

    36·3·114 = 12,312.

These bounds exclude 304 terms.

## Replay

Run `python -B verify.py` with Python 3. The program uses the standard library. It enumerates both lists of integer vectors and checks the counting contradiction. The numerical three- and four-board bounds above are mathematical inputs to this verifier.
