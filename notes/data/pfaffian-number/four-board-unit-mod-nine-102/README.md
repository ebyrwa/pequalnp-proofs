# Four independent unit boards need at least 102 terms modulo nine

Over ℤ/3ᵗ for every t≥2, a formula for the product of four independently weighted K₃,₃ permanents needs **at least 102 products of signed determinants**. The same lower bound holds for a scalar target r over any commutative ring R with 3r outside 9R. The new three-board input is a count of singleton occurrences. Any raw unit formula of length 38 on three boards has at least **51** such occurrences. The three-board minimum is already known to be at least 38. [Three-board lower bound and the unique two-board optimum](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md)

## Singleton requirements for two-board projections

Use the sixteen projective signing labels in the six matching coordinates. A singleton signing has one exceptional sign up to overall orientation. A balanced signing has three signs of each kind. Write u for the matching vector of six ones. A class-0 covector has f·u invertible modulo nine. A class-1 covector has f·u equal to three or six. Restricting a formula retains labels whose pairing with f is nonzero modulo nine.

On either axis of a two-board unit formula, a restriction of length 13 needs nine singleton occurrences by the earlier exact classification. A raw length-14 restriction needs at least six, as verified below. At all lengths it needs at least four. In fact an all-ones cut selects the singleton signings and leaves a one-board target of additive order three, which needs at least four terms. [Two-board minimum and one-board cut requirements](https://github.com/ebyrwa/pequalnp-proofs/blob/f935288be626bc5844260dfb95b1bb564635d998/notes/data/pfaffian-number/two-board-unit-mod-nine-exact-thirteen/README.md)

For length 14, apply the published axial enumeration at the new total. All sixteen standard design cuts need at least four terms. The ten cuts missing a label i see every other label four times, so its degree xᵢ satisfies 4(14−xᵢ)≥40, hence xᵢ≤4. The verifier enumerates the bounded integer vectors of total 14 and checks every minimal detecting set. There are 85,096 qualifying labeled vectors in 293 matching-permutation orbits.

For each representative and label i, let zᵢ count occurrences carrying a singleton on the other board. Test all integers 0≤zᵢ≤xᵢ. For each minimal detecting set, the counts of opposite singleton and balanced occurrences must pass the one-board support test for its target class. This gives 4,435 assignments and 148 triples recording the total singleton count on each axis and the count shared by both. Enforcing the necessary transpose condition leaves 66 triples. All have at least six singleton occurrences on each axis. These tests allow repeated and zero-effective terms.

## The 38-term singleton count

For a three-board formula of length 38, every class-0 restriction needs at least thirteen terms and every class-1 restriction needs at least ten. The earlier exact axial generator works for this total too. On the fifteen ordinary design cuts, the floor is thirteen. On the all-ones cut it is ten. Subtract these floors from the sixteen cut totals. Their excesses are nonnegative integers adding to 6·38−205=23. Since the incidence matrix D satisfies DᵀD=4I+2J, the excesses determine all sixteen label multiplicities. Matching the sums and residues of the two halves of the excess vector, then checking the 96 class-0 and 127 class-1 tests, gives 547,780 labeled vectors in 1,401 matching-permutation orbits. The supplied generator recomputes them directly from the cuts.

Fix one such vector x. For each class-0 cut B, let n be its raw size. A singleton on a chosen opposite axis must occur at least nine, six or four times in the cut according as n=13, n=14 or n≥15. Choose nonnegative weights for these three size classes. For each input label i compute the sum of the weights of cuts through i. Repeat this number xᵢ times. If the opposite axis has s singleton occurrences, the sum of the s largest numbers bounds their total weighted visits from above. It must cover the sum of the weighted cut requirements.

The verifier uses each weight triple (1,0,0), (0,1,0), (1,1,0), (2,1,0), (1,2,0), (3,2,1), (1,1,1) and (3,1,0). It applies them both to all minimal class-0 cuts and to those with at most six labels. Each gives a necessary integer lower bound on s. For each source singleton total a, take the smallest bound over eligible source margins, and call it m(a). If three axes have singleton totals a≤b≤c, then m(a)≤b, m(b)≤a and m(c)≤a. The least a+b+c satisfying these necessary conditions is 51. The verifier prints every pair (a,m(a)).

## Counting the four-board restrictions

Suppose the unit target has a formula with at most 101 terms modulo nine. Pad the raw list to length 101 for the count. For an axis A let Sₐ be its number of singleton occurrences. Use the fifteen ordinary covectors with a pair of negative coordinates. Their target value is two, a unit. Each balanced label occurs in six of these cuts and each singleton in five. Their total raw size is therefore 606−Sₐ.

Each cut needs at least 38 terms. If t cuts have size exactly 38, the other 15−t have at least 39. Thus 606−Sₐ≥15·39−t, or t≥Sₐ−21. A cut of size 38 needs at least 51 singleton occurrences on its three remaining axes. Every cut, whatever its length, needs at least 30. Indeed an all-ones cut on each of its three axes leaves a two-board target of additive order three, which needs at least ten terms. This last bound follows from the fifteen ordinary cuts, each requiring four one-board terms and each term counted at most six times. Padding cannot invalidate the bounds. A size-38 cut cannot contain a dummy or zero-effective term since the three-board minimum is at least 38.

The fifteen cuts on A consequently require at least

    15·30 + (51−30)t ≥ 450+21(Sₐ−21) = 9+21Sₐ

singleton occurrences on the three uncut axes. Sum this requirement over the four choices of A. Each original singleton occurrence is on an uncut axis for three choices of A and is counted by at most six cuts on each. If S is the total singleton count on all boards, the available count is at most 18S and the required count is at least 36+21S. This contradiction excludes length 101.

Reduction gives the result at all higher powers of three. The general-ring statement follows from the fixed-support diagonal argument in the earlier three-board proof. In R/9R the image of r has order nine and is outside 3(R/9R). If a matching matrix with integer entries realizes the scalar target on a fixed support, its diagonal equations over ℤ/9 then realize the unit target on that same support. [Fixed-support transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/49f86c79e9a68f9c5b994f9bb411a622845510d9/notes/data/pfaffian-number/two-board-mod-nine-unique-three-board-38/README.md)

## Replay

Run `python3 -B verify.py` with Python 3 and a C++20 compiler named `g++`. The replay uses standard libraries and two bounded enumeration workers. It includes the axial and colored-margin generators from the preceding modulo-nine certificate, with the colored calculation set to length fourteen.
