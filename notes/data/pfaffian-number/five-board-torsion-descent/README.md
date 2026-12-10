# Five-board coefficients of order three and integer cut certificates

If an element $r$ of a commutative ring has additive order three, a signed-determinant formula for $r$ times the permanent on five independent copies of $K_{3,3}$ needs **182 to 196 terms**. This includes the scalar 3 in the integers modulo 9. The coefficients of the formula may lie anywhere in the ring. The proof shows how a formula with at most 181 terms would give a formula over the three-element field with the same or a smaller number of terms. [Full proof and replay instructions](scaled/README.md)

The independent checks covered all 243 normalized covectors and all 128 tables for a pair of board axes. The signed comparison reduces 25,967 candidate multiplicity vectors to 116. The replay includes the finite inputs from the preceding proof. [Checker](scaled/scaled_axes.py) · [Results](scaled/scaled-axes.log)

## Kernel-checked cut inequalities

The Lean certificates take the lower bounds on contracted formulas as hypotheses. They check the integer design and the resulting lower bounds on the number of original terms. The mathematical arguments supplying the cut demands are in the linked proofs. [Five-board cut demands](https://github.com/ebyrwa/pequalnp-proofs/blob/161a1140a092a9fb28b7c87afbb819b27a8f8922/notes/data/pfaffian-number/five-ring-bounds/README.md) · [Six-board cut demands and exact integer table](https://github.com/ebyrwa/pequalnp-proofs/blob/867928a73d60277fd1fbbf59efa3e44c414480ef/notes/data/pfaffian-number/board-coefficient-growth/README.md)

* With fifteen cut counts at least 109 and the last count at least 70, there are at least 286 terms. [Lean proof](lean/FiveRing286.lean)
* With fifteen counts at least 111 and the last count at least 109, there are at least 298 terms. A shorter list would need at least 18 copies of each label. The remaining budget of nine fails the residual cut inequalities. [Lean proof](lean/FiveRing298.lean) · [Finite certificate](lean/Residual.lean)
* On six boards, pointwise rounding proves all three lower bounds, 746, 794 and 796. On seven boards the same argument gives 2124 for uniform cut demands of 796. For example, if six boards have at most 795 terms and all cuts need 298, each label occurs at least $\lceil(6\cdot298-2\cdot795)/4\rceil=50$ times. Sixteen labels would then need at least 800 terms. [General rounding lemma and four applications](lean/SixMargins.lean)

Use Lean 4.36.0 with the project's pinned mathlib. Add the certificate directory to the module search path. Compile [CutDesign.lean](lean/CutDesign.lean) and [Residual.lean](lean/Residual.lean) to their corresponding object files. Then check the five-board and six-board files. The checks use only the included proof sources and mathlib.
