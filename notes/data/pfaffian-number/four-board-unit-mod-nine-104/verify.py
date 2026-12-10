"""Check the 38- and 40-term singleton bounds and the four-board obstruction."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import os
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
LABELS=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
SINGLE={i for i,a in enumerate(LABELS) if sum(a)}


def mass(x,indices):
    return sum(x[i] for i in indices)


def compile_tools(work):
    for name in ('axes','edges','colors','visits'):
        subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',str(HERE/(name+'.cpp')),
                        '-o',str(work/name)],check=True)


def run(work,name,*args):
    return subprocess.run([str(work/name),*map(str,args)],cwd=work,check=True,
                          stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True).stdout


def screening(xs,cuts):
    single=[mass(x,SINGLE) for x in xs]
    vals=sorted(set(single));allow=[]
    for x in xs:
        masks=[(t,b,mass(x,b)) for t,b in cuts]
        possible=set(vals)
        for t,n,lo,hi in [(0,13,9,9),(0,14,6,11),(1,10,0,0),(1,11,0,6)]:
            chosen=[b for typ,b,s in masks if typ==t and s==n]
            rank=[sum(j in b for b in chosen)for j in range(16)]
            v=sorted(d for d,k in zip(rank,x)for _ in range(k))
            possible={s for s in possible if sum(v[:s])<=hi*len(chosen)
                      and sum(v[-s:])>=lo*len(chosen)}
        allow.append(possible)
    groups=defaultdict(list)
    for i,s in enumerate(single):
        groups[s].append(i)
    cases=set()
    for a,b,c in combinations_with_replacement(vals,3):
        if a+b+c>52: continue
        ix=[[i for i in groups[s] if t in allow[i] and u in allow[i]]
            for s,t,u in [(a,b,c),(b,c,a),(c,a,b)]]
        cases.update(tuple(sorted(v)) for v in product(*ix))
    assert len(cases)==15
    return single,sorted(cases)


def supports_overlap(x,v,w,cuts,colors):
    low=[max(0,a+b-n) for a,b,n in zip(v,w,x)]
    high=[min(a,b) for a,b in zip(v,w)]
    tests=[]
    for t,f in cuts:
        if t: continue
        n=mass(x,f)
        if n==13:
            allowed={8}
        elif n==14:
            a,b=mass(v,f),mass(w,f)
            allowed={c for aa,bb,c in colors if (a,b)==(aa,bb)}
        else:
            continue
        if not any(mass(low,f)<=c<=mass(high,f) for c in allowed):
            return False
        tests.append((f,allowed))
    for z in product(*(range(a,b+1)for a,b in zip(low,high))):
        if all(mass(z,f) in residual for f,residual in tests):
            return True
    return False


def small38(work):
    out=run(work,'axes',38)
    assert '38 labelled 547780 orbits 1401' in out
    print(out.strip(),flush=True)
    xs=[tuple(map(int,l.split()))for l in (work/'axis38.txt').read_text().splitlines()]
    cuts=[(int(t),tuple(j for j in range(16) if int(m)>>j&1)) for t,m in
          (l.split() for l in (work/'cuts.txt').read_text().splitlines())]
    raw={tuple(map(int,l.split()))for l in (work/'color14.txt').read_text().splitlines()}
    colors={r for r in raw if (r[1],r[0],r[2]) in raw}
    assert len(colors)==66 and min(x for x,y,z in colors)==6 and max(x for x,y,z in colors)==11
    single,cases=screening(xs,cuts)
    @lru_cache(None)
    def visits(i,s):
        run(work,'visits',i,s)
        v=defaultdict(list)
        for l in (work/f'z-{i}-{s}.txt').read_text().splitlines():
            w=int(l);z=tuple((w>>(4*j))&15 for j in range(16))
            assert sum(z)==s
            v[mass(z,SINGLE)].append(z)
        return v
    def shared(i,j):
        return visits(i,single[j]).keys() & visits(j,single[i]).keys()
    survivors=[]
    for a,b,c in cases:
        if shared(a,b) and shared(a,c) and shared(b,c):
            survivors.append((a,b,c))
    assert len(survivors)==2
    for a,b,c in survivors:
        assert b==c and single[a]==16 and single[b]==18
        found=False
        group=visits(a,18)
        for h in shared(a,b):
            for k in shared(a,c):
                if any(supports_overlap(xs[a],v,w,cuts,colors) for v,w in product(group[h],group[k])):
                    found=True
        assert not found
        print('Excluded residual triple',a,b,c,'with possible pair overlaps',sorted(shared(a,b)))
    print('The fifteen small candidate triples all fail. A 38-term formula needs at least 53 singleton occurrences.')


def final(work):
    print(run(work,'colors',14).strip(),flush=True)
    small38(work)
    rows=lambda n:[list(map(int,l.split()[1:])) for l in run(work,'edges',n).splitlines() if l.startswith('done ')]
    b={s:o for s,scanned,hit,o in rows(40) if hit}
    assert b=={10:11,11:11,12:11}
    assert not any(sum(v)<=32 and all(b[v[i]]<=v[j]for i in range(3)for j in range(3) if i!=j)
                   for v in combinations_with_replacement(b,3))
    print('A 40-term unit formula needs at least 33 singleton occurrences.')
    parent={s:d for s,scanned,hit,d in rows(103) if hit}
    assert min(d-16*s for s,d in parent.items())==52
    print('Minimum ordinary-cut demand by source singleton total:',sorted(parent.items()))
    assert all(k*(k-1)>=2*k-2 for k in range(5))
    assert 4*52==208 and 2*103==206
    print('PASS: four unit boards require at least 104 terms modulo nine.')


if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=HERE,prefix='replay-') as temp:
        work=Path(temp)
        compile_tools(work)
        final(work)
