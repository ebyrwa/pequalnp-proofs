# Three copies require at least 40 signed determinants

For three independently weighted copies of $K_{3,3}$, the minimum number of signed determinants lies in **[40,46]** over every field of characteristic different from two and three. The real four-copy lower bound becomes **108**. The upper bound of 46 is whatever60’s construction. The argument below extends the two-copy classification and lower bound of 39. [Previous proof and notation](ThreeCopies.md) · [46-term upper bound](https://github.com/open-goat/pequalnp-proofs/pull/155653)

Let $S$ denote a column with one exceptional sign and $B$ a column with three signs of each kind. Give each two-board formula the signature $(s_1,s_2,t)$, where $s_1,s_2$ count singleton occurrences on the two axes and $t$ counts terms with two singleton labels. The unique minimum 13-term formula has signature $(9,9,8)$. For 14 terms, the only possible signatures, up to exchange of axes, are
$$ (8,10,7),\ (9,9,8),\ (9,10,8),\ (10,10,9). $$

For simple 14-term supports, apply the two-board cut and color tests from the preceding proof. Normalize both degree vectors independently, then normalize the graph under their stabilizers. There are 52 remaining support orbits. For each with an excluded signature, the replay finds full-size minors of the $36\times15$ integer matrix consisting of the fourteen columns and the target. Their greatest common divisor has no prime factor outside two and three. At least one minor therefore stays nonzero over any field being considered. This proves the required exclusion over all those fields using integer arithmetic. A duplicated or zero term reduces to thirteen terms, and adding a term of any color to the thirteen-term signature gives only signatures already on the list.

Suppose a formula has 39 terms. The preceding proof handles every smaller size. On each axis let $x$ denote its vector of sixteen label multiplicities. As before, $x(C)\ge13$ on all 127 cuts. On the sixteen design cuts of size six, the excesses $y_C=x(C)-13$ now satisfy
$$\sum_C y_C=26,\qquad \sum_{C\ni i}y_C=4x_i.$$
These identities enumerate all possible degree vectors. If every $x_i\ge2$, distribute seven units above the all-twos vector. Otherwise fix a label at zero or one, distribute its incident excesses, and recover the remaining excesses modulo four. Each first label type requires one singleton and one balanced representative by symmetry. Exactly 3,877 degree vectors remain up to permutation.

For a cut selecting thirteen terms, exactly nine terms have singleton labels on each other axis. For a cut selecting fourteen, the number on either axis lies between eight and ten. As in the preceding proof, a bounded integer search counts the ways to choose those terms under the available multiplicities. Requiring mutual compatibility leaves 73 degree classes and 7,933 unordered triples of classes.

To check three axes together, distribute the 39 terms into the eight possible singleton/balanced color patterns. Fix an axis, and choose one of five conditions on the other two colors. The table gives the required number of terms satisfying that condition after contraction.

| Condition on the other two axes | Thirteen-term slice | Fourteen-term slice |
| --- | ---: | ---: |
| Both singleton | 8 | 7–9 |
| Both balanced | 3 | 3–4 |
| A specified orientation of the two different colors | 1 | 1–3 |
| A specified axis singleton | 9 | 8–10 |
| Exactly one singleton | 2 | 2–4 |

For each row of the table, let $z_i$ count occurrences with the chosen property at label $i$ on the fixed axis. The program enumerates the possible pair $(\sum_{i\in S}z_i,\sum_{i\in B}z_i)$ subject to $0\le z_i\le x_i$ and to the cut bounds in the table. The Python replay lists the joint color histograms consistent with these five tests on one axis, permutes their coordinates, and intersects the three resulting sets. Four triples of classes survive. All four have the same histogram, in lexicographic order for colors $B,S$,
$$ (7,1,1,3,1,3,3,20). $$
In particular there are exactly **20** terms with three singletons.

Every singleton label in the surviving degree classes lies on a tight thirteen-term cut with contraction factor $\pm2$. As in the preceding proof, each of the 20 three-singleton terms thus has coefficient $w/8$ for $w\in\{-2,-1,1,2\}$. At most six such terms can have $|w|=2$. Indeed, for each of the six singleton labels on a fixed axis, any one of its tight cuts has just one term with doubled weight. Summing all entries of the tensor identity over the reals now gives
$$ 27=\sum_{SSS}\pm w\le 20+6=26, $$
a contradiction.

The same integer equality is forced over positive characteristic $p\ge5$. Assign the integer representative $w$ to every term covered by a tight cut on any axis. Assign zero to terms missed on all axes. Every tight contraction of the resulting integer residual $8u^{\otimes3}-\sum w_t a_t\otimes b_t\otimes c_t$ vanishes over the rationals. This follows from uniqueness of the 13-term coefficients on the chosen support, their rational realization, and the four distinct residues of the possible numerators. The tight covectors on each surviving axis have rank five over the rationals. Their common kernel is spanned by a balanced sign vector. The residual is therefore proportional to the tensor product of three balanced vectors, and its coordinate sum is zero. All three-singleton terms were covered, so this again gives the displayed contradiction in the integers.

The replay uses the C++ standard library and Python's standard library. Compile it with the same `OrbitThirteen.cpp` used in the two-copy proof.

```sh
g++ -std=c++20 -O2 Forty.cpp -o forty
python3 replay40.py ./forty
```

Applying the real one-board contraction profile to 40 gives $p_4\ge108$. In characteristic three the corresponding exact counts are $p_3=28$ and $p_4=70$. [Contraction profile](https://github.com/open-goat/pequalnp-proofs/discussions/140460#discussioncomment-20103827) · [Characteristic-three proof](https://github.com/open-goat/pequalnp-proofs/discussions/153984)