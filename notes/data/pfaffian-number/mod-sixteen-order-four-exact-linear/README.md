# Four times the permanent on independent boards modulo sixteen

For every positive number `n` of independent copies of the complete bipartite graph K₃,₃, the minimum number of products of signed determinants that represent **four times the product of the permanents** over ℤ/16 is **2n+2**. Every formula has at least 2n+2 coefficients that are nonzero modulo four. The same results hold for the scalar 12 by negation.

The upper bound scales the earlier project result [Twice the permanent modulo eight](https://github.com/ebyrwa/pequalnp-proofs/blob/ca053b27492538a681e80e02a587e751d8f8f96b/notes/data/pfaffian-number/mod-eight-twice-permanent-exact-linear/README.md). The lower bound allows all coefficients in ℤ/16. Its new step is an independent-transversal argument for boards whose matching masks have zero Gram matrix modulo four.

## Matching equations

Normalize each signing so that its first of six matching signs is positive. Absorb the overall sign into the coefficient. Every signing has an odd number of negative matching signs. Conversely, every such sign pattern is admissible. In fact, flipping an edge toggles exactly two matching signs. Those pairs form the edges of a connected graph on the six permutations (the three even permutations joined to the three odd ones). Edge toggles therefore span all even changes to the determinant sign pattern.

Let `c_j` be the coefficient of term `j`, and let `J` denote the all-ones mask of the terms. For board `i`, its six masks record which terms are negative at each matching. One mask is zero, and their coordinatewise XOR is `J`. Write `W(x)=Σ_j c_j x_j` for a binary mask `x`. A product of masks denotes coordinatewise multiplication.

The constant matching tuple gives `W(J)=4 mod 16`. Mixed differences of one, two and three matchings on distinct boards give respectively

```
W(x) = 0 mod 8,    W(xy) = 0 mod 4,    W(xyz) = 0 mod 2.
```

These follow by expanding the product of the chosen signs `1−2x_j`. For a single board with masks `x₁,…,x₆`, the integer expansion of their XOR gives

```
W(J) = Σ_a W(x_a) − 2 Σ_{a<b} W(x_a x_b) + 4 Σ_{a<b<c} W(x_a x_b x_c)  mod 8.
```

## The bound with at least one odd coefficient

Work over `R=ℤ/4`. Retain the `k` positions where `c_j` is nonzero in `R`. On `Rᵏ` use the symmetric form `B(x,y)=Σ_j c_j x_j y_j`. Dropping the other positions preserves this form. The preceding XOR identity still uses all positions. The matching masks from different boards are mutually orthogonal for `B`. Every matching mask has `B(x,x)=B(x,J)=0`, and `B(J,J)=0`.

Call a board exceptional when its six masks have zero Gram matrix for `B`. Let `e` be the number of exceptional boards. Each exceptional board has some three masks whose intersection has odd weight `W(xyz)`. This follows from the XOR identity since `W(J)=4 mod 8` and all its linear and quadratic contributions vanish modulo eight.

Restrict the exceptional masks to the positions `O` with odd coefficients. Work in the binary vector space on `O`, and adjoin the nonzero vector `J_O`. Their span `V` is totally isotropic for the ordinary dot product. Indeed, internal products on an exceptional board vanish, cross-board products vanish, and the vector `J_O` pairs to zero with all these vectors and itself. On `V/⟨J_O⟩`, the rule `T(x,y,z)=Σ_{j∈O} x_j y_j z_j` defines an alternating trilinear form. Repeating an argument reduces it to a zero dot product. Inserting `J_O` also reduces it to a zero dot product.

Let `U_i` be the image of exceptional board `i` in this quotient. The restriction of `T` to each `U_i` is nonzero by the odd intersection. It vanishes on vectors from three distinct boards by the mixed matching equation and trilinearity. Write `d=dim(V/⟨J_O⟩)`. The next lemma gives `d≥e`.

**Transversal lemma.** Suppose each subspace in a finite family has a nonzero restriction of an alternating trilinear form, and the form vanishes on vectors from any three distinct members. For every subfamily, the dimension of its sum is at least its size.

For the proof, suppose some subfamily violates this inequality. Choose an inclusion-minimal such subfamily with `s` members. Every proper part satisfies the independent-representative criterion below. In particular, all but one member admit `s−1` linearly independent representatives. These vectors span the whole subfamily because its dimension is less than `s`. The form vanishes on any three distinct basis vectors because their members are distinct, and on any repeated basis vectors by alternation. It therefore vanishes on the whole subfamily, a contradiction.

Here the independent-representative criterion says that a family admits one linearly independent vector from each subspace if every subfamily spans at least its size. A short induction proves sufficiency. For a tight nonempty proper subfamily, first select its representatives by induction. They span its sum. In the quotient by that sum, the remaining family still satisfies the dimension inequalities, so apply induction again. If there is no tight nonempty proper subfamily, choose a nonzero vector from the last subspace and pass to its quotient. All nonempty subfamilies of the remaining family had a spare dimension, so induction applies. A one-member family is immediate.

Return to `Rᵏ`. Take `J` and `d` exceptional matching masks giving a basis modulo `J_O` on the odd positions. Their span `L` is totally isotropic for `B`. The `m=d+1` rows of the pairing map `v ↦ (B(l_1,v),…,B(l_m,v))` are independent modulo two. Their restrictions there are precisely the independent vectors just chosen on the odd positions. An `m×m` minor is odd, so it is a unit in `R`. The kernel `H=Lᵖᵉʳᵖ` is consequently a free direct summand of rank `k−m`. The `m` vectors of `L` are also linearly independent modulo two inside `H` (their images in the ambient binary space are independent). They extend to an `R`-basis of `H` by the same unit-minor argument. The induced form on `H/L` thus acts on a free module of rank `k−2m`.

All matching masks of the other `n−e` boards lie in `H`. Their full Gram matrix after projection to `H/L` is block diagonal, one nonzero block for each such board. Every block needs at least two generators for its column image over `R`. Indeed, two matching masks have nonzero pairing `a` and zero self-pairings. On the corresponding rows and columns the matrix is `[[0,a],[a,0]]`. The projected image contains `aR⊕aR`, which has two independent elements of order two. A cyclic `R`-module cannot contain this subgroup. Minimal generator counts add for direct sums over `R`, since they equal the binary dimension of the quotient by twice the module. Thus the block diagonal image needs at least `2(n−e)` generators.

This same Gram map factors through `H/L`. Its image needs at most `k−2m` generators. To see the bound, a submodule of `Rᵗ` has at most `t` generators by diagonal reduction over `ℤ/4`, and taking an image preserves this upper bound. We conclude

```
k ≥ 2(d+1) + 2(n−e) ≥ 2n+2.
```

## The all-even case

Divide the coefficients by two to get a formula for two modulo eight. On the odd positions of the divided coefficients, call their number `p`, the masks have even weight and cross-board masks are orthogonal. Here `W(J)=2 mod 8`, and each unary weight vanishes modulo four. The XOR expansion modulo four forces an odd within-board pair on every board. In particular `p>0`, and `p` is even by the constant equation. Each board gives a nondegenerate binary plane in the even-weight space modulo its all-ones radical. These mutually orthogonal planes lie in dimension `p−2`, so `p≥2n+2`. Precisely these positions in the original formula had coefficients equal to two modulo four.

## Attainment and replay

Use `2n+2` positions and let `a_j` be `+1` at `n+2` positions and `−1` at `n` positions. On the even-weight binary subspace set `q(v)=Σ_j a_j v_j/2 mod 2`. It satisfies `q(v+w)=q(v)+q(w)+v·w` and `q(J)=1`. Every class modulo `J` has one lift with `q=0`. The quotient is a symplectic space of dimension `2n`. For each of its `n` mutually orthogonal symplectic pairs take the zero lifts `x,y` and put `z=x+y+J`. Use the six masks `(0,x,y,z,0,0)`. These XOR to `J`, each has `q=0`, and masks from different pairs are orthogonal. With coefficients `2a_j`, expansion of the signs gives the constant four modulo sixteen, as required. In particular all three types of mixed matching equations hold.

Run `python3 -B verify.py`. The program checks every matching coefficient through six boards. It also checks the masks and the weighted matching equations through forty boards, and tests the lower-bound algebra on the three-dimensional binary cube. The general lower bound is the proof above.
