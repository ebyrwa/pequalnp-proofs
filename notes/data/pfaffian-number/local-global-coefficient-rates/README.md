# Local coefficient rings determine the asymptotic signed determinant count

Let R be a nonzero commutative ring with identity in which two is invertible. Write h_R(n) for the least number of signed determinant products representing the permanent on n independent K₃,₃ boards, and H_R for its per-board exponential rate. Then

$$
       H_R=\max_{\mathfrak m\text{ maximal in }R} H_{R_{\mathfrak m}} .
$$

The local terms on the right have only three arithmetic forms. This gives a classification of the rate in terms of standard coefficient rings, even when R has zero divisors or infinitely many maximal ideals.

| Local ring | Rate |
|---|---|
| Residue field of characteristic zero | H_Q |
| Local ring of characteristic zero and residue characteristic p>0 | H_(Z_(p)) |
| Local ring of positive characteristic p^a | H_(F_p) |

Here Z_(p) consists of rationals with denominator prime to p. For example, a finite ring of odd characteristic m has rate max_{p dividing m} H_(F_p). In contrast, the countable product of all Z/3^t has rate H_(Z_(3)) ≥ 8/3. Every individual factor and every nonempty finite product of those factors has rate H_(F₃) < 2.637457. [Finite support stabilization and the separated limits](https://github.com/ebyrwa/pequalnp-proofs/blob/8ae7a9db980ed0a27086b363c74685772c9c70c9/notes/data/pfaffian-number/localized-rates-and-precision-limits/README.md)

## From local formulas to a single global rate

A dyadic four-term one-board formula ensures finite counts. Products of formulas give submultiplicativity, so H_R = inf_n h_R(n)^(1/n). Any formula can be localized at each maximal ideal, giving one inequality.

Let S be the supremum of the local rates and fix a real number b>S. For each maximal ideal m choose a block size d_m and a formula with k_m < b^(d_m) terms over R_m. Clearing its finitely many denominators and then the finitely many coordinate discrepancies gives a formula over R for f_m times the d_m-board target, where f_m is outside m. The last clearing step matters in a ring with zero divisors: a coordinate equality in R_m means that some element outside m annihilates the difference in R.

The family of all these f_m generates the unit ideal. Otherwise a maximal ideal containing them would also contain its own f_m. An expression for one uses a finite subfamily, say f₁,…,f_s. Choose a common multiple D of the corresponding block sizes d_i. On n=kD boards, tensoring each scaled block gives a formula with at most k_i^(n/d_i) < b^n terms for f_i^(n/d_i) times the target. The powers still generate the unit ideal, since every maximal ideal is prime. A linear combination of the s formulas therefore yields a formula for the target with fewer than s b^n terms. Taking roots along multiples of D gives H_R ≤ b, and letting b decrease gives H_R ≤ S. The file Patch.lean checks the step that puts the unscaled target in the span of the combined supports.

The supremum is attained. For any fixed b the set of maximal ideals with H_(R_m)<b is open. The same denominator-clearing argument supplies an open neighborhood, the complement of the maximal ideals containing f_m, where the chosen block works. If the supremum were never attained, these open sets for b<S would cover the space of maximal ideals. This space is quasi-compact by the unit-ideal argument above. A finite subcover would put every local rate below a single b<S, contradicting the definition of S.

## Identifying a local rate

Fix a support of determinant terms. Its coefficient equations form an integer matrix. Smith normal form changes rows and columns by invertible integer transformations, so the resulting scalar equations can be checked in any coefficient ring. A zero row requires its integer target entry to vanish in that ring.

In a local ring with residue characteristic zero every nonzero integer is a unit. The ring contains Q, and a rational linear system has the same solvability there as over Q.

In residue characteristic p, integers prime to p are units. The characteristic of the local ring is either zero or p^a for some a≥1. In a nonzero diagonal equation with nonzero integer right-hand side one can remove units to obtain p^e x=p^j. If the right side is zero the equation has the zero solution. If j≥e the equation also has a solution. In the remaining case j<e, the equality would give p^j(1−p^(e−j)x)=0. The parenthesized factor is a unit since p belongs to the maximal ideal. This is impossible whenever p^j is nonzero. The zero rows impose exactly the condition given by the characteristic. Thus every fixed support in mixed characteristic works exactly when it works over Z_(p); in characteristic p^a it works exactly when it works over Z/p^a. The previously proved lifting theorem gives H_(Z/p^a)=H_(F_p). This proves the table. [Prime-power lifting theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/867928a73d60277fd1fbbf59efa3e44c414480ef/notes/data/pfaffian-number/board-coefficient-growth/README.md)

For a ring of odd characteristic m the possible residue characteristics are exactly the primes dividing m. Indeed, each such p is a nonunit, since otherwise the characteristic would divide m/p. The local formula therefore gives the stated maximum. In the infinite product example, a fixed support works precisely when it works in every component. The high-precision stabilization theorem identifies this with solvability on the same support over Z_(3). This proves even pointwise equality of the two term counts for each n.

The result also covers the project's other admissible coefficient rings. The earlier existence criterion is 2∈4R. If 2=4x, the element e=2x satisfies e²=e. The component eR has two invertible, and the complementary component (1−e)R has two equal to zero. In characteristic two each determinant equals the permanent. The rate of a finite product of nonzero rings is the maximum of the component rates, since component formulas may be combined using the component idempotents and at most the sum of their lengths. Zero components can be omitted. [Coefficient-ring existence criterion and finite examples](https://github.com/open-goat/pequalnp-proofs/discussions/156264)

## Checking the algebraic patch

The Lean theorem is stated for a submodule of an arbitrary module over a commutative ring. It applies to the span of the signing columns on the common number of boards. The arithmetic classification and rate arguments are given above.

Use Lean 4.36.0 and the pinned mathlib revision. Run these commands in this directory.

~~~text
lake update
lake exe cache get
lake build
~~~
