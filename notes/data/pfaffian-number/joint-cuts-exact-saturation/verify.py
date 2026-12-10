"""Check the inverse design, the high-precision weights, and the pair inequalities."""
from fractions import Fraction as F
from itertools import product
from math import comb


def design():
    signs = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2]
    rows = [v for v in product((1, -1), repeat=6) if v.count(-1) in (0, 2)]
    dot = lambda a, b: sum(x*y for x,y in zip(a,b))
    A = [[int(dot(f, c) != 0) for c in signs] for f in rows]
    assert len(A) == len(A[0]) == 16
    assert all(sum(row) == 6 for row in A)
    assert all(dot(u,v) == 2+4*(u==v) for u in A for v in A)
    inv = [[(F(A[j][i])-F(1,3))/4 for j in range(16)] for i in range(16)]
    assert all(sum(A[i][l]*inv[l][j] for l in range(16)) == (i==j)
               for i in range(16) for j in range(16))
    special = rows.index((1,)*6)
    for i,c in enumerate(signs):
        assert sum(inv[i]) == F(1,6)
        assert 6*inv[i][special] == (1 if sum(c) else F(-1,2))
    # Aligned singleton columns are 1 except for a unique -1. On balanced c,
    # the coordinates in this basis are -c/2.
    singles = [tuple(1-2*(i==j) for i in range(6)) for j in range(6)]
    for c in signs:
        if not sum(c):
            assert all(sum(-F(c[j],2)*singles[j][i] for j in range(6)) == c[i] for i in range(6))
    print("Checked the exact inverse design and the balanced-to-singleton basis conversion.")


def g(b, d):
    return 1-F(-1,2)**b*sum(comb(b,i)*(-3)**i for i in range(min(b,d)+1))


def check_rows(n,t):
    r = min(t-1,n)
    weight = [sum(comb(b,h)*F(-1,2)**h*F(3,2)**(b-h)
                  for h in range(min(b,r-(n-b))+1)) for b in range(n+1)]
    for j in range(n+1):
        v = sum(comb(n-j,b)*4**b*2**(n-j-b)*6**j*weight[b] for b in range(n-j+1))
        assert v == 6**n*(j<=r)
    if t in (n,n-1):
        assert weight == [g(b,n-t) for b in range(n+1)]
    if 2<=t<=n-2:
        assert weight[n-r+1] < 0
    if t==1 or t>=n-1:
        assert min(weight) >= 0
    target = sum(comb(n,j)*15**(n-j) for j in range(r+1))
    assert sum(comb(n,b)*10**b*6**(n-b)*weight[b] for b in range(n+1)) == target
    return F(target,6**n)


def pairs():
    assert [g(i,1) for i in range(6)] == [0,0,F(9,4),0,F(27,16),F(9,16)]
    for b in range(100):
        assert 16*g(b+2,1)+16*g(b+1,1)+4*g(b,1)==36
        if b>=3:
            assert g(b,1)<=6*g(b+1,1)
        assert g(b,0)<=6*g(b+1,0)
    for ss,bb in product(range(1,37),range(16,101)):
        if ss>=4 or bb>=40:
            assert F(9,4)*ss+F(27,16)*bb>=36
    print("Verified both exceptional pair weightings and the ordinary recurrence.")


if __name__=="__main__":
    design()
    pairs()
    for n in range(1,17):
        for t in range(1,n+2):
            check_rows(n,t)
    for n in (2,3,4,5,10):
        print(f"n={n}: next two precisions {check_rows(n,n-1)}, {check_rows(n,n)}")
