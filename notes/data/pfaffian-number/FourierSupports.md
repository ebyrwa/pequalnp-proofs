# Signed determinants as a partial Fourier extension

Write \(D=\{0,1,2,4,8,15\}\) inside the four-dimensional binary vector space, identifying integers with their four bits. Give the point 15 sign \(-1\) and the other five points sign \(+1\). Call this sign function \(f\). The minimum number of signed determinants for \(n\) independent boards, over the reals, is precisely the minimum Walsh Fourier sparsity of any extension of \(f^{\otimes n}\) from \(D^n\) to \((\mathbb F_2^4)^n\). The extension may take arbitrary real values. The same correspondence works over any field of characteristic other than two.

Indeed, restricting the sixteen characters \(x\mapsto(-1)^{a\cdot x}\) to \(D\) gives exactly the normalized determinant columns after multiplying the last coordinate by \(-1\) and ordering the four unit vectors by their bit positions. That last sign turns the permanent target into \(f\). Every chosen Fourier coefficient is a coefficient of one signed determinant and conversely. Every list of characters and coefficients specifies its own extension.

## What happens at the smallest affine dimension

For two boards, the smallest possible affine dimension of the frequency support is four. For three boards it is six. Over the reals, a formula with frequency support in an affine space of that dimension must use **all 16 or all 64 frequencies**, respectively. In characteristic three the corresponding minimal counts within those spaces are 10 and 40. In particular a 45-term real formula on three boards, and any optimal 28-term ternary formula, must use at least seven independent parity coordinates after an affine frequency shift.

To see the restriction, fix an affine frequency space \(b+U\) and put \(H=U^\perp\). On each coset of \(H\), the extension times the character with frequency \(b\) must be constant. The fifteen nonzero differences between pairs of points of \(D\) are distinct. The change of sign between the two points with difference \(h\) is \((-1)^{t(h)}\), where \(t(h)\) is one exactly when the bit weight of \(h\) is three or four. Set \(t(0)=0\). Every vector \(h\) in the full product is a difference of two promised inputs. Thus admissibility of \(H\) is exactly the condition that \(\sum_i t(h_i)\) be a linear form on \(H\). Its linear value fixes the twist by \(b\); another choice of twist only permutes Fourier frequencies.

The Python replay enumerates the candidate orthogonal spaces of dimensions four and six, respectively. In the three-board enumeration, choose a basis for \(H\) and view its three projections as linear maps on six bits. First put the image of the first two projections in normal form. Independent permutations of their six promise points preserve the test up to addition of a linear form. The program enumerates every subspace of the first eight bits up to these actions and board exchange. Extend its displayed basis to six vectors by padding with zeros. On the third axis enumerate the 29,359 sequences of six images up to its independent coordinate permutations, and retain maps making the sum of the three pointwise phases linear and the combined map injective. The two-board calculation uses the first two projections alone.

For each candidate, the promised inputs meet **every** coset of \(H\), so the twisted extension on the quotient is completely determined. Its possible spectra are as follows. Numerators are absolute values before division by the quotient size.

| Boards | Quotient size | Nonzero integer Walsh numerators |
| --- | ---: | --- |
| 2 | 16 | sixteen 4s, or ten 2s and six 6s |
| 3 | 64 | sixty-four 8s, or forty 4s and twenty-four 12s |

A smaller frequency space could be enlarged to the dimension just checked. Its size would be at most eight or 32, which is too small even after reduction modulo three. Products of the one-board four-character quadratic extension attain dimensions four and six. The two-copy optimum of thirteen over the reals therefore needs at least five parity coordinates. The canonical thirteen-term formula attains five.

## A Boolean restriction with exact minimum 52

Suppose a real-valued extension is required to be Boolean, with values in \(\{-1,+1\}\), and that a single affine parity test selects between two quadratic sign functions. On three boards this model has **minimum Fourier sparsity 52**. The unrestricted formula currently uses at most 45.

For a quadratic sign function on a binary vector space, the nonzero Fourier coefficients lie on an affine space of size \(2^r\) and have absolute value \(2^{-r/2}\), with \(r\) the even rank of the polar bilinear form. This follows by squaring the transform: its autocorrelation vanishes off the radical, and on the radical it is the sign of a linear form times the size of the space.

Write \(S_0,S_1\) for the spectra on the two halves selected by the test, using common coordinates on those parallel hyperplanes, and \(I=|S_0\cap S_1|\). The two possible frequencies extending a frequency on the hyperplane carry half the sum and half the difference of the corresponding coefficients. When the two ranks differ, the full sparsity is \(2(|S_0|+|S_1|-I)\). When they agree it is \(4|S_0|-3I\). An affine intersection has size zero or a power of two. These expressions attain no integer from 41 through 51. For equal rank four the possible sizes are 16, 40, 52, 58, 61 and 64. Unequal ranks at most four give at most 40, while maximum rank at least six gives at least 64. The [unrestricted lower bound of 41](https://github.com/ebyrwa/pequalnp-proofs/blob/e8c63530f7439f6a095411ff0f2675f293bf618b/notes/data/pfaffian-number/fortyone/README.md) therefore gives 52 in this model.

For attainment, the canonical two-board 13-term formula extends to a Boolean function on eight bits. On each half of the parity test with mask 204, its sign bit has algebraic degree two. The check evaluates all 256 inputs and computes the two algebraic normal forms by binary Möbius inversion. Multiply by the one-board function \((-1)^{x_0x_1}\), which agrees with the required sign at all six promised points and has four Walsh frequencies. Its variables are disjoint from the first eight. Each half remains quadratic and the product has exactly \(13\cdot4=52\) frequencies.

Run the two included standard-library programs with Python 3.10 or newer. The affine enumeration uses exact binary arithmetic. The second program checks the Boolean upper witness.