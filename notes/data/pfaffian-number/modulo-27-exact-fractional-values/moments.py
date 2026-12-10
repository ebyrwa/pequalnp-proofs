"""Exact optimal layer weights and dual moment certificates for the product design."""
from fractions import Fraction as F
from math import comb


def b(k,j):
    return comb(k,j) if k>=j else 0


def solve(n,r):
    """Maximize the dual by rational simplex using Bland's pivot rule."""
    r = min(n,r)
    top = min(n,6*r-1) if r else 0
    a = F(6,5)
    target = [F(comb(n,j),3**j) for j in range(r+1)]
    # Keep just the nonbasic columns in each row. A pivot swaps their variable IDs.
    nonbasic = list(range(r+1))
    basic = list(range(r+1,r+top+2))
    rows = [[F(b(k,j)) for j in range(r+1)] for k in range(top+1)]
    rhs = [a**k for k in range(top+1)]
    gains = target.copy()
    optimum = F(0)
    while True:
        positive = [j for j,g in enumerate(gains) if g>0]
        if not positive:
            break
        j = min(positive,key=lambda j:nonbasic[j])
        candidates = [i for i,row in enumerate(rows) if row[j]>0]
        i = min(candidates,key=lambda i:(rhs[i]/rows[i][j],basic[i]))
        divisor = rows[i][j]
        pivot = [v/divisor for v in rows[i]]
        pivot[j] = 1/divisor
        value = rhs[i]/divisor
        for k in range(len(rows)):
            if k==i:
                continue
            scale = rows[k][j]
            if scale:
                rhs[k] -= scale*value
                row = [x-scale*y for x,y in zip(rows[k],pivot)]
                row[j] = -scale*pivot[j]
                rows[k] = row
        scale = gains[j]
        optimum += scale*value
        gains = [x-scale*y for x,y in zip(gains,pivot)]
        gains[j] = -scale*pivot[j]
        rows[i],rhs[i] = pivot,value
        basic[i],nonbasic[j] = nonbasic[j],basic[i]
    dual = [F(0)]*(r+1)
    y = [F(0)]*(n+1)
    for i,which in enumerate(basic):
        if which<=r:
            dual[which]=rhs[i]
    for j,which in enumerate(nonbasic):
        if which>r:
            y[which-r-1]=-gains[j]
    assert min(y)>=0 and min(dual)>=0
    assert all(sum(b(k,j)*y[k] for k in range(n+1))>=goal for j,goal in enumerate(target))
    assert all(sum(b(k,j)*d for j,d in enumerate(dual))<=a**k for k in range(n+1))
    assert sum(d*t for d,t in zip(dual,target))==optimum==sum(u*a**k for k,u in enumerate(y))
    return y,dual,optimum*F(5,2)**n


def weights(y):
    n=len(y)-1
    return [F(5,2)**n*F(6,5)**k*u/(comb(n,k)*6**k*10**(n-k)) for k,u in enumerate(y)]


if __name__=="__main__":
    for n in range(1,41):
        y,dual,val=solve(n,2)
        w=weights(y)
        print(n,[k for k,u in enumerate(y) if u],[j for j,d in enumerate(dual) if d],
              max(k for k,u in enumerate(y) if u)<=n//2,
              all(v<=6*u for u,v in zip(w,w[1:])))
