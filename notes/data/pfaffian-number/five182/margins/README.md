# Marginal reduction at length 181 in characteristic three

Suppose five independent boards have a formula with 181 nonzero terms. Each axis then uses just the ten balanced signings. One distinguished signing occurs 19 times and each other signing occurs 18 times. Number the distinguished signing zero independently on each axis. The nine design blocks avoiding zero each give a raw four-board slice of 72 terms. On each of the other four axes that slice has four counts of six and six counts of eight. Five possible two-axis tables remain, up to the local symmetries described below.

## Replay

The sibling directory [previous](../previous/README.md) supplies the degree enumeration, the signed-overlap calculation, and the classification of four-board length-71 expressions. Use Python 3.10 or later with a C++20 compiler. From the package root run

~~~sh
python3 margins/replay.py --work-dir checked/margins
~~~

To reuse a completed run of the previous five-board replay, supply its work directory. That directory must contain its generated near/near_ternary executable and near/signed-overlap.txt.

~~~sh
python3 margins/replay.py --prior-work checked/previous --work-dir checked/margins
~~~

The program writes the five representatives to pair-tables.json in its work directory. The outer array enumerates the five pair types. Each type is an array of ten rows of ten counts. The complete list of 128 pair candidates is written to pair-enumeration.txt.

## At least four axes have type N

A normalized contraction of one axis preserves the target on the other four. Thus it selects at least 70 raw terms. The [previous signed-overlap test](../previous/README.md) also applies to length 181. It compares every pair of raw length-70 or length-71 restrictions with the complete signed-overlap histogram of length-70 optima, permitting the repeated signing in a length-71 restriction. It rejects an axis with exactly one singleton occurrence by contracting with the all-ones covector. The programs give 25,967 possible normalized axis margins before this test and 116 after it. Exactly one of the 116 uses only balanced signings. Call it N. Its ten positive entries are nine 18s and one 19. Every other candidate has at least five singleton occurrences.

For each surviving axis margin X mark the labels outside every length-70 or length-71 cut. Every singleton occurrence on a different axis Y must lie over one of those marked labels. All terms of all such cuts have balanced labels on the other axes, by the length-70 optimum classification and the length-71 splitting theorem. If the marked labels have too little total multiplicity, the two axis margins cannot coexist. If there is exactly one marked label with multiplicity equal to the number of Y-singletons, its fiber consists of precisely those occurrences. Within a small cut on Y, the count of that label on X must then equal the selected Y-singleton count. A balanced label on X occurs seven times in a length-70 optimum and seven or eight times in a raw length-71 expression. Any singleton label occurs zero times. The replay tests both ordered directions.

Only one pair of non-N margins passes these two tests, consisting of the same exceptional type on both axes. In each exceptional margin the six singleton labels occur three times each. The only marked label is balanced and has multiplicity 19. The 18 singleton terms on the first axis must lie above the distinguished label on the second. That fiber contains just one further term. Each of nine tight length-70 cuts on the first axis selects six of its singleton terms and must see seven copies of the second axis's distinguished label. Thus the remaining term must be selected by all nine cuts. Their label-support intersection is empty. This excludes the exceptional pair.

## A pair of N axes forces the fifth axis to have type N

On two type-N axes the joint multiplicity table has row and column sums 19 at signing zero and 18 elsewhere. A block containing zero cuts 73 terms. Any other block cuts 72. A four-board slice contracts again to at least 28 terms. The previous degree enumeration therefore gives five all-balanced normalized marginal vectors at 72, and eleven at 73. Their labeled orbits have sizes 175 and 1,360 in total. The table must realize a vector from the appropriate list for every row block and every column block.

The C++ search takes each nonnegative row of the required sum. It keeps a row when each of its block sums is a possible coordinate in the appropriate list. This gives 742 ordinary row choices and 1,678 distinguished row choices. During enumeration it checks column sums, prefixes of permitted columns, and prefixes of permitted block sums. A completed row block must have an allowed full margin. For an incomplete row block avoiding zero, the partial margin must be componentwise at most some full allowed margin, since later entries are nonnegative. The program removes symmetries of the column labels only when they fix every preceding row. It canonicalizes completed tables under the independent 72-element signing stabilizers of label zero on either axis and transposition. There are 7,445 completions and 128 pair types.

For each pair type, every occupied cell apart from (0,0) belongs to a rectangle consisting of a row block and a column block with exactly 28 raw terms. Such a rectangle gives a three-board minimum expression, so all its remaining labels are balanced. In each of the 128 pair tables the (0,0) count is at most four. Since four axes already have type N, use a pair of these axes distinct from any axis in question. Its possible singleton terms would all have to be above (0,0), yet every non-N axis needs at least five of them. Thus all five axes have type N.

## Four neighboring marginals force the nine all-even profiles

Fix an axis A and one of its nine blocks avoiding zero. A neighboring axis B has a ten-entry margin x on the resulting 72 terms. For each block on B cutting exactly 28 terms, take its binary incidence vector. Mark B as *covered* if their binary span contains the support vector of x. A representation of that support vector selects each term of the slice with odd multiplicity when the chosen 28-term restrictions are added modulo two.

In each individual 28-term optimum the three remaining axes have a shared parity type. All their counts are even, or all their counts are odd. Consequently, when B is covered, all ten counts of each of the other three axes are uniform modulo two and have the **same** parity across those three axes. The parity on B itself is unrestricted by B's own cover. This assertion applies separately to each of the nine A-blocks.

Each oriented pair supplies a profile across the nine blocks. The replay allows every signing permutation fixing zero on A when comparing profiles, and both orientations of every surviving pair table. At a given A there must be four neighboring profiles fulfilling the preceding parity condition. A pair type must admit such a star at both ends. Removing types failing either end and repeating is sound because every genuine five-axis configuration supplies all four neighbors at each end.

The Python implementation tests pair and triple restrictions while building each four-profile star. As an independent check, StarCheck.cpp directly enumerates all four-element multisets of labeled profiles. For each covered profile it requires the three other profiles to have all-even counts together or all-odd counts together at that block. Both searches agree at each round.

The 128 types yield 155 distinct labeled endpoint profiles. Five unoriented pair types survive. In both orientations of each type, on every one of the nine blocks all ten counts are even, and their sorted list is (6,6,6,6,8,8,8,8,8,8).

