# Exact two-site exchange counts for minimum order-four supports

Let n≥2 and m=2n+2. Consider a shortest signing support for an admissible order-four scalar on n independently weighted K₃,₃ boards. On each board normalize signs so the three repeated matching coordinates have positive sign. Each of the other three matchings has a negative mask, the set of term positions at which that matching has negative sign. Let t count those masks of size two over all boards.

**Exactly 3t other minimum supports can be reached by replacing two sites.** No minimum support admits a one-site exchange. The smallest possible two-site degree is zero. The largest is 3 floor(2m/3). Among uniformly chosen labeled supports with any fixed menus, the mean two-site degree is

    9n binom(m,2) / (2^(m−1)−2).

The same mean holds across all menus. The fraction of supports admitting any exchange of at most three sites tends to zero. Thus, for a fraction tending to one, the smallest possible exchange replaces exactly four sites, even if all matching menus may change.

## Which pair can change?

Write the four distinct negative masks of one board as 0,X,Y,Z, with X+Y+Z=J in binary arithmetic and J the all-ones vector on the m positions. X,Y,Z have positive even weight, and their classes modulo J are the three nonzero points of the board plane. Their pairwise dot products equal one. Different board planes are orthogonal and form a direct sum. The six differences between the four mask types are X,Y,Z and their complements. These are six distinct vectors. [Support structure](https://github.com/ebyrwa/pequalnp-proofs/blob/3b54d0557a8739c91147d0e81fa67dbac116f4bb/notes/data/pfaffian-number/order-four-two-symplectic-simplices/README.md)

Delete two term positions K. Any changed repeated triple requires two distinct old mask types to agree off K. Their nonzero even difference must equal K itself. This can occur at only one board because the board planes are independent, and for only one pair of mask types on that board. If two singleton matchings coincide off K, that coincidence supplies only two matching coordinates. They cannot form a new repeated triple. Thus the collision must occur between the old repeated pattern 0 and a singleton pattern equal to K. Exactly four matching coordinates then agree off K. Their four possible triples consist of the original triple and three new ones.

Each of the three new choices works: interchange that singleton matching with one of the three repeated coordinates. Precisely the two sites in K leave the old menu. In each new menu there is at most one completion because two different supports there cannot both retain m−2 common sites. Indeed the [fixed-menu exchange theorem](https://github.com/ebyrwa/pequalnp-proofs/blob/7651f2399128844e6b985d8788f6efa411161d87/notes/data/pfaffian-number/order-four-four-site-exchange-connectivity/README.md) requires at least four new sites. Different removed pairs or new menus give different neighbors, proving the degree formula. Deleting only one position cannot support a nonzero even difference or a fixed-menu move.

## Extremes

Regard a two-position mask as an edge on the m term positions. Edges from different boards are disjoint: they are orthogonal and cannot coincide modulo J. On the same board two edges meet in exactly one position. All three of X,Y,Z cannot be edges. Three pairwise intersecting distinct edges are a triangle or a three-edge star, whose XOR has weight zero or four, whereas J has weight at least six.

A board with two edges therefore uses three positions. A board with one uses two. This gives t≤floor(2m/3). To attain it, take floor(m/3) disjoint triples of positions and in each choose two edges with a common endpoint. If there are two positions left over, use them as another edge on a further board. There are enough boards because m=2n+2 and n≥2. Each edge pair spans a symplectic plane modulo J, the planes are mutually orthogonal, and the remaining edge, when present, gives a nonzero isotropic vector in their orthogonal complement. Extend them to a symplectic basis of the even-weight space modulo J. In each used plane choose the two edge lifts as actual masks X,Y, and set Z=J+X+Y. For the extra edge, choose it as one mask. These lift choices give a valid minimum support by the support matrix test. This attains the bound.

For an example with no edges, start with any ordered decomposition into planes. For each of the three nonzero classes per plane, a pair of complementary lifts contains at most one weight-two lift for m≥6. If at most two classes admit edge lifts, choose their longer complements and use the remaining lift freedom to ensure X+Y+Z=J. If all three admit edge lifts, the first two edges meet once. Their XOR is an edge and is the unique edge lift of the third class. Thus the three edge representatives form a triangle and their three complements have XOR J. This makes all actual negative masks free of edges simultaneously.

## The average and the smallest typical move

For fixed menus, the uniform distribution on unordered supports is obtained by ordering the m positions, choosing a uniform ordered symplectic basis in the even-weight space modulo J, and uniformly choosing a lift for each of its 2n entries. These choices are exactly the matrices satisfying the support test, and every support has m! orderings. By symplectic symmetry each of the three nonzero classes on a board is uniform on the nonzero quotient vectors. Each corresponding actual mask is uniform on its two lifts. Thus it is uniform on all 2^(m−1)−2 even vectors distinct from zero and J. Exactly binom(m,2) of these have weight two. Summing over 3n masks and multiplying by three gives the stated mean. The same distribution holds for each choice of the repeated triples.

For any move with at most three replaced positions, the old and new menus must differ, since a fixed-menu move requires four. Some nonzero difference of old matching patterns within a board must therefore be supported on those positions. Its weight must be two. Each of the six differences per board is uniform on the same set of nontrivial even vectors, since the six masks are the three just counted and their complements. By the union bound the fraction of supports admitting any such move is at most

    6n binom(m,2) / (2^(m−1)−2).

This tends to zero. Every support admits a four-site move within its fixed menu.

Run `python3 -B verify.py`. On two boards it compares the exact degree formula with direct four-site-intersection tests on all 6,400 labeled supports. On three boards it visits all 2,304 supports in one fixed menu. Their two-site degrees 0,3,6,9,12,15 occur respectively 234,666,756,324,162,162 times, with mean six. This agrees with the independently enumerated [three-board neighbor tables](https://github.com/ebyrwa/pequalnp-proofs/blob/619e1de8c93f5717d0d0a2991075f31cb820db3c/notes/data/pfaffian-number/three-board-minimum-support-neighbors-all-menus/README.md).
