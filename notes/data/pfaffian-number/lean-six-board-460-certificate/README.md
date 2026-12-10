# A Lean kernel certificate for the 460-term six-board construction

The Lean theorem `Six460.six_board_identity` states that the sum of 460 signed determinant products has coefficient one modulo three at every matching tuple on six independent K₃,₃ boards. Each matching can be chosen independently from the six permutations. Distinct matching tuples give distinct monomials on independently weighted boards, so this certifies the 460-term upper bound. The matching lower bound is proved separately. [Witness construction and lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md)

Witness.lean contains the six edge masks of every term in the first published witness, the six matching edge triples, their permutation parities, and 36 packed sign columns. Certificate.lean computes each determinant sign from its three edge bits and permutation parity. A kernel-checked equality proves that each packed sign column is the base-four encoding of the corresponding 460 individual signs. The generator rewrites these literals from the ordinary text witness and can be audited separately.

A negative sign is encoded by the base-four digit one, and a positive sign by zero. Bitwise exclusive-or combines the six signs without carrying into another digit. The proof establishes that the packed natural number modulo three is the number of negative terms modulo three, because each power of four is one modulo three. Lean verifies that the combined number is divisible by three at all 46,656 matching tuples. The signed integer sum is 460 minus twice the number of negative terms, giving the stated result.

All finite checks use `decide +kernel`. The axiom report for the final theorem lists `propext`, `Classical.choice` and `Quot.sound`. It contains neither an admitted proof nor a native-evaluation axiom.

## Replay

The package pins Lean 4.36.0 and the Mathlib revision used in the proof. Run `lake exe cache get` after fetching the pinned dependency. Run `lake build` in the package directory. Run `python3 verify.py` to regenerate the Lean literals in a temporary directory and compare them byte for byte.
