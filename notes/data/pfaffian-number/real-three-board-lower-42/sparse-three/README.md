# A 23-position obstruction for sparse singleton contractions

Consider three independently weighted copies of `K₃,₃` over the real numbers. A signing label is **singleton** if one of its six matching signs differs from the other five. A **balanced** label has three plus and three minus signs. Write S and B for the two types and orient singleton columns to have positive coordinate sum.

Select a board C and take all terms whose C label is singleton. Suppose the other two labels in this collection have precisely **three BB terms, one SB term, one BS term, and at most 22 SS terms**. Count the original terms, with repetitions in a projection. Put `w=8c` for a term coefficient c. Call a rational weight regular for this test when it has odd denominator in lowest terms and its numerator and denominator are both prime to three.

Assume that on each of the two opposite boards there are at least two distinct singleton labels at which every all-singleton term has a weight integral at two. A rational number is integral at two when its denominator is odd. Then **at least one of the three BB terms has a weight that is not regular**. This is an unconditional statement about rational formulas under the given coverage and count hypotheses. On a minimal real support the coefficients are rational, since independent rational columns admit a unique rational solution.

As an application, each three-board margin and color histogram from the earlier real length-41 checkpoint passes through this necessary test. It removes **487,723 of 587,980** rooted triples. The most frequent histogram drops from **512,000 to 37,791** rooted triples. The interval for the real three-board minimum remains 41–45. The input list can include unresolved triples. These counts measure a reduction of that list. [Two-board support and weight classification](https://github.com/ebyrwa/pequalnp-proofs/tree/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone) · [Original real two-board result of Pant and Singh](https://arxiv.org/abs/2609.22928)

## The projected equation

Let u be the six-vector of ones. The singleton at matching i is `sᵢ=u−2eᵢ`. Take these six singleton columns as a basis on A and B, and multiply each resulting coordinate vector by two. This maps `sᵢ` to `2eᵢ`, a balanced column b to `−b`, and u to `u/2`. Apply the coordinate sum on C. It is four on oriented singleton columns, zero on balanced columns, and six on u. Multiplication by the common scale gives a six-by-six equation

~~~text
4Dᵢⱼ = 3 − Σₗ αₗ aₗ(i)bₗ(j) − 2β δᵢₚ b(j) − 2γ a(i) δⱼᵩ .
~~~

Here the three α values are the weights of the BB terms, and β and γ are the mixed weights. Each a and b is a balanced sign vector. Overall signs may be absorbed into the weights. The sparse matrix D sums the oriented all-singleton weights at each projected matching pair. It has at most 22 nonzero entries. A covered singleton label gives a whole row or column of D with entries integral at two.

## The test modulo four

Assume all three α values are regular. Choose a covered column j different from q. For the five indices i different from p, the equation has no β or γ contribution. The left side is zero modulo four in the ring of rationals integral at two. Hence an odd number of the three α values are odd. If precisely one were odd, its balanced a label would have to take the same sign at all five indices. The other two terms have even coefficients, so their signs cannot affect the difference modulo four. This is impossible for a balanced label.

All three α values are therefore odd. Changing i among the five indices can flip only an even number of the three a signs. Their product has one common sign at the five indices. Each balanced label has three negative coordinates, so their product has an odd number of negative coordinates. The sign at p must differ. In particular the three a labels are distinct. Repeating the argument with a covered row different from p shows that the product of the three b labels has its exceptional sign at q.

Under the matching-coordinate permutations fixing an exceptional sign, the ten unordered triples with this property form one orbit, with all six orderings equivalent. The verifier checks the full permutation action. Independent row and column permutations therefore normalize the two ordered triples at once. Any sign changes in this normalization are absorbed into the three α values.

## The test modulo three

The three α values are units at three, so each reduces to either one or minus one. The β and γ values may have denominators divisible by three. Only the zero positions in D need to be preserved. A zero at `(p,j)` for j different from q determines β by an equation with a coefficient of ±2. Such a β is integral at three. Zeros at `(i,q)` for i different from p give the same conclusion for γ. If either value has not been determined, at most one remaining equation uses it, namely the equation for a zero at `(p,q)`. Choose values integral at three satisfying that equation. When both are free, one can be set to zero. Thus all original zero positions can be retained modulo three.

Enumerate the ten balanced choices for each of the mixed labels, the two nonzero residue choices for each α, and all three residue choices for β and γ. For every one of the 7,200 templates the right side of the matrix equation is nonzero in at least **23** positions. Fourteen templates attain 23. This contradicts the hypothesis on D and proves the obstruction.

## Using the 13- and 14-term cuts

An ordinary cut on one board uses the covector with two minus signs and four plus signs. It takes value two on the target and ±4 on each retained signing. Consequently an original weight w equals, up to sign, four times the projected two-board coefficient. In a raw 13-term cut, the two-board classification makes each such weight ±1 or ±2. Thus every term seen on one of these cuts is regular. Two singleton labels covered by such cuts give the hypothesis on each opposite board.

In a raw 14-term cut, each uniquely represented projected position also has regular weight. If all positions are distinct, this follows from the complete 14-term support classification. A repeated pair reduces to the 13-term minimum, whose other positions have the same property. A raw 14-term cut can have at most one repeated position. Otherwise merging the repetitions would give at most 12 terms.

For each source axis having the required BB, SB, BS and SS counts, retain one irregular BB term. It is singleton on the selected source and balanced on both opposite axes. Each of its three labels avoids every ordinary 13-term cut. If two required terms are balanced on the same axis but singleton on different axes, the two projected positions have different colors. An ordinary 14-term cut cannot contain both. These conditions give the reported counts directly from the supplied margin and histogram snapshot.

## Replay and provenance

Use Python 3.10 or later. The calculation uses the standard library.

1. Open a terminal in this directory.
2. Run `python -B replay.py`.
3. Check the reported template minimum and the four checkpoint counts.

The four counts are `587980, 100257, 512000, 37791`. The first pair concerns the full real checkpoint. The second pair concerns the histogram `(7,3,3,1,3,1,1,22)`, in the order BBB, BBS, BSB, BSS, SBB, SBS, SSB, SSS.

The bundled `cases.json` contains the 57 histograms, the three permitted margin-ID lists for each, and the 314 distinct needed margin vectors. They are extracted from the December 3 real checkpoint. Its `pf41-work/real-signed.log` has SHA-256 `593bb58cad1209d179c43e20d1232398a4136fef90d235e46458418ee0d48862`. The complete margin input `pf-gen41-lowmemory.in` has SHA-256 `aa6bdf74d98c4a598439c1f20c934f4fba010502856b7629a3509be7ef862f8d`. The structural theorem and its 7,200-template proof are independent of that list.

