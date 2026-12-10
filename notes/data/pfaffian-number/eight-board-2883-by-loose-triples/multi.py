from fiveflags import *
import json
def report(u=3,kind=4):
    xs=list_axes(u,2);x=xs[kind]
    ob=json.loads((ROOT/f'edge-{u}-{kind}.json').read_text())
    T=ob['T'];ss=ob['seq'];ee=ob['edges'];n=len(ee)
    f=np.array([ss[i] for i,j in ee]);g=np.array([ss[j] for i,j in ee]);T=np.array(T)
    match=np.array([[not any(B[i] in c and flag[i] for i in range(10)) for c in v.cuts] for flag in flags])
    mats=match[f][:,:,T]
    C=subcode(T,np.flatnonzero(x))
    cos=lambda q:min(sum(flags[h][0]<<i for i,h in enumerate(q))^c for c in C)
    fc=np.array([cos(z) for z in f]);gc=np.array([cos(z) for z in g])
    first=defaultdict(list);second=defaultdict(list)
    for p in range(n):
        for e in range(len(T)):
            first[e,f[p,e]].append(p);second[e,g[p,e]].append(p)
    def bits(idx):return sum(1<<int(q) for q in idx)
    first={k:bits(x) for k,x in first.items()};second={k:bits(x) for k,x in second.items()}
    not_join={(e,h):bits(np.flatnonzero(~mats[:,e,h])) for e in range(len(T))for h in range(len(T))}
    cosets={(i,j):bits(np.flatnonzero((fc==i)&(gc==j))) for i in fc for j in gc} if n<20 else {(i,j):bits(np.flatnonzero((fc==i)&(gc==j))) for i in set(fc) for j in set(gc)}
    joins=[np.argwhere(m).tolist()for m in mats]
    def extend(p,q):
        if fc[p]!=fc[q]:return 0
        mask=cosets[gc[p],gc[q]]
        for e,h in joins[p]:
            mask &= first.get((h,f[q,e]),0)
            if not mask:return 0
        for e,k in joins[q]:
            mask &= second.get((k,f[p,e]),0)
            if not mask:return 0
        for h in range(len(T)):
            for k in range(len(T)):
                if g[p,h]!=g[q,k]:
                    mask &= not_join[h,k]
        return mask
    print('identical-pair compatible triples',sum((extend(p,p)>>p)&1 for p in range(n)),flush=True)
    if any((extend(p,p)>>p)&1 for p in range(n)):
        h=next(p for p in range(n) if (extend(p,p)>>p)&1)
        print('homogeneous configuration',h,ee[h],f[h].tolist(),g[h].tolist(),mats[h].astype(int).tolist(),flush=True)
    cnt=0;seen=set()
    for p in range(n):
        for q in range(n):
            z=extend(p,q);cnt+=z.bit_count()
            if z:seen.add(p)
    print('consistent labeled triples',cnt,'of',n**3,'usable pair states',len(seen),flush=True)
    return {tuple(ee[p]) for p in seen},cnt
if __name__=='__main__':report(*map(int,sys.argv[1:]))
