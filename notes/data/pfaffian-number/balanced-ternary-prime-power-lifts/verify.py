"""Check the dyadic witnesses and the exact five-board digit bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
from math import prod
import json

ROOT=Path(__file__).resolve().parent
U=(1,)*6
C=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
S=[a for a in C if sum(a)!=0]
B=[a for a in C if sum(a)==0]


def search_costs(atoms):
    costs={(0,)*6:0}
    for a in atoms:
        new=costs.copy()
        for w,n in costs.items():
            for t in (1,2):
                v=tuple((x+t*y)%3 for x,y in zip(w,a))
                new[v]=min(new.get(v,100),n+1)
        costs=new
    return costs


def main():
    for n,name,base,extra in [(2,'two',10,5),(3,'three',28,36)]:
        obj=json.loads((ROOT/(name+'.json')).read_text())
        r=obj['terms'];den=obj['den']
        assert den>0 and not den&(den-1)
        assert len(set(tuple(v[:-1])for v in r))==len(r)==base+extra
        assert all(len(v)==n+1 and v[-1]!=0 for v in r)
        assert sum(v[-1]%3!=0 for v in r)==base
        assert all(all(C[j] in B for j in v[:-1])for v in r if v[-1]%3)
        assert all(v[-1]%9!=0 for v in r)
        for site in product(range(6),repeat=n):
            assert sum(v[-1]*prod(C[j][i]for j,i in zip(v[:-1],site))for v in r)==den
        if n==3:
            corrections=[v for v in r if v[-1]%3==0]
            assert all(all(C[j]in S for j in v[:-1]) for v in corrections)
            for axis in range(3):
                assert len({tuple(v[i]for i in range(3)if i!=axis)for v in corrections})==36
        print(f'{n} boards: all {6**n} integer coefficients agree. {base} unit words and {extra} first-digit words.')
    cS=search_costs(S);cB=search_costs(B)
    achievable={(a,cB[t])for v,a in cS.items()if (t:=tuple((1-i)%3 for i in v))in cB}
    pareto=sorted(q for q in achievable if not any(p!=q and all(i<=j for i,j in zip(p,q))for p in achievable))
    assert pareto==[(0,4),(2,3),(3,1),(6,0)]
    A=(F(1,6),F(1));Bcut=(F(1,3),F(2,5));T=(F(1),F(0))
    forms=[w for w in product(range(3),repeat=6)if sum(w)%3==1]
    types=Counter((sum(sum(x*y for x,y in zip(w,v))%3!=0 for v in S),
                   sum(sum(x*y for x,y in zip(w,v))%3!=0 for v in B))for w in forms)
    assert types[(1,10)]>0 and types[(2,4)]>0
    W=(F(1,6),F(1,2));V=(F(5,21),F(2,7))
    for v in (W,V):
        assert all(a*v[0]+b*v[1]>=1 for a,b in pareto)
    weighted=[((T,A,A,A,W),F(39,139)),((T,A,A,Bcut,W),F(5535,556)),
              ((T,Bcut,Bcut,Bcut,W),F(4275,2224)),((T,Bcut,Bcut,Bcut,V),F(15330,139))]
    prices=[]
    for k in range(6):
        patterns=set(permutations([0]*k+[1]*(5-k)))
        prices.append(sum(m*sum(prod(g[t]for g,t in zip(row,p))for p in patterns)/len(patterns)
                          for row,m in weighted))
    value=sum(w for row,w in weighted)
    assert max(prices)<=1 and value==F(272319,2224) and 122<value<123
    print('One-board minimal (singleton, balanced) counts:',pareto)
    print('Prices by number of singleton labels:',', '.join(map(str,prices)))
    print('Five-board first digit:',value,'so at least 123 extra signing words and at least 307 terms.')


if __name__=='__main__':
    main()
