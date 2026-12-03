"""Recompute the 11- and 71-term classifications and the signed distances."""
from pathlib import Path
from itertools import permutations,product,combinations
from math import prod
from collections import Counter
import argparse,subprocess,os
import tight_slices as geom
from triples import get_triples
from full import candidates
from linear import classify
from ternary_eleven import automorphisms,group as automorphism_group,rank
source=Path(__file__).resolve().parent

def run(work):
    work=work.resolve();work.mkdir(parents=True,exist_ok=True)
    for name in ('TernaryMargins','SeventyPairs','near_ternary','pair71','star_overlap'):
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++20','-O3',str(source/(name+'.cpp')),'-o',str(work/name)],check=True)
    def output(name,*args,inp=None):
        return subprocess.check_output([str(work/name),*map(str,args)],text=True,input=inp).splitlines()
    def shapes(k,q):
        return [list(map(int,l.split()))for l in output('near_ternary',k,q)]
    def balanced_rows(xs):
        return [tuple(x[i]for i in geom.B)for x in xs if not any(v for i,v in enumerate(x)if i not in geom.B)]
    for k,q,n in ((11,4,1),(71,28,7)):
        x=shapes(k,q)
        assert len(x)==2 and len(balanced_rows(x))==1
        assert sorted(balanced_rows(x)[0])==[n]*9+[n+1]
        assert all(sum(z for i,z in enumerate(v)if i not in geom.B)in (0,1)for v in x)
    maps=set(automorphisms());assert maps==automorphism_group
    tally=Counter()
    for g in maps:
        old=[(i,g[i])for i in range(10)]
        terms=old if g[0]==0 else old+[(0,0)]
        rows=[[geom.A[geom.B[a]][i]*geom.A[geom.B[b]][j]for a,b in terms]for i,j in product(range(6),repeat=2)]
        assert rank(rows)==rank([row+[1]for row in rows])==len(terms)
        tally[g[0]==0]+=1
    assert tally=={True:72,False:648}
    print('All 11-term formulas split a 10-term optimum.',flush=True)
    orb=geom.prepare(work/'TernaryMargins',work/'SeventyPairs')
    u28=set(geom.typ)
    raw=shapes(29,10);x=balanced_rows(raw)
    u29={tuple(v[i]for i in g)for v in x for g in geom.G10}
    assert len(raw)==536 and len(x)==35 and len(u29)==8380
    inp=[' '.join(map(str,sorted(geom.BM)))]+[' '.join(map(str,g))for g in geom.G10]
    for u in (u28,u29):
        inp.append(str(len(u)));inp.extend(' '.join(map(str,v))for v in sorted(u))
    lines=output('pair71',inp='\n'.join(inp)+'\n');print(lines[-1],flush=True)
    reps=[]
    for l in lines:
        if not l.startswith('table '):continue
        m=[[v>>(4*(9-j))&15 for j in range(10)]for v in map(int,l.split()[1:])]
        m[0][0]-=1
        assert all(t in (0,1)for r in m for t in r)
        b=tuple(sum(v<<j for j,v in enumerate(r)) for r in m)
        assert b in orb;reps.append(b)
    assert len(reps)==3
    projected=get_triples(orb);stats=Counter((n,classify(s))for n,s in candidates(projected,orb))
    print('Complete four-board classifications',stats,flush=True)
    assert stats=={(0,'split'):2,(0,'forced zero'):198,(1,'split'):2,(1,'forced zero'):198,(2,'forced zero'):200}
    print('Every 71-term formula over any field of characteristic three splits a 70-term optimum.',flush=True)
    distance(work,output)

def distance(work,output):
    edges=list(combinations(range(5),2))
    w=[tuple(1 if i in (*e,5) else -1 for i in range(6)) for e in edges]
    words=[(i,)*4 for i in range(10)]
    for p in permutations(range(5)):
        if sum(a>b for i,a in enumerate(p)for b in p[i+1:])%2:
            words.append(tuple(edges.index(tuple(sorted((p[0],j))))for j in p[1:]))
    assert len(set(words))==70
    assert all(sum(prod(w[a][i]for a,i in zip(t,f))for t in words)%3==1 for f in product(range(6),repeat=4))
    lines=[]
    for g in permutations(range(6)):
        h=[];sg=[]
        for v in w:
            p=tuple(v[j]for j in g);s=p[5]
            h.append(w.index(tuple(s*a for a in p)));sg.append(s)
        lines.append(' '.join(map(str,h+sg)))
    lines.extend(' '.join(map(str,t))for t in words)
    out=output('star_overlap',inp='\n'.join(lines)+'\n')
    (work/'signed-overlap.txt').write_text('\n'.join(out)+'\n')
    z=[(int(l.split()[1]),int(l.split()[3]),int(l.split()[5]))for l in out if l.startswith('overlap ')]
    assert sum(n for _,_,n in z)==4478976000
    assert max(i for i,b,n in z if i<70)==32
    assert min(140-2*i+b for i,b,n in z if i<70)==84
    assert min(140-i-b for i,b,n in z if i<70)==76
    print(out[-1],flush=True)
    print('The smallest sum of two distinct normalized optimal coefficient vectors has support 76.',flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--work-dir',type=Path,required=True);run(p.parse_args().work_dir)