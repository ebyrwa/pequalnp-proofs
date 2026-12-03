"""Independent exhaustive slack allocations, using packed nonoverlapping integer nibbles."""
from itertools import combinations
from math import comb

vertices=tuple(range(6))
edges=list(combinations(vertices,2))
triples=[frozenset(t) for t in combinations(vertices,3) if 0 in t]
blocks=[tuple(int(v in edge) for v in vertices)+tuple(int((edge[0] in T)==(edge[1] in T)) for T in triples) for edge in edges]
blocks.append((1,)*6+(0,)*10)
assert all(sum(b)==6 for b in blocks)
assert all(sum(b[i]*b[j] for b in blocks)==2+4*(i==j) for i in range(16) for j in range(16))
packed=[sum(v<<(4*i) for i,v in enumerate(b)) for b in blocks]
mod4=sum(3<<(4*i) for i in range(16))
for k,a,b in [(285,109,70),(110,41,41),(296,111,109),(297,111,109)]:
    d=[a]*15+[b];s=6*k-sum(d)
    rhs=sum(((2*k-sum(m*u[j] for m,u in zip(d,blocks)))%4)<<(4*j) for j in range(16))
    count=hits=0
    for c in combinations(range(16+s-1),s):
        ids=tuple(v-i for i,v in enumerate(c))
        # Every coordinate of the sum is at most eight, so nibbles cannot carry.
        actual=sum(packed[i] for i in ids)
        hits+=(actual&mod4)==rhs
        count+=1
    assert count==comb(15+s,s) and hits==0
    print(k,s,count,hits)

