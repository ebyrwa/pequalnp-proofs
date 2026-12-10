"""Check all exact rational packings for the seven- and eight-board marked joins."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from vertices import B, mask, dot, proper_minimum, vertex_orbits

# (source boards, number of boards encoding the map, desired bound)
CASES = [(3,6,1288),(4,5,1288),(5,4,1288),(6,3,1288),
         (3,7,3222),(4,6,3220),(5,5,3337),(6,4,3220),(7,3,3222)]
LOWER = {2:10, 3:28, 4:70, 5:184, 6:460, 7:1152}
VERTICES = [(1,"0001001011",15),(1,"0001010111",72),
            (2,"0002011112",180),(2,"0011101011",15),(4,"1111111111",1)]

def constraints():
    cut = proper_minimum({mask(i for i,b in enumerate(B) if dot(f,b)%3)
                          for f in product(range(3),repeat=6) if sum(f)%3 == 1})
    reps = proper_minimum({mask(i for i,x in enumerate(c) if x)
            for c in product(range(3),repeat=10)
            if all(sum(c[i]*B[i][j] for i in range(10))%3==1 for j in range(6))})
    assert len(cut)==15 and len(reps)==87 and cut<=reps
    assert all(sum(b[i]*b[j] for b in B)%3 == 1 for i in range(6) for j in range(6))
    return cut,reps

def main():
    cut,reps=constraints()
    vertices, systems = vertex_orbits(cut)
    assert vertices == {(d,tuple(map(int,s))):n for d,s,n in VERTICES}
    print(f"Verified the 283 vertices in five orbits from {systems:,} square systems.")
    certificates=json.loads(Path(__file__).with_name("packings.json").read_text())
    for (source,mapped,bound),case in zip(CASES,certificates,strict=True):
        a,L = LOWER[source-1],LOWER[source]
        b,N = LOWER[mapped-1],LOWER[mapped]
        u=[F(a,4)]*10
        gap=L-sum(u)
        old=[[F(a*int(x),d) for x in s] for d,s,_ in VERTICES[:-1]]
        assert gap>=0 and all(sum(x)>L for x in old)
        new=[[q+(gap if j==0 else 0) for j,q in enumerate(u)]]
        for x in old:
            ratio=gap/(sum(x)-sum(u))
            new.append([q+ratio*(t-q) for t,q in zip(x,u)])
        scores=[]
        for x,certificate in zip(new+old,case,strict=True):
            weights={int(j):F(t) for j,t in certificate}
            assert len(weights)==len(certificate) and all(t>=0 for t in weights.values())
            assert set(weights)<=(reps|{0})
            caps=[sum(t for j,t in weights.items() if j==0 or (j>>i)&1) for i in range(10)]
            assert all(c<=v for c,v in zip(caps,x))
            val=sum(t*(N if j==0 else b) for j,t in weights.items())
            assert val>=bound
            scores.append(val)
        assert min(scores)==bound
        print(f"Source {source}, map encoded on {mapped} boards: raw length at least {bound}.")
if __name__=="__main__": main()
