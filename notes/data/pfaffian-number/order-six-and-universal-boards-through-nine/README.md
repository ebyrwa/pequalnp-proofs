# Exactly 184 terms for order-six targets and larger-board bounds at orders three and six

Let a commutative ring R have a scalar r of additive order three or six. For five independently weighted K₃,₃ boards the minimum number of signed determinant products for the product of their permanents scaled by r is **184**. For six, seven, eight and nine boards the respective lower bounds are **460, 1,152, 2,882 and 7,206**. For example the five-board result applies to the unit target in ℤ/6 and to both 3 and 6 in ℤ/18. The six-board upper bound of 490 also carries across. [Exact minimum at order three](https://github.com/ebyrwa/pequalnp-proofs/blob/275fb64c0a526f4b16fa297abffc9f82a5f89fdb/notes/data/pfaffian-number/five-board-order-three-exact-184/README.md) · [Six-board construction](https://github.com/ebyrwa/pequalnp-proofs/blob/81233753ca4eacf8fdcf2f280f8d66eeace5f3c5/notes/data/pfaffian-number/six-board-balanced-marked-join-490/README.md)

## Fixed supports and order two

A signing word has coefficient +1 or −1 at each matching tuple. Write P for the target with coefficient one everywhere. If 2t=0, then tD=tP for **every** signing word D. On any nonempty set S of allowed words the target rP has a formula if and only if (r+t)P does. Add t to the coefficient of any word in S and use the same operation in reverse. Coefficients on the allowed support may be zero. If both targets are nonzero their minimum lengths coincide. This works for every number of boards, with arbitrary coefficients on the other words.

In particular a scalar of order 2m for odd m>1 has the same support feasibility and the same minimum as (m+1)r of order m. The difference mr is killed by two. For order six use 4r as the order-three scalar. A nonzero scalar of order two itself has minimum one.

## Invert two and normalize singleton labels

From this point let r have order three. Localizing R by the powers of two preserves the minimum, even on individual fixed supports. A formula over R maps to the localization. In the reverse direction, clear the finitely many coefficient denominators and multiply by an additional power of two that kills the finitely many residual coefficient differences. This produces an equality over R on the same allowed support with scalar 2ᵏr. That scalar is r or −r. Multiplying all coefficients by the same sign recovers r. The argument applies more generally at any finite odd order, by inverting 2ᵏ modulo that order.

After localization every ordinary cut, with two negatives at its chosen coordinate pair and four positives elsewhere, takes the target to 2r=−r. It evaluates to 0 or ±4 on signings. Every retained coefficient stays nonzero before combinations, and every projected lower bound applies to its raw number of terms.

Orient each singleton label as the six-entry vector sᵢ=1−2eᵢ. The remaining ten projective labels are balanced and their coordinate sums are zero. On a selected axis write the singleton terms as sᵢ⊗Yᵢ, summing their signed tails into Yᵢ. Coordinate sum on this axis sends the target to 6rP=0 and the expansion to 4ΣYᵢ. Thus ΣYᵢ=0. If two singleton labels a,b are unused, replacing every occupied sᵢ by sᵢ−2eₐ−2eᵦ changes the expansion by the zero tensor. Each replacement is a balanced signing because i differs from a and b. This is an exact identity in the localized ring, at arbitrary coefficient precision. Reorient each new label and absorb its sign into the coefficient.

At minimum cost one can consequently choose a formula with at least five distinct singleton labels on each mixed axis. Independent replacements on another board leave this axis's labels in place. During normalization at minimum cost a collision that reduces the term count would contradict minimality.

## Transfer of the finite counting proofs

Write hₘ for the minimum over this fixed ring and target. Let T(4a+j)=10a+(0,4,6,9)ⱼ denote the integer ordinary-cut lower count. When hₘ≥16u+j for u≥0 and the residue j in the following table, the same target on m+2 boards satisfies the displayed bound.

| j | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| hₘ₊₂ at least 100u plus | 28 | 37 | 42 | 50 | 52 | 62 | 68 | 75 | 79 | 88 |

The hypotheses used in the [two-step count](https://github.com/ebyrwa/pequalnp-proofs/blob/63d191adecb4e7b3d778d69587c9f809801ba74e/notes/data/pfaffian-number/ternary-residue-bounds-and-three-axis-integrality/README.md) are the ordinary-cut incidence matrix, lower counts for the projected target, and the singleton normalization on the parent. The incidence and integer margin equations are independent of the coefficient ring. The arguments above supply the projected target and normalization. Every row/column or tight-child compatibility screen then imposes the same necessary conditions on a putative minimum formula.

At residue eight put Q=16u+8, q=40u+20, K=100u+52. At length q each ordinary cut on any axis has size Q: the sum of the fifteen sizes is at most 6q=15Q. This forces zero singletons and raw degree 4u+2 at each balanced label. The included additional computation imposes those exact degrees on every length-q child of a putative formula of size K or less. It includes **every raw margin**, including ones with one to four distinct singleton labels. At totals 100u+50 and 100u+51 it finds no pair table. At 100u+52 it finds exactly one after independently ordering the axes. If a balanced degree is light at 10u+4 and heavy at 10u+6, the table entry is u+1 when its two labels have the same class, and u otherwise. There are four light and six heavy labels on each axis.

For completeness, the raw computation translates balanced-by-balanced entries by 8−u as in the two-step count. For offsets k=50,51,52 the lower bound on such an entry is u+⌈(144−120−(6k−300)−4(k−45))/8⌉, which is at least u−2. Other entries are unchanged. The shift therefore preserves nonnegativity at reference 8. A balanced column's counts on loose cuts obey the integer lower and upper bounds from the six cuts through its label and the nine cuts missing it. A singleton column has zero entries on every tight cut and is otherwise bounded only by the opposite capacities. The verifier enumerates the integer columns, matches them to the integer rows and checks all 225 double cuts.

The [three-axis and binary rook-grid proof](https://github.com/ebyrwa/pequalnp-proofs/blob/cc7c0309ab2292da866cf83fb2c07785aec13c88/notes/data/pfaffian-number/ternary-rook-grid-growth/README.md) now applies in full. Its binary arithmetic concerns parities of integer term counts. Its remaining coefficient-specific requirements are the exclusion of a lone singleton by coordinate sum and normalization at two extra terms. Both follow from the identities above. Thus at residue eight, hₘ₊₃ is at least 250u+132 for odd u and 250u+133 for even u. Applying T gives 625u+331 or 625u+334 on m+4 boards. Taking m=5, u=11 proves the numerical results. For order six, equality with the order-three component holds for each board count by the fixed-support argument.

## Verification

Run `python3 -B verify.py` with Python 3.10 or later and a C++20 compiler. It checks the integer signing identities and regenerates the raw equality table. It also runs the two cited counting verifiers from their bundled source files. The extra raw test uses the modulo-four inverse incidence equations to generate columns; the fifteen cut parities are a graph cut or its complement, and each higher residue and remaining multiple of four is enumerated.
