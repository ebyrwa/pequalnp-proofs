# The three-board lower bound of 42 holds in every prime characteristic above 378

The earlier three-board lifting argument reduced a 41-term field formula to an equation in a tensor product of rational subspaces. The full real proof shows that this equation cannot have a rational solution. This supplement bounds an integer obstruction by 378. Thus the unrestricted interval is 42 through 45 in every characteristic p>378, as well as in characteristic zero. The smallest included prime is 379.

This supplement uses the unrestricted three-board proof, its actual margin files, and the earlier prime-transfer appendix with the bound 1,128. It uses the same normalized signings and the same 13-, 14- and 15-term classifications. The starting two-board lower bound is due to Priyanshu Pant and Ranveer Singh.

## Check the unrestricted margin reduction in finite characteristic

The real bridge verifies 9,167 scalar no-solution claims and 3,951 joint no-solution claims. Test those same claims in all characteristics p>31 simultaneously. For every candidate short-cut assignment, record the greatest common divisor of the integer differences between two assigned values and the integer covector tests for its free source labels. Any compatible prime must divide this integer. Zero allows every characteristic. During propagation remove factors at most 31 from this running divisor. One rules out all primes under consideration. Integer covectors annihilating the free-label signing columns continue to annihilate them after reduction in the field. The rational annihilator need not be a complete modular annihilator for this necessary condition.

Two ordinary 13-cuts that force opposite signs on a nonzero aggregate cannot coexist above characteristic 31. Each such aggregate has magnitude at most nine, since a 13-cut has eight singleton-pair terms and one extra weight unit. All other count and sign restrictions use the field-valid short-slice classifications. The modular code returns a conservative unresolved result if it reaches a search budget. Every recorded exclusion is confirmed for every p>31, with no unresolved requests. Thus the same 57 unrestricted histograms suffice here.

## Sum the fixed and free component bounds

Use the notation from the prime-transfer proof. There are at most t=11 unknown weights after lifting the ordinary 13-cuts and all single positions on ordinary 14-cuts. If the residual tensor dimension exceeds one, t≤10. Its possible dimensions are 0, 1, 2, 4 and 8. The previous integer lift makes all short equations exact for p>340. The following bounds use this lift only for p>378.

Write W for a weight in eighth units. In a fixed component with a unary equation, the lifted value at a root has |2W|≤8. Orient the remaining vertices along a spanning tree. Each edge of the tree increases the bound on |2W| by at most four. The sum of distances to the root is at most m(m−1)/2 on m vertices. Indeed, sorting vertices by increasing distance bounds their distances by 0 through m−1. This yields a total at most 2m²+6m in this component.

If a fixed component has a sign-reversing cycle of length c≥2, use the cycle as the root set. Each cycle vertex has |2W|≤2c. The sum of distances to the cycle is at most (m−c)(m−c+1)/2. Therefore the total is at most 2cm+2(m−c)(m−c+1)≤2m². A nonintegral weight can occur only in a component with such a cycle. If at least one weight is nonintegral, let b be the total number of fixed vertices and c₀≥2 the size of one component with a nonintegral weight. The total over all fixed vertices is at most 2c₀²+2(b−c₀)²+6(b−c₀)≤2b². With only integral weights the bound is 2b²+6b. We can divide the eventual integer obstruction by two in the integral case.

Suppose m other vertices lie in r free components. Translating their oriented weights to a median bounds the total doubled absolute weights in a component of size z by 4 floor(z²/4). The sum of these bounds is at most 4 floor((m−r+1)²/4) when r>0. This follows by moving a vertex from a smaller nonsingleton component to a larger one. There is no free contribution when r=0. Because the free directions are independent over the rationals and do not contain the residual, r is strictly less than the residual dimension.

## Separate the residual using small integer coordinates

With residual dimension two or four, the earlier lookup gives a separating integer covector with maximum absolute coordinate one. Dimension one uses a single coordinate. In dimension eight the bound was two. Here a second lookup shows that the bound is one whenever there are at most five independent free directions.

Throughout the lookup the dictionary is the 27 products of the three two-coordinate vectors (1,0), (0,1) and (1,−1). Enumerate its independent subsets of at most six elements. For each one, collect the 795 previously enumerated primitive hyperplane normals that vanish on it and have maximum absolute coordinate one. Test whether they span its rational annihilator. A successful rank computation modulo 101 is sufficient to establish the rational lower bound. To detect independence of the selected dictionary columns, use both 101 and 103. Hadamard's inequality bounds any minor of order at most six by 512, below 101·103. Thus a rationally independent set passes at least one of these two independence tests.

For ranks zero through five the numbers of independent subsets are 1, 27, 351, 2,898, 16,821 and 71,334. Every one has a complete set of small separating normals. At rank six the test leaves 224 subsets unresolved, so use the earlier bound of two for every rank at least six. If there are no free components, any nonzero coordinate can be used.

Let v be the chosen separating covector. The tensor-coordinate maps send every original signing column to a signed unit. The target contributes at most 16 to the sum of absolute values of the doubled residual. Each of the 41−t weights fixed immediately by a short cut contributes at most four. Add the fixed and free component bounds and multiply by the bound on the maximum absolute coordinate of v. Divide by two if all the lifts are integral. The pairing with the residual is then a nonzero integer that must vanish modulo p. For dimensions 1, 2, 4 and 8, the largest possible bounds on its magnitude are 378, 340, 340 and 344. Dimension zero already gives a rational solution, which is impossible. Consequently p≤378 for every prospective counterexample.

## Replay

Use Python 3.10 or later and a C++20 compiler.

1. Run the full real proof with `python -B replay.py --work PATH`.
2. Open a terminal in this supplement's directory.
3. Run `python -B verify.py PATH/unrestricted`.
4. Check that the last line starts with `PASS`.

The first command must run from the real proof's directory. The verifier rebuilds both modular programs and checks the exact unrestricted inputs against the shared hint list. Python and C++ require only their standard libraries.
