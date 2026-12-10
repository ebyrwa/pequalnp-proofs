"""Check the uniform precision slope, including the leading constant."""
from fractions import Fraction as F
from carry import transfer, starters

D = 695
X = F(1,D)
Z = F(2641312858,10**9)
B = F(8,3)
A = F(153,100)
W = [8623635897460,9851075875055,9860558844890,9836675128608,
     10776574612732,10776667963541,10750013796176,9801395988575,
     9804311247426,9836086140203,83004505335]

def main():
    Q,carry = transfer()
    seeds,_ = starters()
    a = [sum(X**e*c for (e,k),c in carry.items() if k==j) for j in range(11)]
    total = sum(W)
    # Coordinatewise supersolution of the inhomogeneous telescope.
    for j in range(11):
        assert sum(W[i]*Q[i][j] for i in range(11))/Z**3 + total*a[j]/Z**4 <= W[j]
    assert D*(Z/B)**685 < 1
    assert A*(B/Z)**40 < F(41046)/B**10
    # Each candidate is an exact dyadic formula. Its weighted mass is an upper bound
    # before identical words are combined. Independently minimize the scalar source.
    scalar = {0:F(1)}
    states = {}
    for n in range(1,32):
        options=[]
        if n in seeds:
            options.append(tuple(sum(X**e*c for (k,e),c in seeds[n].items() if k==j)
                                 for j in range(11)))
        if n>=4:
            for v in states[n-3]:
                options.append(tuple(sum(v[i]*Q[i][j] for i in range(11)) + scalar[n-4]*a[j]
                                     for j in range(11)))
        states[n]=options
        scalar[n]=min(map(sum,options))
        if n>=28:
            assert any(all(v[j] <= A*Z**n*W[j]/total for j in range(11)) for v in options)
    print("Integer and fractional checks passed.")
    print("For t>=2, n>=685(t-1)-40 implies strict separation from real formulas.")

if __name__ == "__main__":
    main()
