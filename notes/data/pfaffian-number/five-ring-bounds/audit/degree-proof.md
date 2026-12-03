# Integer design exclusions for four and five boards

Let \(R\) be a commutative ring in which two is a unit. Write \(r\) for the scalar multiplying the product of permanents of independent \(K_{3,3}\) boards. The previously established three-board lower bound is 41 when \(3r\ne0\). The four-board lower bound is 109 under the same condition, and the universal four-board lower bound is 70 when \(2^4r\ne0\). The argument below uses those results as inputs.

The conclusions are

| Hypothesis | Four boards | Five boards |
|---|---:|---:|
| \(3r\ne0\) | at least 109 | at least **286** |
| \(9r\ne0\) | at least **111** | at least **298** |

## The design of sixteen cuts

Label the six matching coordinates by the vertices of \(K_6\). Negating a whole signing column has no effect on its cut support. The sixteen signing columns are the six singleton columns, with one sign different from the other five, and the ten balanced columns indexed by partitions of the vertices into unordered triples.

Take the all-ones covector and the fifteen covectors with a minus sign at the two endpoints of one edge and plus signs elsewhere. Their target values are six and two, respectively. The all-ones cut consists of the six singleton columns. The cut indexed by an edge contains its two endpoint singleton columns. Indeed the dot product with a singleton whose exceptional coordinate is at an endpoint is \(\pm4\), and it is zero otherwise. On a balanced column the dot product is minus twice the sum of the two endpoint signs, so the edge cut contains the balanced column exactly when its endpoints belong to the same triple.

Consequently every cut contains six columns. An ordinary edge is internal to exactly four triple partitions, since the third vertex in its triple has four choices. Every singleton belongs to its five incident edge cuts and to the all-ones cut. Every balanced column belongs to its six internal edge cuts. Each pair of distinct columns belongs to exactly two common cuts. For two singletons these are their joining edge and the all-ones cut. For a singleton and a partition they are the two edges from that vertex within its triple. For distinct partitions their four intersection cells have sizes \(2,1,1,2\) in some order, giving two shared internal edges.

Let \(A\) be the cut-by-column incidence matrix, \(x\) the sixteen whole-term multiplicities on one board, and \(k=\sum_i x_i\). For cut lower bounds \(d_b\), the integer excesses \(e_b=(Ax)_b-d_b\) are nonnegative. The preceding design gives

\[
\sum_b e_b=6k-\sum_b d_b,\qquad A^\top A=4I+2J,\qquad
(A^\top e)_i\equiv 2k-(A^\top d)_i\pmod4.
\]

These inequalities count original terms before any contraction merges projected signings or kills a coefficient. Each contracted expression must still have the appropriate lower bound.

## Excluding 285 terms when \(3r\ne0\)

On five boards each ordinary cut leaves target \(2r\), with \(3(2r)\ne0\); thus it requires at least 109 terms. The all-ones cut leaves \(6r\ne0\), so it requires at least 70. Summation gives \(k\ge285\).

At \(k=285\) the total excess is five. Each singleton column has point excess \(570-(5\cdot109+70)\equiv3\pmod4\), hence precisely three. Let \(y\) be the excess on the all-ones cut. The total excess on the six singleton columns is both 18 and \(6y+2(5-y)\). Thus \(y=2\). Only three ordinary excess units remain. Each balanced column must have excess \(570-6\cdot109\equiv0\pmod4\), and can receive at most three. All balanced excesses are therefore zero. The three ordinary units contribute twelve balanced incidences, a contradiction.

## Excluding 110 terms on four boards and 296 on five when \(9r\ne0\)

On four boards the targets \(2r\) and \(6r\) both have nonzero triple: multiplication by two is invertible and \(9r\ne0\). All sixteen cuts require 41 terms. The design gives \(k\ge110\). At 110, the slack is four and each of the sixteen columns must receive \(220-6\cdot41\equiv2\pmod4\). This requires at least 32 incidences. Four slack units supply only 24. Thus four boards require at least 111 terms.

On five boards the ordinary target \(2r\) satisfies \(9(2r)\ne0\), so it requires 111 four-board terms. The all-ones target \(6r\) satisfies \(3(6r)\ne0\), so it requires 109. Summation gives \(k\ge296\). At 296 the slack is two. Each of the ten balanced columns must receive \(592-6\cdot111\equiv2\pmod4\), demanding at least twenty incidences. Two units supply only twelve.

## Excluding 297 terms

At \(k=297\), the total excess is eight. Let \(y\) be the all-ones-cut excess and regard the other fifteen excesses as multiplicities \(m_{ij}\) of the edges of \(K_6\). Their total is \(n=8-y\). A singleton vertex receives excess \(y+\deg(i)\), which is \(594-(5\cdot111+109)\equiv2\pmod4\). Therefore all six degrees are \(2-y\pmod4\).

For a three-vertex subset \(T\), let \(E(T)\) count its internal edges with multiplicity. The corresponding balanced column requires its total \(E(T)+E(T^c)\) to be \(594-6\cdot111\equiv0\pmod4\). The number of crossing edges is \(\sum_{i\in T}\deg(i)-2E(T)\), so

\[
0\equiv n-\sum_{i\in T}\deg(i)+2E(T)
  \equiv 2+2y+2E(T)\pmod4.
\]

Every triangle thus contains \(c=1+y\pmod2\) odd edges modulo two. Write \(a_{ij}=m_{ij}\pmod2\). Fix vertex zero, take \(t_0=0\), and set \(t_i=a_{0i}+c\) for \(i\ne0\), all in \(\mathbb F_2\). Applying the triangle condition to \(0,i,j\) gives \(a_{ij}=c+t_i+t_j\); the same formula holds on edges incident to zero by construction. Summing the formula over the five neighbors gives \(\deg(i)\equiv c+\sum_jt_j\pmod2\). Since \(\deg(i)\equiv y\pmod2\), the number of vertices with \(t_i=1\) is odd. Complementing all the bits has no effect on \(a\), so the two parts have sizes \(1+5\) or \(3+3\).

* If \(y\) is even, \(c=1\). The odd edges form the two cliques inside the parts. The \(1+5\) split would need ten edges, whereas \(n\le8\). For the \(3+3\) split the two triangles use six edges and give every vertex degree two. The number of edges beyond this parity pattern is \(2-y\), a nonnegative even number. If \(y=2\), no additions are possible and the required degree residue is zero. If \(y=0\), the two extra copies must both lie on one edge to preserve every edge parity. Its endpoints then have degree four, violating the required residue two.
* If \(y\) is odd, \(c=0\). The odd edges form the complete cut between the parts. The \(3+3\) split would need nine edges, whereas \(n\le7\). The other split is a five-edge star. Its degrees are one modulo four, including degree five at its center. The excess beyond the star is \(3-y\), a nonnegative even number. If \(y=3\), the required degree residue is three and no additions are possible. If \(y=1\), the two extra copies must again double one edge, changing both endpoint residues from one to three.

This excludes 297 and proves the bound of 298.

## Transfer when \(2=4a\)

Let \(e=2a\). Then \(e^2=e\), the ring splits as \(eR\times(1-e)R\), two has inverse \(ea\) in \(eR\), and \(2(1-e)=0\). Restricting a formula to \(eR\) preserves its target with scalar \(er\) and cannot increase its length. The exact conditions transferring the two lower bounds are \(6r\ne0\) and \(18r\ne0\) in the original ring. Indeed \(6r\) and \(18r\) have zero complementary component; on \(eR\) their nonvanishing is equivalent to that of \(3er\) and \(9er\), respectively. For the unscaled target take \(r=1\). Bare \(3r\ne0\) or \(9r\ne0\) in the original ring would not suffice. For example, in \(\mathbb F_2\times\mathbb F_3\) the scalar \((1,0)\) needs one term.

When an upper formula for \(er\) has nonempty support, it extends to the original ring on that support. On the second factor every signing has the permanent matching vector, so put complementary coefficient \((1-e)r\) on any one term and zero on the rest.

