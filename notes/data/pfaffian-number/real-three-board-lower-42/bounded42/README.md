# Three boards need 42 terms with coefficients ±1/8 or ±1/4

Consider the signing formula for three independently weighted copies of K₃,₃. If each coefficient belongs to {−1/4, −1/8, 1/8, 1/4}, the minimum lies between **42 and 45** over the real numbers. The same interval holds in characteristic zero and in prime characteristic greater than 90. The unrestricted real interval remains **41 to 45**. In particular, a 41-term real formula would require a coefficient outside the four stated values. The 45-term witness uses only these values. [Published 45-term witness and Lean proof](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/Upper45.lean)

## Matching equation and binary reduction

Let u be the six-vector of ones. The 16 projective signing labels are the vectors a in {−1,1}⁶ whose first entry is one and whose number of negative entries is odd. A singleton label, S, has one exceptional sign. A balanced label, B, has three negative entries. Overall signs can be absorbed into the coefficients. Orient each singleton to have positive coordinate sum.

Write W=8c. A formula gives the integer identity Σ W a⊗b⊗d = 8u⊗u⊗u. Summing all 216 coordinates gives **Σ W = 27 on the SSS terms**, in the positive singleton orientation. An absolute weight of two is called heavy. All other weights are odd and have absolute value one.

Apply the linear map

    T(x) = (x₀, (x₁−x₀)/2, …, (x₄−x₀)/2, (Σx−4x₀)/4).

It gives integral vectors on signing labels. The vector 2T(u) is integral and reduces to the last unit vector e modulo two. Thus the odd terms alone give a binary formula for e⊗e⊗e on the dictionary v(a)=T(a) mod 2. All v(a) have first entry one. Each of the 16 size-six design blocks and each complement is the support of a binary functional with value one on e. These include the singleton and balanced label sets. Contracting on selected boards produces binary formulas for the remaining target. One, two and three boards need at least 4, 12 and 32 odd terms respectively. At length 32 every margin has two occurrences at each label. [Binary minimum and equality case](https://github.com/ebyrwa/pequalnp-proofs/blob/972c45dceb6949cc067f8b495e3016609ca0b518/notes/data/pfaffian-number/odd-coefficient-binary-tensors/README.md)

Suppose that there are 41 terms. The number of odd terms is even, by the first coordinate of the binary identity. Hence the heavy count belongs to {1,3,5,7,9}. At nine heavy terms there are 32 odd terms. Exactly twelve of these have S on each chosen board. The four color cells on that S slice are odd and positive. Two cells sharing one of the other colors have total at least four. An SSS count of nine or more would leave at most three terms in the other three cells and violate this last condition. Thus at most seven odd terms are SSS. Even if all nine heavy terms are SSS, the sum of their absolute weights together with the odd SSS terms is at most 25. This contradicts 27. Fewer than 41 terms are already excluded by the unrestricted real lower bound. [Unrestricted lower bound and the 13- and 14-term slice classifications](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md)

## Local exclusions and the one-board search

Let C be a chosen board. Sum on C and use, on each other board, twice the coordinates in the singleton basis sᵢ=u−2eᵢ. The latter map sends sᵢ to 2eᵢ, a balanced b to −b and u to u/2. The C singleton projection has target 3 in each of the 36 positions, after dividing out the common factor four. Let Dᵢⱼ be the sum of oriented original W on the SSS terms at the indicated opposite labels. The remaining terms give

    4Dᵢⱼ = 3 − Σ_BB W aᵢbⱼ − 2Σ_SB W δᵢₚ bⱼ − 2Σ_BS W aᵢ δⱼq .

The opposite labels shown under each sum refer only to terms with S on C. Signs of the balanced columns can be absorbed into W.

Two color configurations can be rejected before assigning labels.

- If there are at most two BB terms, the equation modulo two forces exactly one odd BB weight. Suppose there are also at most two SB terms. On the four or more rows unmarked by SB, compare the same column modulo four. The BS terms and any even BB term are unchanged when row signs flip. The odd BB label must then have constant sign on those four rows, which contradicts balance. Exchanging rows and columns gives the same test for at most two BS terms.
- With exactly three BB, one SB and one BS term, there must be at least 23 distinct SS positions. The bounded coefficients satisfy the integrality and unit conditions of the sparse projection lemma. The bundled checker repeats the test of all 7,200 residue templates. [Sparse projection lemma and proof](https://github.com/ebyrwa/pequalnp-proofs/blob/8b354ddedc64ed13f0681c332e3e18a9c082edad/notes/data/pfaffian-number/real41-sparse-three-obstruction/README.md)

For each heavy total 1, 3, 5 or 7, enumerate the eight odd positive color counts and distribute all heavy terms among them. Each one-color restriction has at least twelve odd terms, each two-color restriction has at least four, and the weighted SSS total is at least 27 in absolute capacity. The count of all S on each board is at least 22: even SSS alone has at least 20 entries and each of the other three S cells is nonempty. Apply the local exclusions and permute the three boards. Exactly 63 histograms remain. Their S totals are 27, 28 or 29.

Enumerate the 16-entry raw label margins on each board. All 127 contractions used here come from actual integer linear functionals nonzero on u. Their retained counts must be at least 13 by the two-board real lower bound of Priyanshu Pant and Ranveer Singh. The geometry routine uses the sign dictionary and cut construction from the earlier unrestricted proof. Sort the six singleton counts, enumerate the ten balanced counts and identify margins related by matching-coordinate permutations. This gives 1,205 margins. The code applies only necessary cuts. [Pant and Singh](https://arxiv.org/abs/2609.22928)

At each label, choose the number of heavy terms between zero and its raw margin. On each of the 32 binary cuts, the odd count must be even and at least twelve. The XOR of the odd labels of the full margin is zero: contract the other two boards with the first-coordinate functional, which is one on all labels and zero on e. This gives 9,945 odd margin assignments across all 1,205 margins, before joining to a histogram.

## The four groups on each board

Choose one board A and split its margin into four groups BB, BS, SB and SS according to the other two boards. The histogram gives the number of odd and heavy terms in each group and each A color. The program places the heavy terms first. On an ordinary size-six cut of raw mass 13, its single heavy term projects to the doubled singleton-singleton entry of the unique 13-term formula. Its coefficient rescales by two on contraction because the cut has value two on u and absolute value four on every retained label.

For each raw cut of size 13, 14 or 15, the four group counts must match one of the published two-board signatures. The tables include repeated projected labels. The search drops a candidate early when the required counts cannot fit the available singleton and balanced slots. Thirteen three-board histogram orbits remain after this placement test. [Fifteen-term signatures](https://github.com/ebyrwa/pequalnp-proofs/blob/36c8f58540f87066149be6d1b6d680d94ab5b60f/notes/data/pfaffian-number/fifteen/README.md)

For each heavy placement, enumerate every partition of the odd margin into the four groups. The XOR of the labels in each group must be e. In every binary cut, each two-group sum must be at least four. If the cut has twelve odd terms, each one of its four cells has at most seven. On a fixed board's SS group, sum the previous projected matrix equation over the other singleton coordinate. Equivalently, if Uᵢ is the signed SSS weight at singleton i, then 2Uᵢ is nine plus a signed sum of the balanced entries in this group. Try every possible sign for those entries and enforce the weighted SSS total of 27. At this stage the accepted heavy placements permit at most one negative odd SSS weight and no negative heavy SSS weight. The code checks this bound. Seven histogram orbits admit partitions on all three boards.

## Joining pairs and triples

For a pair of selected opposite boards A and B, a role records the two label margins on A after restricting C to a fixed color and splitting B by color. The role on B records the corresponding two margins. Canonicalize under the 720 matching-coordinate permutations on each selected board. Each full board partition keeps its roles for both opposite boards and both colors.

1. With C balanced, enumerate how the two opposite odd label margins can be paired in each of the four color rectangles. Each pairing contributes a 36-bit matrix over F₂. The four matrices must have XOR equal to e⊗e. The search tests 2,133 role pairs.
2. With C singleton and all SSS signs positive, the six surviving applicable histograms have heavy terms only in BBB and SSS. Enumerate all projected BB, SB and BS pairings and signs on this slice. Subtract their exact integer matrices from the constant target three. Every result must be nonnegative and divisible by four. The quotient is D. Each Dᵢⱼ must split into odd SSS occurrences and twice the heavy occurrences. The specified odd row and column counts fix the row and column demands for the heavy entries. A 6×6 capacitated flow test checks feasibility with entry capacities floor(Dᵢⱼ/2). Enumerating all 64 row subsets checks the integral min-cut conditions. The search tests 9,906 role pairs. The seventh histogram allows a negative odd SSS sign and uses the binary test alone.
3. Take one full role record per board. For each of the three choices of C, require the corresponding records to pass both applicable pair tests. The exhaustive join gives zero compatible triples in all seven histograms.

The software then reads the independently published 45-term formula and checks all 216 integer matching coefficients directly. Its actual roles pass all six pair tests.

## Fields

The matching equations for the four permitted coefficient values have rational entries. They hold in a field of characteristic zero exactly when they hold over the rational numbers. In prime characteristic p greater than 90, lift each scaled weight to ±1 or ±2. Every entry of 8u⊗u⊗u minus the signed sum of at most 41 such tensors is an integer with absolute value at most 90. If it vanishes modulo p, it vanishes over the integers. The 45-term witness has an exact integer identity and gives the upper bound in each stated field.

## Replay

Use Python 3.10 or later and a C++20 compiler. The replay uses one process at a time. It builds in a temporary directory. The input consists of the source files, the published short-slice tables in the code, and the positive witness.

1. Open a terminal in this directory.
2. Run `python3 replay.py`.
3. Check that the final line starts with `PASS`.

Set the `CXX` environment variable to select a compiler other than `g++`. The routine uses no third-party Python packages, optimization solver or archived 41-term candidate list.
