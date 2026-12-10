# Grouped coefficient rank in characteristic three

Let Nₙ be the least number of signed determinants for the product of the permanents on n independent copies of K₃,₃ over F₃. In any formula on n+1 boards choose one board. Group terms that have the same normalized signing tuple on all other boards. Each group has a coefficient vector in F₃⁶ on the chosen board. Let W be the span of these vectors.

If dim(W) ≤ 4, the formula has at least **(14/5) Nₙ** terms. The same bound holds if dim(W) = 5 and W is different from the balanced hyperplane H = {v : Σvᵢ = 0}. If dim(W) ≤ 3, the lower bound is **3Nₙ**.

In particular, every five-board formula with at most 195 terms has W = H or W = F₃⁶ on every board. Every six-board formula with at most 509 terms satisfies the same conclusion. These thresholds use N₄ = 70 and N₅ ≥ 182. The two known 184-term formulas attain grouped rank five. The rank concerns vectors after grouping. Individual terms with the same tuple may have different chosen-board signings. [Four-board star construction](https://github.com/open-goat/pequalnp-proofs/discussions/153984) · [Five-board lower bound](https://github.com/ebyrwa/pequalnp-proofs/blob/4182899769bf0d155d6e929eeda5dd76f020af00/notes/data/pfaffian-number/five182/README.md) · [184-term formulas](https://github.com/ebyrwa/pequalnp-proofs/blob/1298c701799a96f64e8077cd98a22e85651071e0/notes/data/pfaffian-number/five-board-184-star-substitution/README.md)

The argument also applies to a gluing construction Σ xᵢ ⊗ Qᵢ with at most four four-board formulas Qᵢ and coefficient vectors xᵢ ∈ F₃⁶. Every grouped coefficient belongs to the span of the xᵢ. Such a construction needs at least 196 terms even when each tail receives its shortest one-board expansion.

## Proof

Write u = (1,1,1,1,1,1). Fixing one perfect matching on each remaining board expresses u as a linear combination of the grouped coefficients. Hence u ∈ W.

For nonzero y ∈ W, let d(y) be its minimum one-board length. This length is the distance from zero in the additive graph on F₃⁶ whose steps are the 32 oriented determinant matching vectors. A determinant matching vector has six signs and an odd number of negatives. The distance is unchanged under negation. Choose one representative y of each nonzero projective point in W.

Let mᵧ count the groups with coefficient ±y. The formula costs at least Σ d(y)mᵧ. Every linear functional f with f(u) = 1 sends the full formula to an n-board formula. It keeps precisely the groups with f(y) ≠ 0. Thus Σ_{f(y) ≠ 0} mᵧ ≥ Nₙ.

Set zᵧ = mᵧ/Nₙ and allow all zᵧ ≥ 0. Minimize Σ d(y)zᵧ subject to Σ_{f(y) ≠ 0} zᵧ ≥ 1 for each f. Its optimum λ(W) gives a lower bound λ(W)Nₙ. Feasible nonnegative dual weights a_f satisfy Σ_{f(y) ≠ 0} a_f ≤ d(y). Matching rational primal and dual objectives determine λ(W) exactly.

Every permutation of the six matching coordinates preserves u, the signed determinant dictionary and d(y). The verifier checks 46 subspace orbits. Their sizes exhaust the Gaussian binomial coefficient counting the subspaces of each dimension containing u. The table gives the exact fractional optimum and the number of labeled subspaces attaining it.

| Dimension | Exact value (number of subspaces) |
|---|---|
| 1 | 4 (1) |
| 2 | 3 (15), 7/2 (10), 4 (96) |
| 3 | 3 (515), 7/2 (290), 4 (405) |
| 4 | 14/5 (15), 17/6 (15), 3 (1000), 10/3 (100), 7/2 (80) |
| 5 | 5/2 (1), 14/5 (45), 17/6 (45), 3 (30) |
| 6 | 5/2 (1) |

The unique hyperplane at 5/2 is H. The table gives exact values for the fractional relaxation. Attainment by determinant formulas is a separate question.

## Counts of isolated terms

Call a term isolated on the chosen board if its signing tuple on the other boards occurs just once. Write L for the full formula length, B for its number of isolated terms with a balanced chosen-board label, and Bₑ for the number with a particular balanced projective label e. The following inequalities hold for every formula, including formulas with redundant terms.

- B ≥ 15Nₙ − 5L.
- 4Bₑ ≥ 21Nₙ − 8L for every balanced e.
- Bₑ + B𝒇 ≥ 8Nₙ − 3L for each pair of different balanced labels e, f.

| Formula length | Isolated balanced terms | Each balanced label | Each pair of balanced labels |
|---|---:|---:|---:|
| Five boards, 182 | ≥140 | ≥4 | ≥14 |
| Five boards, 183 | ≥135 | ≥2 | ≥11 |
| Five boards, 184 | ≥130 | ≥0 | ≥8 |
| Six boards, 456 | ≥450 | ≥44 | ≥88 |

Thus any five-board formula of length 182 or 183 has an isolated term of every balanced label on every board. At length 184 at least nine balanced labels occur this way. In a six-board formula of length 456, at most six terms on each board can fail to be both balanced and isolated.

For the first two inequalities, use the fifteen functionals qᵢⱼ having entries 1 at i,j and 2 elsewhere. Each sends u to 1. A grouped vector y is detected when a functional is nonzero on it. The unweighted count of detecting qᵢⱼ is at most 5d(y), except that a balanced one-term vector is detected six times. A group of k ≥ 2 original terms with this exceptional vector has 6 ≤ 5k. Thus only a single isolated balanced term can give one extra incidence. Summing the fifteen cuts gives the first inequality.

For a fixed balanced label e, give weight two to each of the six cuts that detect e and weight one to the other nine. The total weight is 21. The weight detecting y is at most 8d(y) except at ±e, where it is 12. If k ≥ 2, then 12 ≤ 8k. Thus only an isolated term of label e can add four incidences. This proves the second inequality.

For the last inequality, the checker supplies nonnegative cut weights of total 32. The weight detecting y is at most 12d(y) except at the two marked projective labels, where it is at most 16. A group with k ≥ 2 cannot add a surplus. Permuting the matching coordinates covers all 45 unordered pairs. Summing the weighted cuts gives 32Nₙ ≤ 12L + 4(Bₑ+B𝒇).

## Replay

Run the checker with Python 3.

~~~sh
python verify.py
python isolation.py
~~~

The checker uses the standard library. It rebuilds the signing distances, checks every permutation orbit, and verifies all 46 rational certificates. The second checker verifies the isolation inequalities on every grouped vector. Vector codes in the certificate are six base-three digits, with the first matching most significant.
