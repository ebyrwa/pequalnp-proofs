# Four boards require at least 114 signed-determinant products

Four independently weighted copies of K₃,₃ require **at least 114** products of signed determinants over every field of characteristic zero and every field of prime characteristic greater than 378. The constructive 114-term question remains open. The proof uses the existing three-board lower bound of 42 and a stronger restriction on formulas that attain 42. [Characteristic-zero lower bound of 42](https://github.com/ebyrwa/pequalnp-proofs/blob/0f6188958a972c5fde4e4a8cb360008b64fed8d6/notes/data/pfaffian-number/real-three-board-lower-42/README.md) · [Extension to primes greater than 378](https://github.com/ebyrwa/pequalnp-proofs/blob/c056f65da0a7fc0bece161ff9b27a0aaa5f140c5/notes/data/pfaffian-number/three-board-42-primes-above-378/README.md)

## The three-board singleton count

Consider a formula with 42 signed-determinant products for three independently weighted copies of K₃,₃. Each product has three signing labels. A singleton label has one exceptional sign among its six matching coefficients, up to overall sign. Counting a term once for every singleton label it has, the total across the 42 terms is **at least 52**. The result holds in characteristic zero and over every field of prime characteristic p≥5. In particular, some board contains at least eighteen singleton occurrences.

The earlier result gives a lower bound of 48. This note excludes totals of 48, 49, 50 and 51. Thus the bound on the singleton statistic applies even in prime characteristics where an unconditional lower bound of 42 on the number of terms is still open. Existence of a 42-term identity remains open. [Earlier unrestricted bound of 48 singleton occurrences](https://github.com/ebyrwa/pequalnp-proofs/blob/38d9225e65fbb9ff7d554894ec2107c1b94158ec/notes/data/pfaffian-number/all-fields-113-303-811/README.md) · [Unrestricted characteristic-zero lower bound of 42 terms](https://github.com/ebyrwa/pequalnp-proofs/blob/0f6188958a972c5fde4e4a8cb360008b64fed8d6/notes/data/pfaffian-number/real-three-board-lower-42/README.md)

## The color and margin tests

Order the eight singleton/balanced color classes as BBB, BBS, BSB, BSS, SBB, SBS, SSB and SSS. A global histogram records their raw counts. Contract one board with the all-ones covector. Its raw size equals the singleton count on that board. The opposite two boards give a two-board formula with known color counts. At each size 13–15 use the classified signatures. At size 16 use the necessary signatures obtained by testing every one-board margin and both directions of the color projection. For larger sizes use the lower bounds of four opposite singletons on each board and one double-singleton. The three boards can be reordered by their singleton counts. Regenerating all histograms with totals 48, 49, 50 and 51 and applying these requirements leaves 2,799, 3,169, 6,536 and 11,703, respectively. The two-board minimum, as proved by Priyanshu Pant and Ranveer Singh for the real problem and in the preceding field arguments, is 13. [Signed 13- and 14-term classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md) · [Exact 15-term color signatures and weights](https://github.com/ebyrwa/pequalnp-proofs/blob/36c8f58540f87066149be6d1b6d680d94ab5b60f/notes/data/pfaffian-number/fifteen/README.md) · [Pant and Singh](https://arxiv.org/abs/2609.22928)

The margin generator enumerates every normalized one-board margin with at most 21 singleton occurrences and all signed cuts of size at least 13. It yields 1,555,056 margins; label counts above seven remain eligible. In each cut of mass 13–15, test the five binary projections of the four opposite colors. When the histogram has a board with more than 21 singleton occurrences, retain that board without restriction. At totals through 51 at most one board exceeds this limit (two such boards would need at least 22+22+13 occurrences). The other two boards still receive their full tests. Every such histogram is excluded on a board of at most 21 singleton occurrences.

A complete local assignment gives the four opposite color counts at every source label. The sum at each label equals its raw multiplicity. On every signed cut of size at most 16, the four local totals must match an allowed two-board color signature. The replay enumerates the four-color assignments using the previous exact checker. Its hint file gives 4254 questions. Each claimed refusal is re-evaluated; any unfinished search retains its case. The full intersection excludes every histogram of total 49, 50 or 51. At total 48 it leaves a single histogram and a single margin on all three boards:

~~~text
Histogram           20, 2, 2, 2, 2, 2, 2, 10
Singleton totals    16, 16, 16
One-board margin    2, 2, 3, 3, 3, 3, 2, 2, 3, 3, 2, 2, 3, 3, 3, 3
~~~

The margin is stated up to independent matching-coordinate permutations on the three axes. Ten complete color assignments survive on an individual axis.

## Exact weights exclude the remaining ten assignments

Write u for the six-vector of ones and W=8c for an original coefficient c. Orient the singleton labels on the two opposite axes to have positive coordinate sum four. For each source label i, let nᵢ count the terms with these two opposite labels singleton, and let wᵢ be their signed sum of W in this orientation. Contract both opposite boards with the all-ones covector. Since the target has coordinate sum six on each board and balanced columns sum to zero, the result on the source board is

~~~text
Σ wᵢ aᵢ = 18u.
~~~

Take an ordinary design covector having two negative matching coordinates. Its value on u is two and on each retained signing column is ±4. If the cut has 15 raw terms and exactly three double-singletons, the exact 15-term classification forces two singleton counts of four. Both possible support orbits have oriented quarter-weight +3 at each double-singleton. Hence the source aggregate at every retained label with nᵢ>0 equals 3nᵢ times the cut sign.

In four of the ten assignments, two cuts force inconsistent values at one label. Their integer differences have magnitude six or twelve. In each of the other six assignments subtract all forced contributions from 18u. Only two labels with nᵢ>0 remain free. Two matching coordinates agree, up to the same sign, in both free columns. The residual target violates that equality by exactly six. These are contradictions in characteristic zero and every prime characteristic at least five. The verifier finds the witnessing coordinate pair separately for each assignment.

## Why 113 terms cannot suffice on four boards

The sixteen six-label design cuts on a board consist of the all-ones covector and the fifteen covectors with two negative matching coordinates. Each label belongs to six cuts. Each pair of different labels belongs to two. If a formula has k terms and label i occurs xᵢ times, the six cut sizes through i therefore sum to 4xᵢ + 2k. A design cut retains a formula on the remaining boards.

The established four-board lower bound is 113. Suppose k = 113 in a field where three boards require at least 42 terms. Then 4xᵢ + 226 ≥ 6×42 on every axis. All sixteen labels occur at least seven times. Exactly one label occurs eight times. The other fifteen occur seven times. [Previous four-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/38d9225e65fbb9ff7d554894ec2107c1b94158ec/notes/data/pfaffian-number/all-fields-113-303-811/README.md)

Fix an axis. The ten design cuts avoiding its eight-occurrence label each have exactly 42 terms. Each of these ten projected formulas needs at least 52 singleton occurrences across the other three axes. Together they need at least **520**. Every seven-occurrence label on the chosen axis belongs to four of these ten cuts. The eight-occurrence label belongs to none. Each of the other three axes has at most 6×7+1 = 43 singleton occurrences. The ten cuts can therefore supply at most **4×3×43 = 516**. This contradiction proves the lower bound of 114.

On five boards a formula of length 304 would have 4xᵢ + 608 ≥ 6×114, so xᵢ ≥ 19. All sixteen labels must occur exactly 19 times on each axis. Each of the sixteen design cuts must have exactly 114 terms. The previously proved bounds for five through ten boards are respectively 304, 812, 2,166, 5,780, 15,414 and 41,108 in the same fields. [Five- through ten-board proofs](https://github.com/ebyrwa/pequalnp-proofs/blob/96ec201d6cd8fb1aa4a07bb8baac3dc08ccaa2d4/notes/data/pfaffian-number/independent-boards-five304-ten41108/README.md)

## Replay

Use Python 3.10 or later with a C++20 compiler on Linux or WSL. All programs use their standard libraries.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check that the last line starts with `PASS`.

To retain the intermediate files, add `--work PATH`. If the published four-board margin generator has already run, add `--previous PATH` to reuse its margin file. The default replay regenerates the margins from source. The margin generator, one-axis cut search, and exact color assignment algorithm derive from the earlier four-board proof. [Original four-board source and proof](https://github.com/ebyrwa/pequalnp-proofs/blob/37a31a7d97be7752246fe4bc062309a2672be3e3/notes/data/pfaffian-number/field-lower-113-303-811/README.md)
