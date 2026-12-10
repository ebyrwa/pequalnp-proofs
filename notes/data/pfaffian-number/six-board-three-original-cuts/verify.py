"""Exhaust all triples of the original two signed optimum orbits."""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from itertools import combinations,permutations,product
from pathlib import Path
import os,subprocess
import numpy as np
from edge_masks import matching_vector
from colors import check as check_colors

HERE=Path(__file__).resolve().parent
B=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)==3]
P6=list(permutations(range(6)));P5=list(permutations(range(5)))
S=np.array([[B.index(tuple(v[p[0]]*v[j]for j in p)) for v in B]for p in P6])
E=np.array([[v[p[0]]for v in B]for p in P6])
ids={tuple(v):i for i,v in enumerate(S)}
COMP=np.array([[ids[tuple(w)]for w in S[g][S]]for g in range(720)],np.int16)
WEIGHT=np.array([10000,1000,100,10,1],np.int32)

def recover(path):
    t=[];c=[]
    for l in path.read_text().splitlines():
        if not l or l.startswith('#'):continue
        vs=[matching_vector(int(m))for m in l.split()]
        t.append([B.index(tuple(x*v[0]for x in v))for v in vs])
        c.append(np.prod([v[0]for v in vs]))
    return np.array(t,np.int16),np.array(c,np.int16)

def native(path):
    return '/mnt/'+path.drive[0].lower()+path.as_posix()[2:]if os.name=='nt'else str(path)

def compose(p,q):
    return tuple(p[j]for j in q)

def close(items):
    seen=set(items);todo=list(seen)
    while todo:
        q,b=todo.pop()
        for p,a in items:
            z=compose(p,q),tuple(int(COMP[a[j],v])for j,v in zip(q,b))
            if z not in seen:seen.add(z);todo.append(z)
    return sorted(seen)

def full_words(a,b,bank,src,autos):
    # Transport the target back into the fixed source's coordinate system,
    # then apply all signed self-maps of the fixed source.
    rt,rc=src[b];ft,fc=src[a]
    fkeys=ft@WEIGHT
    fixed={int(k):int(s)for k,s in zip(fkeys,fc)}
    pp=np.array([p for p,g in autos]);gg=np.array([g for p,g in autos])
    result={}
    for order,gl in bank:
        g=np.array(gl,np.int16)
        z=rt[:,P5[order]]
        y=np.array([np.argsort(S[h])[z[:,j]]for j,h in enumerate(g)]).T
        c=rc*E[g[:,None],y.T].prod(axis=0)
        original={int(k):int(s)for k,s in zip(y@WEIGHT,c)}
        overlap=fixed.keys()&original.keys()
        assert len(overlap)==46 and all(fixed[x]==original[x]for x in overlap)
        m=np.zeros((len(autos),184),np.int32);sign=np.ones_like(m)
        for j in range(5):
            m+=WEIGHT[pp[:,j,None]]*S[gg[:,j,None],y[:,j]]
            sign*=E[gg[:,j,None],y[:,j]]
        words=np.sort(np.where(sign*c[None,:]>0,m+1,-(m+1)),axis=1)
        for row in words:
            key=row.astype('i4').tobytes()
            if key in result:continue
            sites=set(map(int,row))
            mask=sum(1<<j for j,(k,s) in enumerate(zip(fkeys,fc))if (int(k)+1)*int(s)in sites)
            assert mask.bit_count()==46
            result[key]=mask
    return result

def run(wd):
    wd.mkdir(parents=True,exist_ok=True)
    pre=['wsl']if os.name=='nt'else []
    binary=wd/'Search'
    subprocess.run(pre+['g++','-O3','-std=c++17',native(HERE/'Search.cpp'),'-o',native(binary)],check=True)
    src=[recover(HERE/f'five184-{i}.txt')for i in (0,12)]
    with (wd/'grid-cycle.txt').open('w')as f:
        for v,s in zip(S,E):print(*v,*s,file=f)
        for i,(tt,ss) in enumerate(src):
            assert len(tt)==184
            for js in combinations(range(5),3):assert len(set(map(tuple,tt[:,js].tolist())))==184
            print(i,file=f)
            for v,s in zip(tt,ss):print(*v,s,file=f)
    def search(a,b,o,n,first=None):
        arr='all'if first is None else ','.join(map(str,first))
        out=subprocess.check_output(pre+[native(binary),str(a),str(b),str(o),str(n),arr],cwd=wd,text=True)
        lines=out.splitlines()
        assert lines[-1]==f'complete {a} {b} {o} {n} {720 if first is None else len(first)}'
        return [tuple(map(int,l.split()[1:]))for l in lines[:-1]if l.startswith('match ')]
    autos=[]
    for i in (0,1):
        orders=[p for p in P5 if {p[0],p[2]}=={0,2}]if i==0 else [P5[j]for j in (0,1,2,6,24)]
        gs=[(p,g)for p in orders for g in search(i,i,P5.index(p),184)]
        group=close(gs);autos.append(group)
        assert len(group)==(72,720)[i]
        print('Signed symmetry subgroup',i,len(group),flush=True)
    pools={}
    for a,b in product(range(2),repeat=2):
        ga,gb=autos[a],autos[b]
        boards_a={p for p,g in ga};boards_b={p for p,g in gb}
        pure_a=[g for p,g in ga if p==P5[0]];pure_b=[g for p,g in gb if p==P5[0]]
        seen=set();found=[]
        for o,p in enumerate(P5):
            if p in seen:continue
            orbit={compose(h,compose(p,k))for h in boards_b for k in boards_a}
            assert not orbit&seen;seen.update(orbit)
            allg=set(range(720));reps=[]
            while allg:
                g=min(allg);reps.append(g)
                allg-={int(COMP[h[p[0]],COMP[g,k[0]]])for h in pure_b for k in pure_a}
            result=search(a,b,o,46,reps)
            found.extend((o,g)for g in result)
        assert len(seen)==120
        pools[a,b]=full_words(a,b,found,src,ga)
        print('Neighbors',a,b,len(pools[a,b]),'different cut intersections',len(set(pools[a,b].values())),flush=True)
    assert [len(pools[i,j])for i,j in product(range(2),repeat=2)]==[420,108,1080,272]
    triangle_masks=set()
    for a in (0,1):
        groups=defaultdict(list)
        for b in (0,1):
            for word,m in pools[a,b].items():
                groups[m].append((set(map(int,np.frombuffer(word,dtype='i4'))),b))
        masks=sorted(groups);triangles=stars=0
        for i,m in enumerate(masks):
            for n in masks[:i+1]:
                if m!=n and m&n:continue
                for u,b in groups[m]:
                    for v,c in groups[n]:
                        if len(u&v)!=46 or any(-s in v for s in u):continue
                        if m==n:
                            assert a==b==c==1
                            assert len(groups[m])==2
                            triangle_masks.add(m);triangles+=1
                        else:stars+=1
        assert stars==0 and triangles==(0,92)[a]
        print('Ordered feasible triangle pairs',a,triangles,'three-edge stars',stars,flush=True)
    assert len(triangle_masks)==46
    old_t,old_c=src[1];idx={tuple(t):j for j,t in enumerate(old_t.tolist())}
    left=set(triangle_masks)
    for label in (1,45):
        wt,wc=recover(HERE/f'six460-triangle-{label}.txt')
        coeff=np.array(B)[wt[:,0],:3]
        fixed=frozenset((int(k)+1)*int(s)for k,s in zip(old_t@WEIGHT,old_c))
        children=[]
        for r,j in combinations(range(3),2):
            signs=wc*(coeff[:,r]+coeff[:,j])//2
            term=(wt[:,1:]@WEIGHT+1)*signs
            children.append(frozenset(map(int,term[term!=0])))
        assert fixed in children and len(set(children))==3
        for word in children:
            if word!=fixed:
                key=np.array(sorted(word),dtype='i4').tobytes()
                assert key in pools[1,1]
        common=[i for i,s in enumerate(coeff)if len(set(s))==1]
        m=sum(1<<idx[tuple(wt[j,1:].tolist())]for j in common)
        prior=[j for j in range(184)if m>>j&1]
        orbit=set()
        for p,gs in autos[1]:
            mapped=np.empty_like(old_t[prior])
            for j,k in enumerate(p):mapped[:,k]=S[gs[j]][old_t[prior,j]]
            orbit.add(sum(1<<idx[tuple(row)]for row in mapped.tolist()))
        assert len(orbit)==label and orbit<=left
        left-=orbit
        check_colors(HERE/f'six460-triangle-{label}.txt')
    assert not left
    print('All 46 known triangles are accounted for. Each admits a unique completion up to permuting the three colors.',flush=True)

if __name__=='__main__':
    parser=ArgumentParser();parser.add_argument('--work',type=Path,default=Path('work'))
    run(parser.parse_args().work.resolve())
