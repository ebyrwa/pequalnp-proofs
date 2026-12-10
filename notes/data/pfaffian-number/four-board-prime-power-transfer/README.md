# Finite separation for signed determinants over powers of three

Write h_R(n) for the minimum number of signed determinant products for the permanent on n independently weighted copies of K₃,₃ over a coefficient ring R. For every positive integer t, the unscaled target modulo 3^t has a strictly shorter formula than over the reals whenever n ≥ max(6,692(t−1)). Direct counts give the following sufficient thresholds for individual moduli.

| Coefficient ring | Strictly below the real minimum for every n from |
|---|---:|
| Z/9 | 544 |
| Z/27 | 1,204 |
| Z/81 | 1,876 |

For each fixed t the explicit construction uses O_t(n^(t−1) β^n) terms, where β = (75509293248/4115708239)^(1/3) < 2.637457. In the other direction, if liminf t(n)/n ≥ 1/33 then liminf h_{Z/3^t(n)}(n)^(1/n) is strictly greater than β. Thus precision growing at that rate eventually has a strictly larger exponential rate than the three-element field. The model and the source substitution come from the project’s independent-board work. [Characteristic-three construction](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md) · [Earlier dyadic lifting and precision bounds](https://github.com/ebyrwa/pequalnp-proofs/blob/48be6eb23428af9513cfb0f2dca8040ec0ad2032/notes/data/pfaffian-number/prime-power-star-lift/README.md)

## Constructing the linear map

Let u be the six-entry all-ones vector, let B₀,…,B₉ be the ten balanced projective signing columns in the order of the checker, and let z=(1,1,1,1,1,−1). The 184-term witness determines signed four-board tensors Tᵢ by grouping on its first axis and permuting the matching coordinates on the last output. Over the dyadic rationals define L on the basis u,B₁,B₂,B₃,B₄,z. Give these inputs the respective images u^⊗4,T₁,T₂,T₃,T₄,0. This definition makes L an exact target-preserving linear map. The checker computes and validates the inverse of each basis it uses.

For i=1,…,6 the image L(Bᵢ) equals Tᵢ exactly. For i=0,7,8,9 the differences L(Bᵢ)−Tᵢ are D,−D,−D,−D for one tensor D divisible by three over the dyadic rationals. To expand D economically, the file first-digit.json supplies 222 signed products for D/3 modulo three. Among them, 158 have a balanced last label. Subtract three times this expansion from D. All coordinates in an invertible output signing basis are divisible by nine, so their remaining expansion uses coefficients divisible by nine. The checker verifies every equality on all 1,296 output coordinates. It constructs integer coefficients for 512L. Every last label is balanced or z. An intermediate term marked z disappears at the next substitution.

Apply L to the last board of a formula and repeat. Each application adds three boards. Every power of two in a denominator is invertible modulo 3^t. The four supplied starters are dyadic identities on one through four boards. The verifier checks them on all their matching coordinates. For counting it uses the cheapest available starter in each residue class.

## Counting the terms

Let M_j have one row and column for each marked label. Its entries count children whose nonzero coefficient has exponent of three equal to j. At degree zero the continuing ten-label matrix is exactly the matrix from the characteristic-three substitution. It has a positive vector w with M₀w ≤ β³w. The z row is zero and there are no degree-zero children marked z. At most t−1 steps on a surviving path can have positive degree. Each such step has bounded cost in the w-weighted maximum norm; w can be extended positively to z. Choosing the positions of those steps and applying the degree-zero bound on each other step proves O_t(n^(t−1) β^n).

For a finite count, give each state a label and a remaining precision from 1 to t. From precision p, a child of degree j<p has precision p−j. The verifier counts paths through this finite nonnegative matrix K. Combining equal determinant words can only decrease this upper bound. Over the reals, six boards require at least 806 terms, and further contraction gives a factor of at least 8/3 per added board. If 27 K^(k+1)1 ≤ 512 K^k1 componentwise, the same inequality holds at every subsequent step by nonnegativity. For t=2,3,4 it first passes at k=30,61,92. The verifier checks the finite comparisons for all three residues until they pass permanently. [Field lower bound and its replay](https://github.com/ebyrwa/pequalnp-proofs/blob/10df56d005a59b5f84735a944c3897fa77649b4d/notes/data/pfaffian-number/field-four112-five302/README.md)

For general t mark each path by x to the sum of the exponents of three in its coefficients. At x=1/720 use the continuing ten-label matrix M(x)=Σ_j x^j M_j, with the terminal z column omitted. The certificate gives a positive integer vector w such that M(x)w ≤ q w for q=18429/1000. A final step includes the z children. Direct inequalities for that last step and the starters bound the total marked mass by 2 q^(n/3) when at least one step is taken. The number of surviving paths is at most that quantity times 720^(t−1). The inequalities 720³ q^692 < (8/3)^(3·692) and 2(8/3)^6 < 806 give the stated result for all n ≥ max(6,692(t−1)).

For the converse precision comparison use the product-cut lower bound 6^(−n) Σ_{0≤j≤min(t−1,n)} binom(n,j)15^(n−j). At slope 1/33 its limiting lower rate exceeds β because (15^32·33^33)^3 > (β³)^33 (6^33·32^32)^3. At the limiting endpoint use continuity from smaller slopes. [Cut proof](https://github.com/ebyrwa/pequalnp-proofs/blob/e086884963fe1bda5f13c88f75edeb1f617f087a/notes/data/pfaffian-number/joint-cut-fractional-limit/README.md)

## Replay

Use Python 3.10 or later. The checker uses the standard library.

~~~text
python check.py
~~~

To generate an example with four boards over Z/9, run this command. Each output row gives four edge masks and its coefficient modulo nine.

~~~text
python check.py --boards 4 --power 2 --out four-mod-nine.txt
~~~

The explicit generator uses a simple dyadic product starter. The comparison verifier uses the four stored starters for its sharper bounds.
