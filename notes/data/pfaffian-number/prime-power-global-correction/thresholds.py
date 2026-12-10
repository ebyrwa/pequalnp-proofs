"""Check all finite gaps before the uniform bound applies."""
from fractions import Fraction as F
from carry import transfer,starters

EXPECT = [None,6,531,1186,1852,2522,3196,3872,4550]
def main():
    Q,D = transfer()
    seeds,extra = starters()
    cols = list(zip(*Q))
    N = 685*7-40
    h = [[0]*(N+1) for _ in range(9)]
    lower = [F(41046)*F(8,3)**(n-10) if n>=10 else F(806)*F(8,3)**(n-6) for n in range(N+1)]
    for t in range(1,9):
        h[t][0]=1
        rows={}
        overlap=5
        for n in range(1,N+1):
            vlist=[]
            if n in seeds:
                vlist.append(tuple(sum(c for (k,e),c in seeds[n].items() if k==j and e<t) for j in range(11)))
            if t==1:
                vlist.extend(extra.get(n,[]))
            if n>=4:
                injected=[sum(h[t-e][n-4]*D[e,j] for e in range(1,t)) for j in range(11)]
                for v in rows[n-3]:
                    vlist.append(tuple(sum(a*b for a,b in zip(v,col))+new for col,new in zip(cols,injected)))
            rows[n]=vlist
            if n>=4:
                del rows[n-3]
            h[t][n]=min(map(sum,vlist))
            if n>=6 and h[t][n]>=lower[n]:
                overlap=n
        assert overlap+1==EXPECT[t]
        print("Modulus",3**t,"strict separation from board count",overlap+1)
if __name__ == "__main__":
    main()
