"""Compute the two-dimensional matrix coefficient cost on the full ternary dictionary."""
from collections import Counter
from itertools import combinations,permutations,product
M=list(product(range(3),repeat=4))
rank=[0 if not any(a) else 1 if (a[0]*a[3]-a[1]*a[2])%3==0 else 2 for a in M]

C=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]


def system(indices):
    n=len(indices)
    mat=[[C[j][i]%3 for j in indices]+[1] for i in range(6)]
    piv=[]
    for j in range(n):
        h=len(piv)
        t=next((i for i in range(h,6) if mat[i][j]),None)
        if t is None:continue
        mat[h],mat[t]=mat[t],mat[h]
        a=mat[h];mat[h]=a=[v*a[j]%3 for v in a]
        for i in range(6):
            if i!=h and mat[i][j]:
                mat[i]=[(u-mat[i][j]*v)%3 for u,v in zip(mat[i],a)]
        piv.append(j)
        if len(piv)==6:break
    if any(row[-1] for row in mat[len(piv):]):return None
    free=[i for i in range(n) if i not in piv]
    return [(mat[piv.index(j)][-1] if j in piv else 0,
             tuple(-mat[piv.index(j)][k]%3 if j in piv else int(j==k) for k in free)) for j in range(n)]


def main():
    maps=[[C.index(tuple(c[p[0]]*c[i] for i in p)) for c in C] for p in permutations(range(6))]
    seen=set();best=8;witness=None;counts=Counter()
    for k in range(4,8):
        for cols in combinations(range(16),k):
            if cols in seen:continue
            seen.update(tuple(sorted(p[i] for i in cols)) for p in maps)
            rep=system(cols)
            if rep is None:continue
            dim=len(rep[0][1]);counts[k,dim]+=1
            for selected in product(M,repeat=dim):
                terms=[];cost=0
                for seed,w in rep:
                    a=tuple((seed*int(q in (0,3))+sum(z*b[q] for z,b in zip(w,selected)))%3 for q in range(4))
                    ri=rank[a[0]*27+a[1]*9+a[2]*3+a[3]]
                    if not ri:break
                    cost+=ri
                    if cost>=best:break
                    terms.append(a)
                else:
                    best,witness=cost,(cols,terms)
    assert best==8 and witness is None
    print("two-dimensional best",best,witness,"orbit counts",sorted(counts.items()))

if __name__=="__main__":main()
