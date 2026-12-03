"""Four-board signed-determinant formula in characteristic three from the five-vertex complete graph."""
from itertools import permutations,product
from math import prod
from collections import Counter
columns=[(1,)+z for z in product((1,-1),repeat=5)if z.count(-1)%2]
labels={(0,1):3,(0,2):5,(0,3):9,(0,4):14,(1,2):6,(1,3):10,(1,4):13,(2,3):12,(2,4):11,(3,4):7}
edge=lambda a,b:tuple(sorted((a,b)))
w={e:tuple((-1 if e in {(0,1),(2,3)}else 1)*j for j in columns[i])for e,i in labels.items()}
terms=[(e,)*4 for e in w]
for a in permutations(range(5)):
    if sum(x>y for i,x in enumerate(a)for y in a[i+1:])%2:
        terms.append(tuple(edge(a[0],v)for v in a[1:]))
assert len(set(terms))==70 and all(n==7 for n in Counter(t[0]for t in terms).values())
def evaluate(term,sites):return prod(w[e][i]for e,i in zip(term,sites))
assert all(sum(evaluate(t,sites)for t in terms)%3==1 for sites in product(range(6),repeat=4))
assert all(sum(w[e][i]*w[e][j]for e in w)%3==1 for i,j in product(range(6),repeat=2))
def rank(rows):
    piv={}
    for row in rows:
        v=[a%3 for a in row]
        for j,r in sorted(piv.items()):
            if v[j]:v=[(a-v[j]*b)%3 for a,b in zip(v,r)]
        j=next((i for i,a in enumerate(v)if a),None)
        if j is not None:piv[j]=[a*v[j]%3 for a in v]
    return len(piv)
rows=[]
for e in w:
    rows.append(list(w[e])+[sum(evaluate(t[1:],s)for t in terms if t[0]==e)%3 for s in product(range(6),repeat=3)])
assert rank(w.values())==rank(rows)==rank(rows+[[1]*(6+216)])==5
print('70 distinct terms, 1296 correct matching coefficients, exact ranks 5,5,5. Seven terms per substitution.')
# Count labeled copies under independent matching-coordinate permutations.
order=sorted(labels)
autos=[]
for g in permutations(range(6)):
    h=[]
    for e in order:
        a=w[e];p=tuple(a[i]for i in g)
        h.append(next(f for f in order if all(x==y for x,y in zip(p,w[f]))or all(x==-y for x,y in zip(p,w[f]))))
    autos.append(tuple(order.index(f)for f in h))
assert len(set(autos))==720
S=[tuple(order.index(f)for f in t)for t in terms]
pairset={(p[0],p[1])for p in S};proj=tuple(sum(1<<b for b in range(10)if(a,b)in pairset)for a in range(10))
def change_row(row,h):return sum(1<<h[j]for j in range(10)if row>>j&1)
col={tuple(change_row(r,h)for r in proj):h for h in autos}
assert len(col)==720
stabil=[]
for g in autos:
    if not(h:=col.get(tuple(proj[g[i]]for i in range(10)))):continue
    # All six pair projections have the same table. Since its column action is
    # free, the three last coordinate permutations are forced to be h.
    if {(g[a],h[b],h[c],h[e])for a,b,c,e in S}==set(S):stabil.append(g)
assert len(stabil)==60
print('Stabilizer at fixed board positions: 60. Distinct normalized supports:',720**4//len(stabil))
