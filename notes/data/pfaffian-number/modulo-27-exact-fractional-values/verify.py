"""Replay the exact product and joint optima at precision 27."""
from moments import F, b, comb, solve, weights


def closed(n):
    if n<=28:
        k=(n+2)//3
        h=F(n+2,3)-k
        a=F(n,3)*(1-h)/k
        v=F(n,3)*h/(k+1)
        return F(5,2)**n*(1-a-v+a*F(6,5)**k+v*F(6,5)**(k+1))
    if n<=31:
        v=(F(comb(n,2),9)-45)/10
        return F(5,2)**n*((1-v)*F(6,5)**10+v*F(6,5)**11)
    return F(comb(n,2)*15**(n-2),comb(11,2)*5**9*6**(n-11))


def exceptional(y):
    w=weights(y)
    assert [27648*u for u in w]==[7,0,6,4,0,0]
    # In s=0 the degree-2 and degree-3 contributions are obtained by
    # two mixed pairs (2x each) and one local profile 15+10x.
    assert 4*15==comb(5,2)*6 and 4*10==comb(5,3)*4
    assert 10<=6*15
    for s in (1,2):
        assert all(not w[k] or 2*(k-s)<=5-s for k in range(s,6))


if __name__=="__main__":
    for n in range(1,65):
        y,d,value=solve(n,2)
        assert value==closed(n)
        w=weights(y)
        if n==5:
            exceptional(y)
        else:
            assert max(k for k,v in enumerate(w) if v)<=n//2 or all(v<=6*u for u,v in zip(w,w[1:]))
        if n in (1,2,3,4,5,10,28,29,30,31,32):
            print(f"{n} boards: {value}")
    assert 3**2*comb(11,2)<=comb(32,2) and 3**2*comb(11,2)>comb(31,2)
    print("Passed all exact primal, dual and joint-weight checks on 1 to 64 boards.")
