"""Exhaust all affine Walsh supports of the smallest possible dimension for two and three boards."""
from itertools import permutations,product
from collections import defaultdict,Counter
N=6
D=[0,1,2,4,8,15]
f=lambda a:int(a.bit_count()>=3)
def expand(img):
    r=[0]
    for a in img:r+=[z^a for z in r]
    return r
group=[]
for p in permutations(D):
    v=[a^p[0]for a in p[1:5]];g=tuple(expand(v));assert g[15]==p[5]^p[0];group.append(g)
def maps(k):
    def recur(st,G):
        if len(st)==k:yield tuple(st);return
        seen=set()
        for z in range(16):
            if z in seen:continue
            seen.update(g[z]for g in G)
            yield from recur(st+[z],[g for g in G if g[z]==z])
    return recur([],group)
def sig(L):
    x=expand(L);lin=expand([f(a)for a in L])
    return sum((f(a)^b)<<j for j,(a,b)in enumerate(zip(x,lin)))
src=list(maps(N));pool=defaultdict(list)
for a in src:pool[sig(a)].append(a)
def rank(X):
    piv={}
    for a in X:
        while a and a.bit_length()in piv:a^=piv[a.bit_length()]
        if a:piv[a.bit_length()]=a
    return len(piv)
def reduce(v):
    q={}
    for z in v:
        for j,u in sorted(q.items(),reverse=True):
            if z>>j&1:z^=u
        if z:
            j=z.bit_length()-1
            for k in list(q):
                if q[k]>>j&1:q[k]^=z
            q[j]=z
    return tuple(q[j]for j in sorted(q,reverse=True))
def group_gens():
    gens=[]
    for i in range(5):
        p=D[:];p[i],p[i+1]=p[i+1],p[i]
        g=expand([a^p[0]for a in p[1:5]])
        for off in (0,4):gens.append(tuple((z&~(15<<off))|g[(z>>off)&15]<<off for z in range(256)))
    gens.append(tuple((z>>4)|((z&15)<<4)for z in range(256)))
    return gens
def pair_reps():
    G=group_gens();level=[()]
    yield ()
    for k in range(1,min(N,8)+1):
        seen=set();next_level=[]
        for v in level:
            for i in range(1,256):
                u=reduce(v+(i,))
                if len(u)!=k or u in seen:continue
                st=[u];seen.add(u)
                for y in st:
                    for g in G:
                        z=reduce(tuple(g[j]for j in y))
                        if z not in seen:seen.add(z);st.append(z)
                next_level.append(u);yield u
        print('pair-space dimension',k,'orbits',len(next_level),'labeled',len(seen),flush=True);level=next_level

def dot(x,y):return (x&y).bit_count()%2
def profile(H,n):
    total=1<<(4*n)
    phase=lambda h:sum(f((h>>(4*i))&15)for i in range(n))%2
    shift=next(b for b in range(total)if all(dot(b,h)==phase(h)for h in H))
    Q=[b for b in range(total)if all(not dot(b,h)for h in H)]
    rep=[];span={0}
    for b in Q:
        if b not in span:rep.append(b);span|={x^b for x in span}
    assert len(rep)==2*n
    vals={}
    for t in product(D,repeat=n):
        x=sum(v<<(4*i)for i,v in enumerate(t))
        w=(-1)**((sum(v==15 for v in t)+dot(shift,x))%2)
        coord=sum(dot(b,x)<<i for i,b in enumerate(rep))
        assert vals.setdefault(coord,w)==w
    size=1<<(2*n)
    assert len(vals)==size
    num=Counter(abs(sum(a*(-1)**dot(i,j)for i,a in vals.items()))for j in range(size))
    return tuple(sorted(num.items()))
def main():
    counts=[Counter(),Counter()]
    for v in pair_reps():
        if len(v)==4:
            a=tuple(h>>4 for h in v);b=tuple(h&15 for h in v)
            if sig(a)==sig(b):counts[0][profile(v,2)]+=1
        L=v+(0,)*(N-len(v));a=tuple(i>>4 for i in L);b=tuple(i&15 for i in L)
        for c in pool.get(sig(a)^sig(b),()):
            basis=tuple(i*16+j for i,j in zip(L,c))
            if rank(basis)==N:counts[1][profile(basis,3)]+=1
    print('absolute Walsh numerators and case counts',counts)
    assert set(counts[0])=={((4,16),),((2,10),(6,6))}
    assert set(counts[1])=={((8,64),),((4,40),(12,24))} and sum(counts[1].values())==513
if __name__=='__main__':main()
