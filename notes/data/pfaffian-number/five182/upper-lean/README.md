# Lean certificate for the 196-term upper formula

[FiveBoards196.lean](FiveBoards196.lean) proves that the five-board signed-determinant formula has coefficient one on every matching monomial, over any commutative ring of characteristic three. The theorem uses 28 outer terms and seven substitutions per term. The ten board signings in mask are concrete nine-edge bit masks, in row-major order. The function edgeCoeff includes the matching permutation sign and the three chosen edge signs.

The proof first checks a 28-term identity for three matching sites. For each of the other three sites, a packed table specifies a linear functional on six single-board matching coefficients. That functional maps the all-ones vector to one and sends each of the ten signings to its seven-term expansion. Interchanging the two finite sums proves the five-board identity. The final ring theorem transports the checked coefficient equations through the canonical homomorphism from the field of three elements.

Use the project’s pinned Lean 4.36.0 Mathlib environment. Run this command from its Lake directory, substituting the absolute path to the file.

~~~sh
lake env lean /path/to/upper-lean/FiveBoards196.lean
~~~

The [kernel audit](kernel.log) records only propext, Classical.choice and Quot.sound for five_board_identity, term_count, and five_board_ring. The [independent Python witness](../upper.py) checks that all 196 ordered five-board signings are distinct and directly evaluates all 7,776 matching monomials.

