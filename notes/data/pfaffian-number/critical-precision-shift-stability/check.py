"""Verify the one-step factors and the numerical unconditional gap."""
from fractions import Fraction as F
from math import comb


def atom(n,q,j):
    return F(comb(n,j)*(q-1)**(n-j),q**n)


if __name__=="__main__":
    for q in (6,16):
        for n in range(1,80):
            for j in range(1,n):
                assert atom(n,q,j-1)/atom(n,q,j)==F((q-1)*j,n-j+1)
                assert atom(n-1,q,j)/atom(n,q,j)==F(q*(n-j),(q-1)*n)
    value=41064*F(3,8)**10
    print("Exact ten-board normalized lower bound",value)
    print("Decimal",float(value))
    assert value>F(2258,1000)
