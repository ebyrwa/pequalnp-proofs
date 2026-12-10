"""Reconstruct short-cut embeddings and bound their one-board completion cost."""
from itertools import combinations, product
from functools import cache
from heapq import heappush,heappop
from pathlib import Path
from collections import Counter
import numpy as np
from filter182 import A, F, single, support, masks, run as original_filter

FULL=np.array(list(product(range(3),repeat=6)),dtype=int)
AFF=FULL[FULL.sum(1)%3==1]
P3=np.array([243,81,27,9,3,1]);ADD=((FULL[:,None]+FULL[None,:])%3)@P3;SUB=((FULL[:,None]-FULL[None,:])%3)@P3
WEIGHTS=[(4,0),(1,1),(1,-1),(1,3),(1,9),(4,-3),(4,1)]

def local_minima():
    steps=[(tuple(a),int(sum(a)!=0))for a in np.concatenate([A,-A])]
    cost={};q=[(0,0,(0,)*6)]
    while q:
        n,h,v=heappop(q)
        if v in cost:continue
        cost[v]=n,h
        for a,s in steps:
            w=tuple((r+z)%3 for r,z in zip(v,a))
            if w not in cost:heappush(q,(n+1,h+s,w))
    raw=np.array([cost[tuple(v)]for v in FULL],dtype=int)
    return np.array([p*raw[:,0]+s*raw[:,1]for p,s in WEIGHTS],dtype=np.int16)

def sumvec(a,b):
    p,n=a;q,r=b
    return (p&~(q|r))|(q&~(p|n))|(n&r),(n&~(q|r))|(r&~(p|n))|(p&q)

def gap_reject(x):
    sizes=support@x;tests=F[sizes<=71];n=sizes[sizes<=71]
    for i,j,k in combinations(range(len(tests)),3):
        if ((tests[i]+tests[j]+tests[k])%3!=0)@x>=84:continue
        for p,q in ((i,j),(j,k),(k,i)):
            opp=(tests[p]*tests[q]!=0)&(tests[p]!=tests[q])
            if opp@x>2*(n[p]+n[q]-140):return True
    return False

def screen(root,work):
    W=np.fromfile(work/'neighbors16.bin',dtype=np.int16).reshape(-1,70);ID=int((work/'neighbors16-reference.txt').read_text())
    graph=np.fromfile(work/'near16-graph.bin',dtype=np.uint8).reshape(len(W),-1);ACT=np.load(work/'near-automorph.npy')
    modes=sorted(set(graph.ravel())-{0})
    bits={z:[int.from_bytes(r.tobytes(),'little') for r in np.packbits(graph==z,axis=1,bitorder='little')]for z in modes}
    pos=[sum(1<<(int(t)-1) for t in row if t>0)for row in W];neg=[sum(1<<(-int(t)-1) for t in row if t<0)for row in W]
    lookup={(p,n):i for i,(p,n)in enumerate(zip(pos,neg))}
    Z=np.zeros((len(W),10000),dtype=np.int8)
    for i,row in enumerate(W):Z[i,np.abs(row).astype(int)-1]=np.where(row>0,1,2)
    hist=[tuple(map(int,s.split()[1:4:2]))for s in (root/'signed-overlap.txt').read_text().splitlines()if s.startswith('overlap')]
    I,N=np.array(hist).T;P=I-N;plus=140-P-2*N;minus=140-2*P-N;objective=local_minima()
    @cache
    def covered(i,opts):
        v=0
        for z in opts:v|=bits[z][i]
        return v
    def constraints(x):
        sizes=support@x;ids=np.flatnonzero(sizes<=71);n=len(ids);allowed=[[None]*n for _ in range(n)]
        for i,j in combinations(range(n),2):
            a,b,sp,sm=masks(ids[i],ids[j])@x;delta=2*(sizes[ids[i]]+sizes[ids[j]]-140)
            ok=(P>=a-delta)&(N>=b-delta)&(I>=a+b-delta)&(plus<=sp)&(minus<=sm)
            # Distinct normalized covectors give distinct projected word vectors
            # because the grouped span of the single mixed board has dimension six.
            ok&=I!=70
            opts=tuple(sorted(set(int(u+(80 if v else 0))for u,v in zip(I[ok],N[ok]))))
            assert all(z in modes for z in opts)
            allowed[i][j]=allowed[j][i]=opts
        return ids,allowed
    def feasible(x,weighted):
        ids,allowed=constraints(x);n=len(ids)
        if n<=1:return True,1
        sizes=support[ids]@x;enc=AFF[ids]@P3;capacity=(FULL@A.T%3!=0)@x;h=int(x[single].sum())
        limit=np.array([a*182+b*h for a,b in WEIGHTS]);labels=[np.flatnonzero((v!=0)&(x>0)).tolist() for v in F[ids]]
        rows=[]
        for lab in labels:
            r=[]
            for mask in range(1,1<<len(lab)):
                prev=mask&(mask-1);i=lab[(mask^prev).bit_length()-1];r.append((prev,i,int(x[i])+(r[prev-1][2]if prev else 0)))
            rows.append(r)
        @cache
        def syndrome(seq):
            forms=AFF[ids[list(seq)]];power=np.array([3**j for j in range(len(seq))]);v=(FULL@forms.T%3)@power
            out=np.full((len(WEIGHTS),3**len(seq)),11000,dtype=np.int16)
            for a,b in zip(out,objective):np.minimum.at(a,v,b)
            return power,out
        def local_cost(sol):
            seq=tuple(sorted(sol));power,table=syndrome(seq);vv=[sol[i]for i in seq];indices=np.unique(np.abs(W[vv].ravel()).astype(int)-1)
            return np.all(table[:,power@Z[np.ix_(vv,indices)]].sum(1)<=limit)
        def hall(sol):
            pp=[-1]*16;nn=[-1]*16
            for j,v in sol.items():
                for a in labels[j]:
                    if sizes[j]==71:
                        pp[a]&=pos[v]|neg[v];nn[a]&=pos[v]|neg[v]
                    elif F[ids[j],a]==1:
                        pp[a]&=pos[v];nn[a]&=neg[v]
                    else:
                        pp[a]&=neg[v];nn[a]&=pos[v]
            seat=[p|z for p,z in zip(pp,nn)]
            for j in sol:
                spare=sizes[j]-70;dp=[0]
                for prev,a,count in rows[j]:
                    v=dp[prev]|seat[a]
                    if v.bit_count()+spare<count:return False
                    dp.append(v)
            return True
        def extend(span,j,k):
            arg=enc[j];v=(pos[k],neg[k])
            if arg in span:return span if span[arg]==v else None
            if v in span.values():return None
            nxt=span.copy()
            for i,w in span.items():
                for l,z in [(ADD[i,arg],sumvec(w,v)),(SUB[i,arg],sumvec(w,v[::-1]))]:
                    if (z[0]|z[1]).bit_count()>capacity[l]:return None
                    nxt[l]=z
            return nxt
        anchor=min(range(n),key=lambda i:(sum(covered(ID,allowed[i][j]).bit_count()for j in range(n)if j!=i),sizes[i]))
        dom={j:covered(ID,allowed[anchor][j])for j in range(n)if j!=anchor}
        if not all(dom.values()):return False,1
        nodes=0
        def dfs(d,sol,span,stab):
            nonlocal nodes
            nodes+=1
            if not d:return True
            j=min(d,key=lambda k:(weighted and enc[k]not in span,d[k].bit_count(),sizes[k]));v=d[j]
            if weighted and enc[j]in span:
                if span[enc[j]]not in lookup:return False
                v&=1<<lookup[span[enc[j]]]
            while v:
                opt=v&-v;k=opt.bit_length()-1
                if len(stab)>1:
                    orbit=ACT[stab,k];v&=~sum(1<<int(a)for a in np.unique(orbit));newstab=stab[orbit==k]
                else:v-=opt;newstab=stab
                nd={q:field&covered(k,allowed[q][j])for q,field in d.items()if q!=j}
                if not all(nd.values()):continue
                ns=dict(sol);ns[j]=k;linear=span
                if weighted:
                    if not hall(ns):continue
                    linear=extend(span,j,k)
                    if linear is None or not local_cost(ns):continue
                if dfs(nd,ns,linear,newstab):return True
            return False
        linear=extend({0:(0,0)},anchor,ID)
        return dfs(dom,{anchor:ID},linear,np.arange(60)),nodes
    raw=np.loadtxt(work/'degrees.txt',dtype=np.int16)
    inputfile=work/'large.txt';np.savetxt(inputfile,[x for x in raw if x[single].sum()>14 and np.count_nonzero(x[single])>=5],fmt='%d')
    original_filter(inputfile,root/'signed-overlap.txt',work/'large-filtered.txt')
    data=np.loadtxt(work/'large-filtered.txt',dtype=np.int16)
    possible=[];stats=Counter();max_nodes=0
    for x in data:
        if gap_reject(x):stats['triple gap']+=1;continue
        ok,n=feasible(x,False)
        if not ok:stats['graph']+=1;continue
        ok,n=feasible(x,True);max_nodes=max(max_nodes,n)
        if not ok:stats['full tests']+=1
        else:possible.append(x)
    print("Mixed margins above 14 singleton occurrences after the original overlap test:",len(data),dict(stats),"largest signed search nodes",max_nodes,flush=True)
    assert not possible
    return True
