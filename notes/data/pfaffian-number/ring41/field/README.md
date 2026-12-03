# Three independent copies of $K_{3,3}$ require at least 41 signed determinants

Over every field of characteristic other than two or three, the three-copy Pfaffian number lies between **41 and 45**. The lower bound follows from an exhaustive enumeration with integer arithmetic. The upper bound is a separate 45-term formula with a Lean proof using the 27 independently weighted edges. The exact minimum inside this interval remains open. [45-term formula and Lean proof](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/Upper45.lean)

Priyanshu Pant and Ranveer Singh proved that two copies have Pfaffian number 13 over the reals. This enumeration extends the project’s three-copy lower bound of 40 and its classification of minimum two-copy formulas. The 45-term construction improves @whatever60’s 46-term formula. [Pant and Singh, *An Odd Pfaffian Number*](https://arxiv.org/abs/2609.22928) · [Earlier lower bound and notation](https://github.com/ebyrwa/pequalnp-proofs/blob/56494bcd5a6975264f72859c576908a3b6f85eaa/notes/data/pfaffian-number/Forty.md) · [46-term construction](https://github.com/open-goat/pequalnp-proofs/pull/155653)

## Reproduce the check

Use Python 3.10 or later and a C++20 compiler on Linux or WSL. Run the following command in this directory. Set <code>CXX</code> to select a different compiler.

~~~sh
python3 replay.py --work-dir ./replay-output
~~~

The script compiles the C++ programs, recomputes the input data, and checks every surviving case. It uses the standard libraries of Python and C++. An incomplete search causes the replay to fail. A successful run ends with the following line.

~~~text
Excluded 2 cases by incidence counts and 371 by signed slice reconstruction. Lower bound 41.
~~~

## Matching coefficients

A single board has six perfect matchings. Write $u=(1,1,1,1,1,1)$. After fixing the first sign to $+1$, the sixteen signed determinant columns $A_i$ are the six-tuples with an odd number of negative entries. A singleton column has coordinate sum $+4$ or $-4$. A balanced column has sum zero. Use $S$ and $B$ for these two sets. A putative length-40 formula writes

$$u^{\otimes3}=\sum_{t=1}^{40} c_t A_{i_t}\otimes A_{j_t}\otimes A_{k_t}.$$

The previous lower bound of 40 lets us assume every coefficient is nonzero and the forty triples are distinct. A cut consists of the labels on which a covector $\ell$ is nonzero, with $\ell(u)\ne0$. Contracting a single axis by $\ell/\ell(u)$ gives a two-copy formula. The replay checks 127 cuts whose supports and nonzero target coefficients survive in every permitted characteristic. Sixteen cuts of size six form a symmetric design. Each label lies in six blocks, and every pair of labels lies in two blocks. Fifteen blocks have nonzero normalized cut coefficients $2s_T(i)$, where $s_T(i)$ is $+1$ or $-1$. We call these the strong cuts.

The two-copy minimum is 13. Up to independent permutations of the six matching coordinates, every minimum formula has the signed support listed in <code>CANONICAL</code> in the replay script. Its integer weights $4c$ have magnitudes one and two. The two-singleton support consists of a complete $2\times2$ block and four disjoint matching edges. Only one matching edge has magnitude two. If the signs on the two singleton labels are oriented towards positive coordinate sum, all eight two-singleton weights are positive and their sum is nine.

The replay also enumerates all 52 candidate simple supports at length 14. Exact integer minors certify the relevant ranks over every permitted field. Fourteen supports fail to span the target, 22 force a zero coefficient, and 16 admit an irredundant formula. In each irredundant formula, the oriented two-singleton weights $4c$ are one or two and sum to nine. The possible triples of singleton counts on the two axes and their intersection, up to exchange, are $(8,10,7),(9,9,8),(9,10,8),(10,10,9)$, including the effect of a repeated term in a 14-term projection.

## Counts on an axis

Let $x_i$ count the terms with label $i$ on a fixed axis. Every cut selects at least 13 terms. The degree-vector enumeration uses the design identity $B^\mathsf{T}B=4I+2J$, where $B$ is the incidence matrix of the sixteen blocks. Subtract $L=\min_i x_i$ from every entry. Put $y=x-L\mathbf1$, $k=\sum y_i$, $q=13-6L$, and $d_T=\sum_{i\in T}y_i-q$. Then $\sum_T d_T=6k-16q$ and $\sum_{T\ni i}d_T=4y_i+2k-6q$. Choosing one zero of $y$ in each possible label class fixes the total excess on its six incident blocks. Enumerating the nonnegative excesses modulo four and recovering the remaining multiples of four gives 44,103 normalized margins.

A 13-term projection has nine singleton labels on each of its remaining axes. At length 14 this count lies between eight and ten. Requiring the counts to agree in both axis orders leaves 7,071 margins. The next step distributes the forty terms among the eight color triples in $\{S,B\}^3$. On a chosen axis the replay tests the other axes' counts of $SS$, $BB$, $SB$, one singleton coordinate, and unequal colors. At lengths 15 and 16 it computes conservative bounds from the one-copy cut conditions. Every set spanning $u$ has counts dominating one of $(1,4),(2,3),(3,1),(6,0)$. These tests leave 1,212 histograms and 708 margins.

## A local equation over each field

Fix a source axis. Let $n_i$ count its terms whose other labels are both singleton. For one such term put $\epsilon_j=\operatorname{sign}(\sum A_j)$ using the integral representative of the singleton column. Define $r_i=\sum 8c_t\epsilon_{j_t}\epsilon_{k_t}$, summing over those terms at source label $i$. Taking the coordinate sum on the other two axes gives the six equations

$$\sum_i r_i A_i=18u.$$

If a strong cut $T$ selects 13 terms, then $\sum_{i\in T}n_i=8$. Its signed profile imposes $r_i=s_T(i)(n_i+h_i)$, where just one $h_i$ equals one and all others are zero. If a strong cut selects 14 terms, put $N=\sum_{i\in T}n_i$. Without a repeated projected $SS$ pair, the same equations hold with $0\le h_i\le n_i$ and $\sum h_i=9-N$. The projected $SS$ count lies between seven and nine. If an $SS$ pair repeats, combining it gives a minimum 13-term formula. Then $N=9$, the two original terms have different source labels, and those two $r_i$ are left free in this cut. The other labels together have at most one unit of doubled weight.

The program enumerates all integer counts and local alternatives. An integer value forced twice for the same $r_i$ need only agree modulo the characteristic. The difference restricts that characteristic to a prime divisor of a known integer. For labels with free weights, the program computes integral covectors annihilating their columns and applies them to $18u-\sum_{\mathrm{fixed}}r_i A_i$. Every resulting integer must vanish in the field. Taking greatest common divisors gives necessary conditions in all characteristics at once. Any extra loss of rank after reduction can only enlarge the set retained by this test.

After exchanging the three axes, 207 cases have no characteristic restriction from these equations. A further 146 survive only in characteristic five, 12 only in characteristic five or seven, and eight only in characteristic seven.

## Matching projections and recovering triples

Two cases have no strong 13-term cut. In either case choose an axis with three $BSS$ terms and eleven $SSS$ terms. Six strong cuts on that axis each select 14 terms. The four low singleton labels have total margin twelve and occur on three cuts each. The other singleton labels occur on none, and every balanced label occurs on at most three. The available $SS$ incidences total at most $3(11+3)=42$. Every cut needs at least seven, so each has exactly seven and all eleven $SSS$ terms use low singleton labels. Each such cut requires four mismatches between the other two colors. There is at most one remaining low-singleton occurrence and at most six balanced-source terms with mismatched other colors. At most $3(1+6)=21$ incidences can supply the required 24. The replay implements this count by sorting the cut degrees within each color class.

Each of the other 371 cases has strong 13-term cuts on all axes. Under independent permutations of the remaining coordinates, the canonical signed formula has 21,600 possible placements. For two cuts on different axes, both orders of contraction see exactly the same global terms. The replay compares their count and total signed weight separately for each label on the third axis. These integer traces are valid even in characteristics five and seven. A shared term has one lift of $8c_t$ in $\{-2,-1,1,2\}$, whose residues are distinct. Both traces sum the same lifts with the same two cut signs.

Two strong cuts on the same axis share exactly $\sum_{i\in T\cap U}x_i$ terms. The replay checks the required common pairs, their equal or opposite weights, and both other axes' label capacities. It fixes the first placement up to the independent symmetries preserving the other two margins. A depth-first search then assigns the remaining placements.

For each complete assignment, an exact-cover search tries to recover the original triples. Each proposed triple must give the correct projected pair and weight on every strong 13-term cut that sees it. Each of the thirteen entries on each such cut must occur exactly once. The search checks the available label counts and color histogram and leaves triples missed by all tight cuts unrestricted except for necessary capacity bounds. None of the 371 cases admits a reconstruction. This excludes length 40.
