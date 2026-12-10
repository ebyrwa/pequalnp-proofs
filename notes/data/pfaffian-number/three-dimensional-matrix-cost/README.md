# Three ternary matrix coefficient directions give exactly the scalar cost

Let v be a nonzero target and let D₁,…,Dₛ be a finite dictionary of vectors over F₃. Write H for the fewest dictionary terms in a scalar formula for v. Suppose a matrix formula represents the repeated target

    Σ Aᵢ ⊗ Dᵢ = I_d ⊗ v.

If the matrices Aᵢ span at most three dimensions over F₃, then **Σ rank(Aᵢ) ≥ dH**. Scalar coefficients times I_d attain equality. No commutation assumption is needed. In particular, a short matrix formula for a single K₃,₃ board in this class costs exactly **4d**. The same exact multiplication applies to the scalar minimum on any number of independent boards. A four-dimensional example below shows the limit of this statement for general dictionaries. [Repeated matrix targets on the signing dictionary](https://github.com/open-goat/pequalnp-proofs/discussions/153984) · [Ternary coefficient-space geometry](https://github.com/ebyrwa/pequalnp-proofs/blob/d4246e8326099244722938980bc56709a25fe492/notes/data/pfaffian-number/ternary-grouped-dimension-three/README.md)

## A weighted inequality on the ternary projective plane

Fix a point u in the thirteen-point projective plane PG(2,3). Give its points nonnegative weights mᵧ. Let Q be the smallest weight off any projective line avoiding u. Suppose nonnegative numbers zᵧ satisfy zᵤ=0 and Σ_{y∈L} zᵧ ≤ 1 on every rational projective line L. Then

    Σ mᵧ (1−zᵧ) ≥ Q.

Each point lies on a line, so zᵧ≤1. The term at u contributes its full weight to both sides. Remove this term. If the remaining Q is positive, divide the other weights by it. The resulting vector x is nonnegative and has weight at least one off each of the nine lines avoiding u.

The preceding grouped-dimension calculation showed that this polyhedron has 385 vertices in eight orbits. The bundled `vertices.py` reconstructs them by exact elimination. Its recession directions are nonnegative, so it suffices to check the inequality at those vertices. For each vertex x, the checker supplies nonnegative weights tᴸ on projective lines with

    Σ_{L containing y} tᴸ ≥ xᵧ,       Σ_L tᴸ ≤ Σᵧ xᵧ − 1.

Multiplying the line inequalities by these weights gives Σ xᵧzᵧ ≤ Σ xᵧ−1. The eight remaining masses Σ xᵧ−Σ tᴸ are 1, 1, 1, 3/2, 21/20, 1, 4/3 and 16/15. This proves the claim.

## Factor the determinant

The coefficient span contains I_d: apply any functional on the right that takes v to one. Choose a linear parametrization M(x,y,z)=xA+yB+zI_d of the span, taking u=(0,0,1) to I_d. If the span has dimension less than three, use a zero matrix for each missing basis member and choose the coefficient coordinates in a fixed complementary parameter subspace.

For each nonzero Aᵢ let pᵢ be its projective parameter and count one occurrence at pᵢ. Overall signs can be absorbed in the right dictionary coefficient. Every rational line avoiding u defines a functional on the coefficient span, normalized at I_d, by restricting the line's linear equation to the chosen parameter subspace. Applying it to the matrix formula gives a scalar formula for v. Thus the number of occurrences off that line is at least H.

The homogeneous determinant F(x,y,z)=det M(x,y,z) has degree d and F(u)=1. At any point p its order of vanishing is at least d−rank M(p). To see this, use constant row and column operations to make the last d−rank M(p) rows zero at p. Each term in the determinant has that many vanishing local factors.

Factor off every linear factor defined over F₃, with its full multiplicity. These factors all define lines avoiding u. A single such factor contributes

    Σᵢ (1−ord_{pᵢ}(factor)) ≥ H

by the scalar cut just proved.

Let R be the remaining homogeneous polynomial. If it has positive degree e, put zₚ=ordₚ(R)/e. No rational line is a component of R. Restrict R to any rational projective line. This gives a nonzero binary form of degree e. At each rational point on that line its univariate zero multiplicity is at least the order of the original plane polynomial. The multiplicities across the line therefore sum to at most e. Also R(u)≠0. The weighted inequality gives

    Σᵢ (e−ord_{pᵢ} R) ≥ eH.

A constant remainder contributes zero to both sides. Vanishing orders add under multiplication, and the component degrees sum to d. Adding these bounds gives Σᵢ (d−ord_{pᵢ} F) ≥ dH. Since rank(Aᵢ) ≥ d−ord_{pᵢ} F, the matrix-rank claim follows.

## A four-dimensional counterexample for general dictionaries

Let M₁,…,M₁₆ be the sixteen projective rank-one 2×2 ternary matrices. They are the products a bᵀ as a,b range independently over the four projective directions in F₃². Let Φ map the ith coordinate vector of F₃¹⁶ to Mᵢ. It is onto the four-dimensional matrix space, since the four matrix units occur.

Let S=Φ⁻¹(span I₂). On S let Dᵢ be the ith coordinate functional, and define v by Φ(w)=v(w)I₂. A scalar formula for v is exactly a list of coefficients f(Mᵢ), where f is a matrix functional with f(I₂)=1. Indeed its coefficient row must vanish on ker Φ and hence factors through Φ. Conversely every such f agrees with v on S.

A nonzero matrix functional evaluates on a bᵀ as a bilinear form in a,b. At rank one it vanishes on seven positions, one row and one column of the 4×4 grid. At rank two it vanishes on four positions. A rank-one coordinate functional takes I₂ to one, so the scalar minimum is nine. On the other hand Σ Mᵢ ⊗ Dᵢ = I₂ ⊗ v by the definition of S. Its rank cost is sixteen, below the doubled scalar cost eighteen.

## Replay

Run `python -B verify.py` with Python 3. The checker uses the standard library. It rebuilds all 385 vertices, verifies the eight rational covers, and checks the scalar minimum in the four-dimensional example.
