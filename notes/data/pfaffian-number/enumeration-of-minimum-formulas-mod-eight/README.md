# Number of shortest formulas for twice the permanent modulo eight

On `n≥1` independent K₃,₃ boards, the number of normalized shortest signed-determinant formulas for twice the product of the permanents over `ℤ/8` is

```
                   4^(2n+1) · 20^n · |Sp(2n,2)|
             Nₙ = ──────────────────────────────── ,
                              (2n+2)!

        |Sp(2n,2)| = 2^(n²) · ∏_{i=1}^n (2^(2i)−1).
```

The board labels and the six matching labels on each board are fixed. Each signed determinant has positive first matching coefficient. Distinct edge signings that give the same determinant count once. The summands are unordered. The ring coefficients are part of the formula; there is no quotient by matching symmetries, coefficient rescaling, or permutations of boards. The count for the scalar six is the same by negation.

| Boards | Number of formulas |
| ---: | ---: |
| 1 | 320 |
| 2 | 409,600 |
| 3 | 4,718,592,000 |
| 4 | 547,608,330,240,000 |
| 5 | 695,331,153,405,542,400,000 |

## Counting labeled summands

Index the `k=2n+2` summands. In a minimum formula, all coefficients `c_j` are odd and sum to two modulo eight. There are `4^(k−1)` coefficient vectors: the first `k−1` odd residues are free and the last is forced to an odd residue.

On the even-weight space `E` of `F₂ᵏ`, write `J` for the vector of ones and `q(v)=Σ_j c_j v_j/2 mod 2`. The radical of the dot product on `E` is `⟨J⟩`, and `q(J)=1`, so each class modulo `J` has one lift with `q=0`. The quotient is a `2n`-dimensional symplectic space. By the [minimum-formula structure theorem](../order-four-minimum-coefficients-and-signings/README.md), a formula is equivalent to an ordered decomposition of this quotient into `n` orthogonal symplectic planes, together with matching masks on each board. Each board's four possible masks are the unique zero lifts of its four plane classes. They occur with multiplicities `3,1,1,1`. Conversely every such decomposition and assignment gives a minimum formula for the chosen coefficients.

There are `|Sp(2n,2)|/6^n` decompositions. To see this, choose an ordered symplectic basis. In dimension `2i` its first basis vector can be any of `2^(2i)−1` nonzero vectors. Its partner has `2^(2i−1)` choices with dot product one. Continue in their orthogonal complement. This yields the displayed group order, and each fixed ordered list of planes has six choices of ordered symplectic basis per plane.

At a given board the first matching must have mask zero. If zero occurs three times, distribute the two remaining zeros and the three different nonzero masks among the last five matching slots in `5!/2!=60` ways. If a nonzero mask occurs three times, choose it in three ways and place the remaining five masks in `5!/3!=20` ways. This gives `60+3·20=120` choices on each board. Multiplying the three factors gives `4^(2n+1)20^n |Sp(2n,2)|` labeled formulas.

## Forgetting term order

Two identical normalized signing tuples could be combined, producing a formula shorter than the minimum. Thus every formula uses distinct tuples and each unordered formula has exactly `k!` distinct labelings. Conversely, for fixed summand labels the coefficient vector is read from the formula, each board's observed masks determine its plane, and its assignment to the six matching slots is specified. This proves the formula for `Nₙ`.

## Counting the signing supports

Every minimum support has exactly `2^k` modulo-eight coefficient assignments. Fix one assignment `c`. Every other assignment has `c'_j=c_j+2a_j` with `a_j∈ℤ/4`, because all the coefficients are odd. Equality of the constant values requires `Σ a_j=0 mod 4`. Comparing the one-board matching values then requires `a mod 2` to be orthogonal to all matching masks. Those masks span `E`: every plane class occurs on its board and `J` is the XOR of its masks. Thus all entries of `a` have the same parity. Conversely, that parity condition makes the change zero on every even-weight total mask, and the sum condition fixes the constant value. For each of the two possible common parities, precisely `2^(k−1)` assignments satisfy the sum condition. This gives the claimed `2^k`.

It follows that the number of distinct signing supports is

```
                2^(k−2) · 20^n · |Sp(2n,2)| / k! .
```

The first two values are 20 and 6,400.

## Every finite coefficient ring

Let `r` have additive order four in a finite commutative ring `R`. Assume `2r∈4R`, the existence condition. Put `T={a∈R : 2a=0}` and `b=|T∩2R|`. With the same conventions for matchings and term order, the number of minimum formulas is

```
        (b/2) · (2|T|)^(k−1) · 20^n · |Sp(2n,2)| / k! .
```

By the structure theorem, the doubled coefficients have the form `2c_j=ε_j d`, with `ε_j=±1` and `d∈2R` satisfying `2d=2r`. The possible `d` form a nonempty coset of `T∩2R`. There are `b/2` pairs `{d,−d}` because all have order four. Choose one `d` per pair. Exactly half the `2^k` sign sequences satisfy `Σ ε_j=2 mod 4`: reversing the first sign switches the two possible even residues. For each such sequence choose lifts of its first `k−1` coefficients in `|T|^(k−1)` ways, then use `Σ c_j=r` to fix the last. Its doubled value is correct by the sign-sum condition. The corresponding plane quadratic form only uses the signs `ε_j`, so the same ordered planes and the same `120` matching assignments per board complete the count.

These rings all realize precisely the same minimum signing supports. Projecting an order-four formula to a suitable cyclic factor gives its modulo-eight support. Conversely lift a modulo-eight formula with the scaling and order-two correction of the [order-four existence theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/8f29468d3830a0e0738cd0b9343e8960011d67b5/notes/data/pfaffian-number/order-four-all-rings-exact-linear/README.md). A support fixes the two color classes of coefficients up to their global exchange: for every pair of positions the realized total mask is their pair or its complement according to the two colors. Fixing the color of the first position thus fixes the sign sequence. Each of the `b` choices of `d=2c_1` allows `|T|^(k−1)` coefficient assignments. For example in `ℤ/8 × ℤ/2` at target `(2,1)`, the number of formulas is `2^(k−1)` times its modulo-eight value, giving 2,560 on one board.

Run `python3 -B verify.py`. It counts the one-board formulas directly from the six matching equations, independently enumerates the symplectic decompositions through three boards, and checks the finite-ring examples.
