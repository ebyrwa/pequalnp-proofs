# A kernel-checked test for every matching tensor

For every positive number of boards, every commutative coefficient ring R, and every matching-coordinate tensor y, Lean proves the following equivalence. A linear combination of the signed determinant products equals y exactly when each transformed coordinate of y is divisible in R by its prescribed power of two. Divisibility means that the corresponding scalar equation has a solution in R. The theorem includes rings with zero divisors. [Mathematical derivation and full Smith factors](https://github.com/ebyrwa/pequalnp-proofs/blob/9dcf35a7ac69ff81f9f4a36a062113985c74b533/notes/data/pfaffian-number/signing-smith-form-and-precision/SMITH.md)

The theorem is `SigningLattice.original_matching_coordinates`. Its index n denotes n+1 boards. The source gives the complete local signing matrix C, the matching-coordinate change U and its inverse V, the diagonal matrix D, and integral matrices P,Q. It checks VU=I, UCP=D, and DQ=UC. Change of coefficient ring, Kronecker products, matrix multiplication and a diagonal solvability argument then give the statement for all positive lengths. The six one-board divisibility factors are 1,2,2,2,2,4. For a matching tensor on several boards, multiply the selected factors across those boards.

The list of integer lattice invariants after adjoining the target and the numerical precision transfer use the separate mathematical proof and verifiers linked above.

## Replay

Use Lean 4.36.0 and the pinned mathlib revision. Run these commands in this directory.

~~~text
lake update
lake exe cache get
lake build
~~~

The final axiom reports list propositional extensionality, classical choice and quotient soundness.
