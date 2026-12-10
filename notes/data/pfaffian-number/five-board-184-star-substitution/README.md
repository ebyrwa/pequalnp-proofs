# A 184-term formula on five independent boards

The permanent on five disjoint, independently weighted copies of K₃,₃ has a formula with **184 signed determinants** over F₃. Every determinant has coefficient +1 in the supplied edge-mask files. The 182-term lower bound puts the exact minimum between **182 and 184**. The same interval holds for a nonzero scalar of additive order three in any commutative ring. Multiply the integer identity by that scalar to transfer the upper bound. [Previous five-board lower bound and nine-cut classification](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md)

The construction uses the archived five-board work by ebyrwa and the project's characteristic-three star construction. Pant and Singh introduced the independent-board Pfaffian-number problem underlying this calculation. [Pant and Singh](https://arxiv.org/abs/2609.22928) · [Earlier 196-term construction and the four-board all-even classification](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md) · [Lower bound for targets of additive order three](https://github.com/ebyrwa/pequalnp-proofs/blob/2d6be4beb2a89af368d6083df08f66a9da9a604d/notes/data/pfaffian-number/five-board-torsion-descent/README.md)

 The nine-cut calculation fixed 162 terms that omit the distinguished first-board label. Here the remaining matching equations have been solved above that label, giving 22 more terms. The two files correspond to different grids. Both formulas use only balanced signings on each board. One has degree counts 22,18,…,18 on all five boards. The other has that degree pattern on two boards and 16,18,18,18,18,18,18,20,20,20 on the others.

## Direct verification

Each row contains five masks. Bit 3i+j negates the entry in zero-based row i and column j of one board. All nonempty matchings on a board are indexed by the six permutations of three columns.

Run both direct checks with Python 3. The verifier uses the standard library.

~~~sh
python verify.py five184-0.txt five184-12.txt
python check_growth.py
~~~

The first checker expands all 184 signed terms and verifies all 7,776 coefficients modulo three. The second checker reconstructs the ten balanced labels from the masks and verifies the substitution and the growth bound.

## Substitution

Let wₑ be a balanced one-board matching vector and u the all-ones target. Group a formula by its label on one axis, giving ten signed four-board tensors Tₑ. For each of the five possible axes of each witness, adjoining Tₑ to wₑ leaves the row rank equal to five over F₃. Adjoining the row (u,u⊗⁴) also leaves the rank equal to five. Thus wₑ ↦ Tₑ defines a linear substitution and sends u to its fourth tensor power.

The four-board optimum has each balanced label exactly seven times on each axis. Applying the new substitution on one axis therefore uses 7·184 = **1,288 terms** on seven boards. This upper bound also follows by applying the established seven-term triple substitution to one axis of the new formula. [Four-board star construction](https://github.com/open-goat/pequalnp-proofs/discussions/153984)

A fixed marked output axis gives an exponential growth bound. Use axis zero of the first witness as input and its fourth output as the next marked axis. Relabel the matching coordinates there as encoded in lift-best.json. The matrix M counts the children of each marked label. Relabeling preserves u and changes some orientations by a sign, which is absorbed into the corresponding coefficient. The checked positive integer vector x satisfies Mx ≤ qx for q = 75509293248/4115708239. Each iteration adds three boards, so the exponential rate is at most q^(1/3), approximately **2.6374563153**. Initial formulas using only balanced signings exist in every residue class of the board count modulo three. The same estimate applies to any scalar of additive order three by coefficient transfer.
