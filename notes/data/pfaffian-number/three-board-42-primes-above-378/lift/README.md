# The three-board lower bound transfers to primes greater than 1,128

Assume the real three-board length-41 exclusion and its unrestricted margin bridge. Then three independently weighted K₃,₃ boards require at least **42** signed-determinant products over every field of prime characteristic p>1,128. The rational 45-term witness still gives the upper bound. The argument uses an integer lift of the raw 13- and 14-term contractions. It permits arbitrary elements of the field as coefficients. [Earlier 41-term lower bound and exact short-slice weights](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md) · [15-term weight profiles](https://github.com/ebyrwa/pequalnp-proofs/blob/36c8f58540f87066149be6d1b6d680d94ab5b60f/notes/data/pfaffian-number/fifteen/README.md)

## The margin bridge

A field formula of length 41 is minimal by the earlier field lower bound. Its support columns are linearly independent both in the field and over the rationals. The first part of the unrestricted margin bridge uses only the published field-valid counts. On the later source-axis tests, the only field-sensitive checks compare fixed integer weights or apply integer covectors to eliminate arbitrary source weights. Let nᵢ count source occurrences whose two opposite labels are singleton. Every fixed aggregate at label i has absolute value at most 3nᵢ. Two fixed aggregates differ by at most 246. After subtracting the fixed contributions, each coordinate of the residual has magnitude at most 18+3·41=141. The program enumerates all 65,536 masks of free labels using the bridge's integer elimination. Every resulting covector that annihilates the free labels has sum of absolute coordinates at most eight. Each tested integer pairing has magnitude at most 1,128. At p>1,128, every integer inequality of those two kinds that excludes a real case also excludes it over the field. The same 57 histograms and 587,980 rooted triples therefore suffice.

## Lift the short slices

Write W=8c in the field. An ordinary six-label design cut has contraction value two on the target and ±4 on each retained signing label. At mass 13, every projected position occurs once and its weight is ±1 or ±2 in W units. If a 41-term field formula existed, every term seen by an ordinary 13-cut would have such a residue. Lift this residue to the corresponding signed integer.

At mass 14, either fourteen distinct positions occur or one position occurs twice. Cancellation of the repeated position would contradict the two-board minimum of thirteen. All merged weights come from the rational 13- and 14-term classifications and have magnitude at most two in W units. Use each such projected position as an equation. A singleton position fixes one weight. A repeated position gives an equation ±Wᵢ±Wⱼ=k with |k|≤2. After substituting any term already lifted from a 13-cut, a remaining unary equation has a right-hand side of magnitude at most four.

There are t remaining weights. Make a graph on these t vertices with the two-term equations as edges. Unary equations mark fixed vertices. Let a connected component have m vertices. In a component with a unary equation, choose one such vertex and propagate along a spanning tree. Every edge changes an oriented value by at most two. The lifted weights are integers with |2Wᵢ|≤4(m+1). In a component without a unary equation, a sign-reversing cycle can fix the root value. A simple such cycle of length c, including a possible two-edge cycle, gives |2Wᵢ|≤2c at any vertex on the cycle. Propagating to the other vertices gives |2Wᵢ|≤4m. These weights are half-integers. All equations in these fixed components hold exactly. Indeed, their doubled discrepancies are integers congruent to zero modulo p and have magnitude at most 8m+12≤340.

In each remaining component all cycles preserve the root sign and there is no unary equation. Choose vertex signs σᵢ so that every edge equation becomes a difference after orienting the weights by σᵢ. Lift the root to zero and propagate the differences. Any unused edge has integer discrepancy congruent to zero in the field. Its magnitude is at most 4m, hence it holds exactly. All solutions in this component differ by one common parameter times the signs σᵢ. Choose the parameter so a median of the oriented lifted values is zero. Consecutive distinct values differ by at most two because the component is connected by such steps. The sum of |2Wᵢ| is at most 4 floor(m²/4). This follows by sorting the m values and summing their distances from a median. Call such a component free.

Let W⁰ be the chosen lifts. For each free component, let Q be the signed sum of its original tensor columns, with signs σᵢ. Put F=16u⊗u⊗u−Σ2W⁰ᵢaᵢ⊗bᵢ⊗cᵢ. The tensor F and every Q vanish under every ordinary short contraction used above on every axis. For F, each merged position has its prescribed rational weight and the complete rational short formula gives the prescribed target. For Q, every contracted position has zero homogeneous sum. The field equation makes F a field-linear combination of the reductions of the integer Q columns. A rational expression for F in the Q columns would give a rational formula of at most 41 terms, which the real theorem excludes.

## Bound the remaining rank test

On each board let K be the common rational kernel of the ordinary design covectors of mass 13 or 14. The residuals lie in K₁⊗K₂⊗K₃ by linear algebra in each factor. Let d be its dimension. The replay enumerates the actual covectors for each raw margin and computes exact rational ranks.

| d | Rooted triples | Maximum t |
|---:|---:|---:|
| 0 | 568,246 | 6 |
| 1 | 17,503 | 11 |
| 2 | 1,823 | 10 |
| 4 | 378 | 10 |
| 8 | 30 | 10 |

For this bound, immediately lift every term occurring alone in a projected position on an ordinary 14-cut, as well as every term on a 13-cut. All have magnitude at most two. Thus the unknown terms on a given 14-cut number at most two, since the slice can have only one repeated projected position. On each board, distribute unknown counts up to the raw multiplicities, avoiding all ordinary 13-cuts and placing at most two on each 14-cut. The program maximizes the sum of these counts. Use the smallest of the three maxima for each rooted triple. When d=0, F=0 over the rationals, already a contradiction.

Each local K has dimension one or two when d>0. For dimension one, choose a matching coordinate whose restriction to K is nonzero. At each of the six margins with dimension two, exactly two active signing labels are missed by every ordinary 13- or 14-cut. Their columns, a and b, form a basis of K. Choose the first matching coordinate and one coordinate where a and b differ. Their half-sum and half-difference, in the appropriate order, map a and b to the two positive coordinate unit vectors. Every signing column maps to a signed unit vector, and the local target has a unit image. These maps give an injection on the rational residual tensor space. Their denominators are powers of two, so the same maps act on the field equation.

### Directions of the free components

Fix a two-dimensional board. Among active labels missed by the 13-cuts, every ordinary 14-cut contains at most two labels. The program checks this directly. Group labels together if they can be linked by such a cut, taking the transitive closure. Every graph edge changes just one board label and comes from a short cut. A free component therefore stays within one of these label groups on the chosen board. For fixed labels on the other two boards its signed coefficients at the source labels belong to {−1,0,1}, since the original support has distinct triples. They satisfy every homogeneous 14-cut equation. The replay checks every group and its homogeneous space. Its dimension is at most one, and each nonzero signed fiber maps to one of ±a, ±b, ±(a−b). Thus the image of an entire component lies in one of these three lines on this board. On a one-dimensional board the line is already fixed.

In the local coordinates above, every nonzero Q therefore points in a direction from the dictionary {e₁,e₂,e₁−e₂} on each two-dimensional board, tensored across the boards. A one-dimensional board supplies just a scalar. Each Q is an integer vector because it is a signed sum of transformed signing columns. Its scalar multiplier of the primitive dictionary direction is an integer. Distinct free components have independent Q columns over the rationals, since their supports are disjoint subsets of the independent original support. The argument below only requires the integer direction.

Since F lies outside the rational span of the Q columns, extend their span to a rational hyperplane spanned by dictionary directions and still avoiding F. To see this, quotient by the current span. If the quotient dimension exceeds one, some dictionary direction is independent of the image of F, because the dictionary spans the whole space. Append it and continue. With one, two or three two-dimensional boards, enumerate all hyperplanes spanned by d−1 independent dictionary directions. For each one compute its primitive integer normal using all signed maximal minors and their greatest common divisor. There are 3, 15 and 795 distinct hyperplanes, respectively. Their primitive normals have maximum absolute coordinate 1, 1 and 2. Hence some integer covector v annihilates all the Q and has v·F a nonzero integer. Over the field the same pairing is zero.

### Size of the nonzero pairing

If there is no free component, choose a single nonzero coordinate of F. The sum of absolute coordinates of F is at most 16+4(41−t)+4t(t+1). The known terms each have magnitude at most two, all signing vectors became signed units, and the fixed component bounds sum to at most 4t(t+1). Using t≤11 gives 664.

If there is a free component, independence and F outside the span imply d≥2 and t≤10. Let m be the total number of vertices in free components. Their aggregate contribution to the sum of absolute coordinates of F is bounded by 4 floor(m²/4), by the median bound for each component. The fixed components contribute at most 4(t−m)(t−m+1). Include the target and the 41−t known terms as before. The largest bound for 1≤m≤t≤10 is 500. Multiplying by the maximum absolute coordinate of v gives |v·F|≤1,000. Thus every possible field-only obstruction would require p≤1,000 after the margin bridge. The bridge bound of 1,128 proves the stated transfer.

## Replay

Use Python 3.10 or later and a C++20 compiler. The program uses the standard libraries.

1. Open a terminal in this directory.
2. Run `python -B verify.py`.
3. Check that the final line starts with `PASS`.

The supplied margin file is identical to the one in the full real proof. That proof verifies coverage by regenerating the unrestricted margins. This appendix depends on that result.
