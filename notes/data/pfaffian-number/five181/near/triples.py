from tight_slices import *
import tight_slices
from itertools import combinations_with_replacement,product
from collections import Counter,defaultdict
G0=[g for g in G10 if g[0]==0];tight=sorted(b for b in BM if not b&1)
def representatives(mats,both):
    seen=set();out=[]
    for m in mats:
        if m in seen:continue
        out.append(m)
        for h in G0:
            tm=tuple(change_mask(z,h)for z in m)
            if both:
                for g in G0:seen.add(tuple(tm[i]for i in g))
            else:seen.add(tm)
    return out
def mult(m,i,j):return ((m[i]>>j)&1)+int(i==j==0)
def solve71(ab,ac,bc,kept):
    edge=[(j,k)for j,k in product(range(10),repeat=2)if mult(bc,j,k)]
    av=[]
    for j,k in edge:
        avail=[i for i in range(10)if mult(ab,i,j)and mult(ac,i,k)]
        if mult(bc,j,k)==1:av.append([(i,)for i in avail])
        else:av.append([z for z in combinations_with_replacement(avail,2)if z[0]!=z[1]or(mult(ab,z[0],j)>1 and mult(ac,z[0],k)>1)])
    def check(s):
        if any(Counter((r[0],r[a])for r in s)!=Counter({(i,j):mult(mat,i,j)for i,j in product(range(10),repeat=2)if mult(mat,i,j)})for a,mat in ((1,ab),(2,ac))):return False
        for a in (1,2):
            j,k=[q for q in range(3)if q!=a]
            for b in tight:
                cells=[10*r[j]+r[k]for r in s if b>>r[a]&1]
                if len(set(cells))!=28 or not slice_ok([sum(1<<v for v in cells)]):return False
        return True
    order=sorted(kept,key=lambda x:len(x[1]))
    def go(n,opts):
        if n==len(order):
            for v in product(*opts):
                S=tuple(sorted((i,j,k)for a,(j,k)in zip(v,edge)for i in a))
                if check(S):yield S
            return
        cut,patterns=order[n]
        for mask in patterns:
            v=[]
            for o,(j,k)in zip(opts,edge):
                count=(mask>>(10*j+k))&1;ls=[z for z in o if sum((cut>>i)&1 for i in z)==count]
                if not ls:break
                v.append(ls)
            else:yield from go(n+1,v)
    yield from go(0,av)
def get_triples(orb):
    all_triples=[]
    AB=representatives(sorted(orb),True);AC=representatives(sorted(orb),False);print('AB',len(AB),'AC',len(AC),flush=True)
    assert len(AB)==3 and len(AC)==60
    bcs=[(bc,bits(bc)|1)for bc in sorted(orb)]
    for n,ab in enumerate(AB):
        hits=set();hist=Counter()
        for j,ac in enumerate(AC):
            pools=[(b,possible(margin(ab,b),margin(ac,b)))for b in tight]
            if not all(o for b,o in pools):continue
            for bc,mask in bcs:
                kept=[]
                for b,o in pools:
                    allowed=[t for t in o if t&mask==t]
                    if not allowed:break
                    kept.append((b,allowed))
                else:
                    hist['graphs']+=1
                    hits.update(solve71(ab,ac,bc,kept))
        for s in hits:hist['zero corner multiplicity '+str(s.count((0,0,0)))]+=1
        assert len(hits)==20
        all_triples.append(sorted(hits))
        print('AB class',n,'supports',len(hits),hist,flush=True)
    return all_triples
