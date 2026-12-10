"""Check consistency between the two margins of an eight-board candidate."""
from collections import defaultdict, deque
from itertools import combinations, combinations_with_replacement
from functools import lru_cache
from margins import canonical, local_margins, symmetries
from replay import BLOCKS,FULL,plus,times,complement,degrees

def select(m):
    return [i for i in range(16) if m>>i&1]

BLOCK_LABELS=[select(m) for m in BLOCKS]
PLANES=[sum(1<<v for v in q) for q in combinations(range(16),4)
        if all(any(b>>v&1 for v in q) for b in BLOCKS)]
assert len(PLANES)==80

@lru_cache(maxsize=None)
def fibers(x,y, q, base):
    r=degrees(x)
    spec=[(i,(6*q-2*m+3)//4-base,m-(5*q+1)//2-base) for i,m in enumerate(r)]
    sides=[[],[]]; cost=[1,1]
    for o in sorted(spec,key=lambda z:z[2]-z[1],reverse=True):
        a=int(cost[1]<cost[0]);sides[a].append(o);cost[a]*=1+o[2]-o[1]
    def tuples(side):
        pool=[((0,0),0,())]
        for i,lo,hi in side:
            pool=[(plus(v,*times(BLOCKS[i],k)),s+k,f+(k,))
                  for v,s,f in pool for k in range(lo,hi+1)]
        return pool
    left=defaultdict(list)
    for v,s,f in tuples(sides[0]):
        left[(v,s)].append(f)
    result=[]
    goal=times(FULL,2*y-6*base)
    for v,s,g in tuples(sides[1]):
        for f in left.get((complement(goal,v),6*y-16*base-s),[]):
            delta=[0]*16
            for (i,_,_),k in zip(sides[0]+sides[1],f+g):
                delta[i]=k
            z=[]
            for i in range(16):
                h=6*base-2*y+sum(d for b,d in zip(BLOCKS,delta) if b>>i&1)
                assert h%4==0
                z.append(h//4)
            assert sum(z)==y and degrees(z)==[base+b for b in delta]
            if min(z)>=0:
                result.append(tuple(z))
    return result

def encode(values):
    masks=defaultdict(int)
    for i,x in enumerate(values):
        masks[x] |= 1<<i
    return masks

def equal_pair(A,B,cap=0,*,tight=2164,grand=811,base=135,plane_list=PLANES):
    domains=[]
    links=[]
    adjacent=[]
    def variable(n):
        idx=len(domains)
        domains.append((1<<n)-1)
        adjacent.append([])
        return idx
    def link(a,b,fa,fb):
        ea=encode(fa);eb=encode(fb)
        pairs=[(ma,eb[v]) for v,ma in ea.items() if v in eb]
        idx=len(links)
        links.append((a,b,pairs))
        adjacent[a].append(idx)
        adjacent[b].append(idx)
    row=[fibers(B,y,grand,base) for y in A]
    col=[fibers(A,y,grand,base) for y in B]
    if not all(row) or not all(col):
        return False,0
    for vals in row+col:
        variable(len(vals))
    for i in range(16):
        for j in range(16):
            link(i,16+j,[v[j] for v in row[i]],[v[i] for v in col[j]])
    for source,other,offset in [(A,col,16),(B,row,0)]:
        for i,m in enumerate(degrees(source)):
            if m!=tight:
                continue
            t=variable(len(plane_list))
            for j in range(16):
                link(t,offset+j,[(p>>j)&1 for p in plane_list],
                     [sum(v[k] for k in BLOCK_LABELS[i])-base for v in other[j]])
    visits=0
    def search(state,queue):
        nonlocal visits
        visits+=1
        if cap and visits>cap:
            return None
        inqueue=set(queue)
        while queue:
            k=queue.popleft()
            inqueue.remove(k)
            a,b,pairs=links[k]
            da,db=state[a],state[b]
            aa=bb=0
            for ma,mb in pairs:
                if da&ma and db&mb:
                    aa|=ma;bb|=mb
            for v,d in [(a,da&aa),(b,db&bb)]:
                if not d:
                    return False
                if d==state[v]:
                    continue
                state[v]=d
                for k2 in adjacent[v]:
                    if k2!=k and k2 not in inqueue:
                        queue.append(k2);inqueue.add(k2)
        candidates=[(v.bit_count(),j)for j,v in enumerate(state) if v&(v-1)]
        if not candidates:
            return True
        _,j=min(candidates)
        options=state[j]
        while options:
            low=options&-options
            child=state.copy();child[j]=low
            res=search(child,deque(adjacent[j]))
            if res is not False:
                return res
            options^=low
        return False
    return search(domains,deque(range(len(links)))),visits

def run(limit=0):
    axes=canonical(local_margins(5773,2164,360),symmetries())
    assert len(axes)==7
    total=0;remaining=0
    for i,j in combinations_with_replacement(range(len(axes)),2):
        answer,visits=equal_pair(axes[i],axes[j],limit)
        print('pair',i,j,answer,visits,flush=True)
        remaining+=answer is not False
        total+=visits
    print('Remaining pairs',remaining,'nodes',total,flush=True)
    return remaining

if __name__=='__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 0)

