# All small cuts on balanced signing labels in characteristic three

Let D = 4ⁿ. Over F₃, every nonzero cut on n balanced signing labels with support below 2D is a sum of at most two minimum cuts, with signs. This gives the full list of support sizes below 2D.

| Value on the target | Possible nonzero support sizes |
| --- | --- |
| Nonzero | D and 2D − 4ⁿ⁻ʲ for j = 1,…,n |
| Zero | 2D − 2·4ⁿ⁻ʲ for j = 1,…,n |

Every listed size occurs. For example, on three boards the detecting sizes below 128 are **64, 112, 124 and 127**. The target-zero sizes are **96, 120 and 126**.

Over every field of characteristic three, a detecting cut that does not factor as a tensor product has support at least **7·4ⁿ⁻¹** for n ≥ 2, and equality occurs. Over a proper extension of F₃, a product can also have size **6·4ⁿ⁻¹**. Below 7·4ⁿ⁻¹, every detecting cut has at least n−1 ordinary four-hit factors. Over F₃, at the 7·4ⁿ⁻¹ threshold at most three boards are exceptional, and all three can be necessary.

On one independently weighted K₃,₃ board, u is the six-entry all-ones matching vector. The alphabet B consists of the ten signings with three positive and three negative matching signs, normalized with first entry one. In characteristic three B spans the five-dimensional hyperplane H of vectors with coordinate sum zero, and u belongs to H. A cut is a multilinear functional on Hⁿ. It detects the target if its value on (u,…,u) is nonzero. Its support counts tuples in Bⁿ with nonzero value. For a functional initially defined on all matching vectors, the conclusions concern its restriction to Hⁿ. The uniform balanced alphabet occurs in the 184-term characteristic-three construction. [Balanced matching vectors and the 184-term formula](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md)

## One-board data

The ordinary cuts take value one at u. They are

    pᵢⱼ(x) = −(xᵢ+xⱼ),   0 ≤ i < j < 6.

A balanced label survives if i and j belong to the same part of its partition into two triples. Two distinct cuts with adjacent pairs have one common label and equal values there. Cuts with disjoint pairs have two common labels and opposite values on both.

The minimum nonzero local support is four. The 15 normalized ordinary cuts are all the minimum cuts up to scalar. The other normalized detecting forms have support seven (60 forms) or ten (six forms). Every nonzero local cut with fewer than eight hits is an ordinary cut or a signed sum of two ordinary cuts. No local cut has size five.

For a rank-two linear map out of H, at least six balanced labels have nonzero image. A two-dimensional F₃ space has four projective directions. If six labels survive, three directions each occur twice, and the fourth direction contains the image of u. If seven labels survive, two directions occur three times each, the direction containing the image of u occurs once, and one direction is absent. In both cases the image of u is nonzero. Any three balanced labels are linearly independent. Thus a map of rank at least three has at least eight surviving labels.

The supplied program checks the local statements by enumerating all 243 covectors and all 1,210 two-dimensional spaces of covectors. In particular all 15 spaces with support six and all 60 with support seven have the stated multiplicities. This finite check is the only enumeration used in the general proof.

## Why two products suffice

On m boards the least nonzero support is d = 4ᵐ. Every minimum word is a scalar multiple of a product of ordinary local cuts. Every larger word has support at least 3d/2. To see this, view the first input as a linear map into functions of the remaining boards. At rank one the word factors, and the claim follows from the one-board data by induction. At rank at least two, at least six first labels have nonzero slices. Each slice has at least 4ᵐ⁻¹ hits. Write a minimum product normalized to take value one on the target as P.

Now let F have support less than 8d on m+1 boards, with m ≥ 1. We show by induction that F is a signed sum of at most two minimum products. The one-board case was checked above.

At rank one, if the first factor has size four, apply the induction hypothesis to the tail. If it has size six or seven, the tail must be minimum, since even 6·(3d/2) exceeds 8d. Use the local two-summand rule on the first factor. A first factor with eight or more hits is impossible. At rank at least three, or at rank two with at least eight active first labels, the support is at least 8d.

At rank two with six active first labels, the three active projective slice directions each occur twice. At least two directions must be minimum tail words. Otherwise the total support is at least 2(d+3d/2+3d/2) = 8d. At rank two with seven active labels, both directions that occur three times must be minimum. If either were larger, its excess of at least d/2 would be counted three times on top of the baseline 7d.

In either case let P and Q be the normalized minimum products on these two independent tail directions. Write F(x,·) = a(x)P + b(x)Q. On a label in the third active direction both coefficients are nonzero. Thus a and b each have four hits. In the six-label case each uses two labels on its own direction and two on the third. In the seven-label case each uses three on its own direction and one on the third. Both a and b are ordinary cuts up to sign. This proves the two-product description.

## Exact sizes and equality

Compare two normalized minimum products P and Q. Let r count the positions where their local pairs are disjoint, and s the positions with distinct adjacent pairs. Their common support has size D·2⁻ʳ4⁻ˢ. On that entire intersection the relative sign is (−1)ʳ. Thus

    |P+Q| = 2D − D·4⁻ʲ,      j = s+⌊r/2⌋.
    |P−Q| = 2D − 2D·4⁻ᵏ,     k = s+⌈r/2⌉.

The sum takes value two on the target, and its negative takes value one. The difference takes value zero. Equal factors give the zero difference and the minimum sum. For each j from one through n, changing to a distinct adjacent pair at exactly j sites realizes both listed sizes at that index. There are exactly 15ⁿ normalized minimum products.

The least nonminimum detecting size corresponds to s+⌊r/2⌋ = 1. This allows at most three positions with differing factors, so ordinary factors can be removed from all other positions. For concrete witnesses write f = p₀₁, g = p₂₃ and h = p₀₂. All of the following take value one on their targets.

| Support | Witness |
| ---: | --- |
| 7 | −(f+h) |
| 28 | −(f⊗f + g⊗g) |
| 31 | −(f⊗f + h⊗h) |
| 112 | −(f⊗f⊗f + g⊗g⊗g) |

The 28-hit witness has matrix rank two. The 112-hit witness has rank two across every split of one board from the other two, so it needs three exceptional boards.

## Proper extension fields and vector-valued cuts

Allow values in any F₃-vector space V. Expand the finitely many coefficients in an F₃ basis of their span, and let L be the scalar F₃ span of the resulting coordinate cuts. The support of each member of L is contained in the original support. If the original cut detects, the affine set of members taking value one on the target is nonempty.

Assume the original support is below 7·4ⁿ⁻¹. Every member of that affine set is a normalized minimum product by the scalar theorem. For any two such members F,G, the form −(F+G) also belongs to the affine set. Two distinct pure tensors with pure sum can differ projectively in at most one factor. Otherwise flattening along one of two differing sites would give matrix rank two. Fix one member. If two others differed from it at different sites, they would differ from each other at two sites. Hence all variation occurs at a common site.

The affine set spans L, since any target-zero member is the difference of two members taking value one. Restoring the V coefficients shows that n−1 ordinary factors can be taken outside the whole cut. A remaining vector-valued local form with fewer than seven hits has rank one or two. Rank one gives size four, rank two gives size six, and higher rank would give at least eight.

For any specified nonzero target value v in V with dim(V) ≥ 2, choose b outside the F₃ span of v. Then b f + (v−b)g takes value v at u and hits six labels, since f and g have two common labels. This applies in every proper extension field. The scalar 28-hit witness still has matrix rank two over the extension. Multiplying a scalar witness by any desired nonzero target value preserves its support and rank.

## Replay

Run the command in this directory with Python 3. It uses the standard library.

    python verify.py

The program checks the one-board data, the target values, and the explicit witnesses. The induction proves the assertions for all board counts.
