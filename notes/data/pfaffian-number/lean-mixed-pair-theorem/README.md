# A Lean proof of the mixed-pair bound on ternary signings

Over the field of three elements, a bilinear functional which hits a pair of balanced signing labels hits at least sixteen mixed pairs. A mixed pair uses a balanced signing on one board and a singleton signing on the other. The theorem applies to every matrix of matching coefficients. This is the two-board counting step behind the sparse-layer theorem. [Mathematical proof and applications](https://github.com/ebyrwa/pequalnp-proofs/blob/673c8d8949d7a14f1cadeed70f9e86acbd58b283/notes/data/pfaffian-number/sparse-joint-cut-equivalence/README.md)

The file [MixedPairs.lean](MixedPairs.lean) proves a general result for ten-by-ten binary arrays. Its hypotheses give the counts required on each row and column that has a balanced hit. Three ingredients are checked in Lean. The number of balanced hits is at most the product of the active row and column counts, each of those counts is between four and ten, and the summed row and column inequalities force sixteen mixed hits.

The file [TernaryPairs.lean](TernaryPairs.lean) lists the actual ten balanced and six singleton projective signings, with first matching coefficient one. It checks the local support condition for all 729 ternary covectors by kernel computation. Applying the array theorem to an arbitrary bilinear matching form gives `JointCutPairs.ternaryMixedPair`. No assumptions about its coefficient matrix are required beyond having some nonzero balanced-pair evaluation.

The [kernel record](kernel.log) lists only the standard Lean axioms. Use Lean 4.36.0 and the pinned mathlib revision in the package. After installing the dependency, run `lake build`.
