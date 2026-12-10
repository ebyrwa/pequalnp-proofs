# Four, five, and six independent boards in every characteristic outside two and three

The lower bounds **113, 303, and 811** hold for four, five, and six independently weighted copies of `K₃,₃` over every field of characteristic other than two or three. Every 42-term three-board formula over these fields also has at least **48 singleton occurrences**, summed across its three boards.

The earlier four-board proof reduces a possible length of 112 to a raw 42-term three-board slice with at most 47 singleton occurrences. Its field-independent count tests leave two histograms. Their singleton counts on the three boards are respectively (13,13,13) and (14,14,14). This addendum excludes both in all the stated characteristics. The earlier integer arguments for five and six boards then apply directly. [Field-independent starting bounds](https://github.com/ebyrwa/pequalnp-proofs/tree/10df56d005a59b5f84735a944c3897fa77649b4d/notes/data/pfaffian-number/field-four112-five302)

## From raw terms to integer weights on singleton terms

The 42 triples of signing labels in either histogram are distinct, and their coefficients are nonzero. Otherwise a shorter formula would have at most fourteen singleton terms on each axis. Every formula of length 41 has at least 22 on each axis, and length below 41 is already excluded.

Orient each singleton column so its coordinate sum is four. For a term with coefficient `c`, put `W=8c/3`. After contracting a singleton source axis by its coordinate sum and normalizing the target, four times the projected coefficient is `W`. These values are called quarter-weights in the two-board classifications.

In the 13,13,13 histogram, the eight all-singleton terms have seven oriented weights one and one weight two. Every other singleton-bearing term has absolute weight one. The 13-term two-board support is unique up to independent coordinate permutations and exchange of boards.

In the 14,14,14 histogram, the nine all-singleton terms all have oriented weight one. Here are the details in small characteristic. A term with a unique projected position in any of its singleton contractions has weight one or two if its other labels are singletons. At most one unique position on each source axis has weight two. Hence at most three fixed terms can have weight two. A term without such a fixed position must belong to the duplicated pair on all three axes. It has three distinct partners, one per axis. All three partners are fixed, since each axis has at most one duplicated pair. There is at most one term without a fixed position. Subtracting a partner's weight from their combined weight gives minus one, zero, or one. Zero is impossible.

The nine weights sum to nine in the field, as seen by any of the singleton contractions. If `h` are two and `d` are minus one, then `h−2d=0` in the field. This integer belongs to the interval from −2 through 3, so it is zero over the integers in each characteristic under consideration. A negative term would require three distinct weight-two partners. That contradicts `h=2d`. All nine weights therefore equal one. The other twelve singleton-bearing terms have absolute weight one. If a projected pair repeats, it consists of two all-singleton terms, since merging it reduces the count of double-singleton entries from nine to eight. It splits the unique heavy term of the 13-term optimum.

There are fifteen possible raw singleton contractions in this second histogram, up to the same symmetries. Fourteen are simple 14-term supports. One splits the heavy position of the 13-term formula. The replay recomputes the rational weights of the 53 candidate 13- and 14-term supports. Its elimination pivots and inconsistency witnesses involve only primes two and three. The supports themselves come from the earlier classification. Pant and Singh proved the real two-board minimum of 13. [13- and 14-term classification](https://github.com/ebyrwa/pequalnp-proofs/tree/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone) · [Pant and Singh](https://arxiv.org/abs/2609.22928)

## Compare two different contractions on the same axis

Take an ordinary design cut, the covector having two minus signs and four plus signs. Each such cut sees two singleton labels and four balanced labels. On both singleton labels the covector has value four, and its target value is two. Consequently a term with a singleton source and weight `W` has projected quarter-weight `3W` on an ordinary cut which selects it.

Each singleton label on a given board occurs in at most two all-singleton terms. This follows from the row and column degrees in the sixteen possible raw singleton contractions above, taking the singleton contraction on a different board. The checker verifies all these degrees. Exactly one term with a balanced source has singleton labels on both other axes. Therefore an ordinary design cut can retain at most five terms singleton on both other axes.

For an ordinary cut of mass 15, the 15-term classification now forces exactly three double-singleton entries. Its two board singleton counts are four and four. Its support is simple and belongs to one of two orbits, with uniquely determined coefficients. The replay solves both support systems and includes both orders of the two boards. [Complete 15-term classification and original enumeration](https://github.com/ebyrwa/pequalnp-proofs/tree/602e9ecc8a74d0913598a7849d44a57cf181521a/notes/data/pfaffian-number/fifteen)

Fix a source margin from the previous count tests. There is one such margin for the first histogram and four for the second. Fix a raw singleton contraction on this source. Assign each of its thirteen or fourteen projected positions to the corresponding source singleton label. The six label classes must be disjoint and have the specified sizes. These assignments represent actual terms before projection, so two split positions remain separate.

For each ordinary 15-term cut, the two selected source label classes must fit inside some rotated 15-term template. Each of their projected positions must occur there with quarter-weight `3W`. They cannot use the same template position twice. The template uses independent permutations of the six matching coordinates on each opposite board, and both orders of the boards. The verifier tries all permutations and computes every allowed subset. It then exhausts the disjoint partitions of the raw singleton contraction across its six source labels. Independent templates are permitted on different cuts, which only weakens the test.

Every mask comparison is an equality of integer weights of absolute difference at most nine. The verifier tests characteristic five, characteristic seven, and integral equality. Checking modulo eleven gives precisely integral equality within this range. Thus the last test covers characteristic zero and every prime characteristic above seven. For each of the three tests, all 61 source-margin and singleton-contraction cases fail.

## The unrestricted 42-term statistic

The prior 583-histogram enumeration uses only the number of singleton occurrences, the 42-term length and the two-board cut data, apart from one multiplicity cap. The cap of seven came from a possible parent four-board formula. Removing that line and rerunning all 1,555,056 one-axis margins gives byte-identical output, with SHA-256 `b717e41e15cb997e49c7fc007318fe9f1af0a17e4b86c55626cccc9394953adf`. Therefore the same classification and exclusion apply directly to every three-board formula of length 42.

## Replay

The checker requires Python 3.10 or later and a C++20 compiler on Linux or WSL.

1. Open a shell in this directory.
2. Run the following command.

```sh
python3 -B replay.py --work ./replay-output
```

The checker reports 61 failed cases for each modulus. The last line states the field-independent bounds. To compare the five source margins with a previous full replay, add `--previous-output PATH`.

The optional 42-term check needs the source and output directories from the preceding 113-bound replay. Run the following command with those two directories.

```sh
python3 -B general.py PREVIOUS_SOURCE PREVIOUS_OUTPUT --work ./uncapped-output
```
