# Every set of up to eight signed terms is rigid in the two 184-term witnesses

Take either published 184-term representation of five independent K₃,₃ permanents over F₃. Choose any t of its signed terms, 1≤t≤8. Their sum needs t terms and its only signed representation of length t is the chosen set, up to reordering and orientation of individual signed determinants. The replacement may use any of the sixteen projective signings on every board. In particular, any different minimum five-board formula can agree with either witness on at most **175 complete signed terms**. This result describes the neighborhood of the two specified witnesses. [Witnesses and exact five-board minimum](https://github.com/ebyrwa/pequalnp-proofs/blob/057e55d5a2a32efe232e39177b528d85db8c96e8/notes/data/pfaffian-number/five-board-exact-184/README.md)

The same assertion holds over every characteristic-three field. Existence of a representation on a fixed support is solvability of a linear system with all entries in F₃. Such a system is consistent over an extension field exactly when it is consistent over F₃. A support of minimum length has independent columns and hence unique coefficients.

## Reduce an exchange to a connected relation

Suppose a different representation used at most as many terms as a chosen subset. Combine repeated projective words on the replacement side and cancel matching signed terms from both sides. Treat the remaining old and negated new terms as a multiset of nonzero product tensors whose sum is zero. Split it into components whose linear spans form a direct sum and which have no further such splitting. Each component sums to zero by itself. At least one component contains t old terms and at most t new terms for some 1≤t≤8. Terms on the same projective word with opposite coefficients across the proposed exchange are allowed in this argument. A single old term has only its own one-term representation, so a nontrivial component has t≥2.

The dimension of the span of this component is at most 2t−1. For any grouping of the five axes into factors, the Lovitz–Petrov splitting theorem gives a lower bound of 1+Σ(dⱼ−1) for a connected multiset, where dⱼ is the span dimension on grouped factor j. The old terms alone give lower bounds on the dⱼ. Thus it suffices to examine old subsets with Σ(dⱼ−1)≤2t−2 in every grouping used below. [Benjamin Lovitz and Fedor Petrov, Theorem 4](https://arxiv.org/html/2103.15633#S1.SS2)

The verifier reads all five signs from every supplied mask tuple using the determinant expansion. It checks 36 signed symmetries of each whole witness and uses them to reduce first-axis cases. For each individual axis the linear span of the observed labels determines a flat, the set of all ten balanced labels lying in that span. The code enumerates these flats from all 1,024 label subsets. It intersects their supports among the 184 terms, visiting every possibility within the dimension budget. For each resulting subset, it also applies the same bound after merging any one or any two disjoint pairs of axes. All ranks are computed modulo three.

## Close a full-rank split

For a partition of the boards into two and three, flatten the tensor to a matrix. If both sets of old factors are independent, this matrix has rank t. Every competing representation of length at most t would use exactly t terms and its two sets of factors would span the actual column and row spaces. The old factors are balanced, so these spaces lie in tensor powers of the one-board coordinate-sum-zero hyperplane H. A nonzero product in such a space has every constituent in H. This excludes singleton signings on a constrained side. If either true space contains only the t original projective dictionary atoms, its basis is fixed. Contracting against its dual basis uniquely recovers the other factors and coefficients.

For the quick version of this test, the program applies a fixed linear projection from 125 to 25 coordinates on the three-board side. It certifies a case only if the projected old factors still have rank t and exactly t dictionary atoms lie in their projected span. A member of the true span would necessarily be a member of the projected span. The two-board side uses all 25 coordinates in H⊗H. The deterministic choice of projection affects only the number of cases sent to the next stage.

The remaining subsets are grouped by explicit signed equivalences. Every accepted equivalence exhibits a permutation of the old terms, a permutation of the five axes, and five permutations of the six matching coordinates that produce the specified signs. The fingerprints used to find possible equivalences supply no proof of equality by themselves.

## Exact tests for the remaining subsets

Write u for the all-ones matching vector. For the balanced hyperplane use a basis dⱼ=b/2+2eⱼ for j=1,…,5, where b=(1,−1,−1,−1,−1,−1) and eⱼ is a unit coordinate after the first position. Each normalized balanced column with positive coordinates 0,i,j is dᵢ+dⱼ. The five dⱼ are independent and belong to H. Thus an edge of K₅ represents the corresponding balanced column exactly, and products of edge incidences give coordinates in tensor powers of H.

If one or more flattenings have rank t, use the old independent factors as coordinate bases. The residual matrix in those bases is D=diag(s₁,…,sₜ), where sⱼ∈{1,−1} is the old coefficient. If (xᵢ,yᵢ) is a term of a replacement basis with coefficient aᵢ, then xᵢᵀD⁻¹yⱼ is zero for i≠j and equals aᵢ⁻¹ for i=j. Here D⁻¹=D, and every nonzero field element equals its inverse. The program lists all dictionary atoms on each side in the true spaces and keeps only terms with compatible diagonal values in all full-rank flattenings. Two terms are adjacent in the search graph when both off-diagonal pairings vanish in every such flattening. An exact clique search with a greedy coloring upper bound tests for any other t-term basis.

In the other surviving cases a flattening has rank r=t−1. A representation of length at most r+1 must have at least one side spanned exactly by its matrix space. Indeed, if both factor matrices had rank r+1, their product with invertible coefficient matrix would have rank r+1. The program takes both possible sides on every such split, and joins the resulting label restrictions. Uncovered axes retain all sixteen signings. On a constrained side it chooses every possible independent r-element basis from the permitted projected labels and computes the opposite vector sums in that basis. With at most r+1 terms it suffices to try a single signed term per basis label, one basis label split into two terms, or one further dependent label contributing one signed term. The verifier checks every returned representation against the full matching tensor and requires that the original one be recovered.

| Witness | Residual subsets at t=8 after the flat and closure tests | Signed symmetry classes | Handled by full matrix rank | Handled at rank seven |
|---|---:|---:|---:|---:|
| five184-0 | 1,881 | 76 | 14 | 62 |
| five184-12 | 2,929 | 21 | 0 | 21 |

The verifier also exhausts every smaller t. Every final class has only the original signed representation.

## Replay

Use Linux with Python 3.10 or later, NumPy and a C++17 compiler. Run `python3 -B verify.py` in this directory. It reconstructs the candidates from the two supplied mask files, checks the symmetry certificates, and prints counts for each subset size.
