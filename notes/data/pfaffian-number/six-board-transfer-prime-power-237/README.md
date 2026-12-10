# Modulo nine uses fewer terms than the reals from 237 boards onward

Let hₜ(n) be the minimum signed-determinant count for the unit target on n independent K₃,₃ boards modulo 3ᵗ. An explicit construction gives **h₂(n) strictly below the real minimum for every n≥237**. The previous sufficient threshold was 531. For each t≥2 a uniform sufficient condition is n≥ceil(1533(t−1)/5)−17. The table gives the sharper finite calculations. These are sufficient thresholds; the first actual separation may occur earlier. [Previous thresholds and globally corrected transfer](https://github.com/ebyrwa/pequalnp-proofs/blob/722a89b0c841af6e03511e639e77a48945dca9e3/notes/data/pfaffian-number/prime-power-global-correction/README.md)

| Modulus | 9 | 27 | 81 | 243 | 729 | 2,187 | 6,561 | 19,683 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Every board count from | 237 | 528 | 827 | 1,126 | 1,427 | 1,730 | 2,032 | 2,336 |

## An exact dyadic map with a sparse correction

Work over the dyadic rationals, which reduce modulo any power of three. Let u be the all-ones matching vector and B the ten balanced projective signings. Group the first 460-term six-board witness by its signing on board 2, using indices 0 through 5. The resulting row Yᵢ on the five output boards has 46 terms. Over F₃ the rule bᵢ↦Yᵢ defines a linear substitution taking u to u⊗⁵. Furthermore, it defines a linear map on the balanced hyperplane **over the dyadic rationals themselves**. The checker chooses a five-label dyadic basis and verifies the relations for all ten rows in all 7,776 matching coordinates over the integers. Extend T by setting T(z)=0 for one singleton z, oriented with exactly one negative entry. A coordinate permutation can match any required marked singleton to this z. [Six-board witnesses](https://github.com/ebyrwa/pequalnp-proofs/blob/fb0f4ab4c6475f1746ef813b650f693bf2790aa4/notes/data/pfaffian-number/six-board-exact-460/README.md) · [Field substitution](https://github.com/ebyrwa/pequalnp-proofs/blob/2540748b492600751bdbcad24956e8bf8b618467/notes/data/pfaffian-number/six-board-uniform-substitution-rate/README.md)

On output board j choose an oriented singleton zⱼ and set vⱼ=u−(3/2)zⱼ. Each vⱼ is balanced, since its coordinate sum is zero. The balanced tensor

    C = v₁ ⊗ v₂ ⊗ v₃ ⊗ v₄ ⊗ v₅ − T(u)

has a signed-word expansion with 633 terms at 3-adic valuation one, 1,568 at valuation two, 182 at valuation three and 149 at valuation four. The valuation of a coefficient counts its factors of three; its denominator is a power of two. The file digit.json supplies the frames, singleton choices and first digit as 633 balanced words. The checker subtracts three times that digit, expands the remaining tensor in the five product frames, and checks divisibility by nine and all counts. Terms from different parts can be counted separately.

The other part of u⊗⁵−T(u) is u⊗⁵−⊗ⱼvⱼ. Expand the product of u−(3/2)zⱼ. For each nonempty subset S of the five outputs, the corresponding term has coefficient of valuation |S|. It has the singleton zⱼ at each chosen position and u at the remaining positions. In an n-board formula the unpinned positions can join the prefix into a single (n−|S|)-board target.

## Why two counts suffice

For an available construction use H for a bound on the total terms. Use M for a bound on the number of balanced final terms in a construction whose final labels consist only of balanced signings and one fixed singleton. Each objective may choose its own formula. On the marked input T uses 46 terms for a balanced label and kills the fixed singleton. All retained outputs of these 46-term groups have balanced final label. Write Dₑ for the four nonzero correction counts above. For n≥5, the exact tensor identity gives the following constructive inequalities, omitting terms of precision at most zero.

    H(n,t) ≤ 46 M(n−4,t) + Σₑ Dₑ H(n−5,t−e)
                          + Σₛ binom(5,s) H(n−s,t−s).
    M(n,t) ≤ 46 M(n−4,t) + Σₑ Dₑ H(n−5,t−e)
                          + Σₛ binom(4,s) M(n−s,t−s).

In the last sum for M, subsets containing the marked output contribute zero balanced final terms. On every other subset choose a formula marked at that same free output, permuting boards as needed. Independently relabeling matching positions can fix the same final singleton in all pieces. The prefix multiplying a fully balanced correction needs only the total count. This argument does not require simultaneity of the two minima.

## A uniform bound in the precision

For an exact dyadic construction weight every term of valuation e by xᵉ. Put x=1/520, z=2.612823374, b=0.99925955 and A=1.575; all these numbers are exact rationals. Write y=x/z and D(x)=ΣDₑxᵉ. The verifier checks

    46b/z⁴ + D(x)/z⁵ + (1+y)⁵−1 ≤ 1,
    b[46/z⁴ + (1+y)⁴−1] + D(x)/z⁵ ≤ b.

The marked starting formulas on one through four boards have weighted total at most Azⁿ and weighted balanced count at most bAzⁿ. Induction with the same tensor identity gives these bounds on all board counts. Each term surviving modulo 3ᵗ weighs at least 520⁻⁽ᵗ⁻¹⁾. Compare the total with the published real lower bound 41,108(8/3)ⁿ⁻¹⁰ for n≥10. The two exact checks 520⁵(z/(8/3))¹⁵³³<1 and A((8/3)/z)¹⁷<41,108/(8/3)¹⁰ give the uniform threshold. [Real lower bound through ten boards](https://github.com/ebyrwa/pequalnp-proofs/blob/96ec201d6cd8fb1aa4a07bb8baac3dc08ccaa2d4/notes/data/pfaffian-number/independent-boards-five304-ten41108/README.md)

## The finite calculation

The verifier also uses the earlier marked 184-term map. Its ten balanced input groups have total length 184. The matching permutations fixing one singleton act transitively on all ten balanced labels. Averaging over those permutations gives a choice with raw integer cost at most floor(92M/5), with zero cost for the fixed singleton. All raw outputs are balanced. Its correction counts, including which terms end balanced, are regenerated by the bundled earlier calculation. The small dyadic seed formulas are checked directly on every matching tuple. For a seed of length N at the chosen precision and one marked board with s singleton occurrences, choose its most frequent singleton z, of multiplicity d. Each other oriented singleton differs from z by a difference of two balanced signings: swap their exceptional coordinates inside a balanced signing. Thus the projected balanced part costs at most N+s−2d. The remaining multiple of z can be retained with zero contribution to M. Tensor products of available smaller pieces give additional choices. [Dyadic four-, five- and six-board seeds](https://github.com/ebyrwa/pequalnp-proofs/blob/d1a9edd303505f5757ab9f378c3111db2d405680/notes/data/pfaffian-number/finite-walsh-154-534-1810/README.md) · [Three-board 45-term seed](https://github.com/ebyrwa/pequalnp-proofs/blob/a56b7fefeaa92dd09119ca7adf7028405b1ef222/notes/data/pfaffian-number/formula45.txt)

Run `python3 -B verify.py` with Python 3.10 or later and NumPy. The checker reconstructs the five-board correction, checks the old transfer, verifies the seed identities, and compares integer upper and lower bounds at every board count between each finite threshold and the uniform bound.
