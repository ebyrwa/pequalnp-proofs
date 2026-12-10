# Equality at the ternary two-board lower bound

On seven independently weighted K₃,₃ boards over F₃, a formula with exactly **1,142 terms** must have an all-balanced representative. Every board of that representative has the same one of these two sorted degree profiles:

- Four labels occur 113 times and six occur 115 times.
- Two labels occur 113 times, four occur 114 times and four occur 115 times.

The condition applies to every representative with the fewest singleton occurrences. Once the labels of two boards are independently put in their canonical order, there are only **720** possible integer tables in the first class and **16** in the second. These tables are necessary conditions. The existence of a formula of length 1,142 remains open.

There is an infinite family of the same equality conditions. Suppose the ternary minimum on m boards is at least Q=16u+6 for an integer u≥0. The ordinary design gives a lower bound q=40u+16 on m+1 boards, and the two-step improvement gives K=100u+42 on m+2 boards. At length K all boards have the same one of the two profiles above, with 10(u−11) added to every displayed balanced degree. The pair tables must be obtained by adding u−11 to each balanced-by-balanced entry of one of the indicated tables. At small u any negative entries exclude that table. In particular the theorem describes equality at 7,142 terms on nine boards and at 44,642 on eleven. [Two-step count and earlier bounds](https://github.com/ebyrwa/pequalnp-proofs/blob/6877c38a2ab5327896f8b7d62196945ac39b1d5f/notes/data/pfaffian-number/ternary-seven1142-two-step/README.md)

## Axial degrees

Take a length-K representative with as few singleton occurrences as possible. Orient the six singleton labels as u₀+eⱼ, where u₀ is the six-entry all-ones vector. The coordinate sum on the marked board sends every oriented singleton to one, every balanced label to zero, and the target to zero. The signed sum of the singleton tails is therefore zero. If at most four distinct singleton labels occur, put minus signs at two unused matching positions of u₀ to obtain v. Each used singleton can be replaced by the balanced signing v+eⱼ. The total change is v−u₀ times the same zero tail sum. Hence a mixed board has at least five distinct singleton labels. [Singleton normalization](https://github.com/ebyrwa/pequalnp-proofs/blob/939c10a0238ccdab2c7ae2f87a64a5db5f1da229/notes/data/pfaffian-number/five182-two-mixed-uniform-margins/README.md)

Use the fifteen ordinary cuts indexed by matching-position pairs. Each hits four balanced and two singleton labels. The cut sizes have the form q+eₐ. Their excesses eₐ are nonnegative and sum to 12−s, where s counts singleton occurrences. For a balanced degree xᵢ the six cuts through i have size sum 4xᵢ+2K. It follows that

    10u+3 ≤ xᵢ ≤ 10u+6.

On a projected board of raw length n=q+eₐ, any balanced label of degree z has

    ceil((6Q−2n)/4) ≤ z ≤ n−ceil(9Q/4).

The lower bound sums the six cuts through the label. For the upper bound, the other nine cuts have total size at least 9Q and all fifteen total at most 6n. These inequalities apply to the raw counts before combining terms.

## Reduction to one fixed size

For a pair table M of two boards, write d for the total of a balanced-labeled column. On a first-axis block a the sum of that column is at least 4u+1−floor(eₐ/2), by the preceding lower bound. Sum over the six blocks containing a fixed balanced first label i. This gives

    4Mᵢⱼ + 2d ≥ 24u+6 − (Σₐ eₐ)/2 ≥ 24u.

As d≤10u+6, every balanced-by-balanced entry is at least u−3. Add 11−u to each balanced-by-balanced cell, leaving every other cell fixed. The result is nonnegative: if u>11 the changed cells are at least eight. Each balanced row or column gains 10(11−u). A one-cut projected size gains 40(11−u), a two-cut projected size gains 16(11−u), and each balanced column's one-cut mass gains 4(11−u). The grand total gains 100(11−u). Thus the same necessary inequalities and singleton conditions all hold at u=11. This shifts a table of counts, with no assumption that the shifted table is realized by a signing formula.

## The finite check at u=11

The verifier constructs the sixteen projective signing columns. For a 16-vector x of degrees, let s be its singleton total. If the ordinary block sizes are rₐ and the grand total is K, then

    4xᵢ = Σₐ₋through₋ᵢ rₐ − 2K + s·1{i is singleton}.

This follows by adjoining the special six-singleton block: in the resulting design each label is in six blocks and each pair is in two. For a balanced label its ordinary membership bit for an edge ab is 1+bₐ+b_b modulo two for appropriate bits b. For a singleton label its membership is the parity of whether a or b is its exceptional matching index. Hence the excess parities over all terms have the form c+bₐ+b_b. The verifier permutes the indices so that at most the first three bits are set, using complementation if needed. For each resulting parity vector it distributes all remaining excess in even units and reconstructs x from the inverse identity. There are 18 degree orbits and eight after singleton normalization.

Fix independently an orbit representative for each axis. For a balanced column of a given degree d, enumerate its fifteen cut totals inside the projected degree bounds. Their sum gives its singleton count as 6d minus that sum. Use the inverse identity to recover its 16 entries. Keep the nonnegative integral vectors obeying the opposite axis's capacities. For a singleton column simply enumerate every nonnegative vector of its small degree within those capacities. Apply these tests in both directions.

The last search keeps a row option only if every entry is possible in its column, and conversely. It branches on the smallest undecided list. At a complete table it requires every pair of ordinary cuts to contain at least 182 terms. Exactly two of the 36 unordered orbit pairs pass, and both use the same orbit on each axis. A finite list with pairwise compatibility on every pair must therefore use the same orbit everywhere.

## Replay

Use Python 3.10 or later and a C++17 compiler. The replay builds its two programs in a temporary directory. Run the full count with:

    python3 verify.py --all-tables

The shorter command `python3 verify.py` stops at the first table for each successful pair. It still exhausts every rejected pair.
