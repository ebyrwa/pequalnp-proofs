"""Exact two-board classification and the three-board lower bound modulo nine."""
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
from collections import Counter
import os
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
LABELS = [(1,)+a for a in product((1,-1),repeat=5) if a.count(-1)%2]
SINGLE = [int(sum(a)!=0) for a in LABELS]
GROUP = {tuple(LABELS.index(tuple(c[i]*c[p[0]] for i in p)) for c in LABELS)
         for p in permutations(range(6))}


def finite_rank(columns):
    a=[[x%3 for x in c] for c in columns]
    r=0
    for j in range(len(a[0])):
        h=next((i for i in range(r,len(a)) if a[i][j]),None)
        if h is None:
            continue
        a[r],a[h]=a[h],a[r]
        w=a[r][j]
        a[r]=[t*w%3 for t in a[r]]
        for i in range(r+1,len(a)):
            w=a[i][j]
            a[i]=[(x-w*y)%3 for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a): break
    return r


def classify(work,log):
    rowcount=0
    for line in log.splitlines():
        if line.startswith('orbits'):
            continue
        a,b,c,tested,passed=map(int,line.split())
        if passed:
            assert (a,b,c)==(9,9,8)
        rowcount+=tested
    assert rowcount==76032
    witness=[tuple(map(int,r.split())) for r in (HERE/'witness.txt').read_text().splitlines()]
    assert len(witness)==13
    assert all(sum(z*LABELS[i][h]*LABELS[j][k] for i,j,z in witness)==4
               for h,k in product(range(6),repeat=2))
    original={(i,j) for i,j,c in witness}
    sols=[]
    for line in (work/'graphs13.txt').read_text().splitlines():
        supp={divmod(int(w),16) for w in line.split()}
        assert len(supp)==13
        aa={i for i,j in supp};bb={j for i,j in supp}
        left=[g for g in GROUP if {g[i] for i,j in original}==aa]
        right=[g for g in GROUP if {g[j] for i,j in original}==bb]
        assert any({(g[i],h[j]) for i,j in original}==supp for g in left for h in right)
        assert finite_rank([[a*b for a in LABELS[i] for b in LABELS[j]] for i,j in supp])==13
        sols.append(supp)
    assert len(sols)==6
    print('One orbit among 76,032 labeled-support tests with fixed colored representatives.')
    print('The six accepting supports all have rank 13 modulo three. Every optimum has colors (9,9,8).')


def exclude(work):
    cuts=[int(m) for t,m in (row.split() for row in (work/'cuts.txt').read_text().splitlines()) if t=='0']
    margins=[tuple(map(int,line.split())) for line in (work/'axis37.txt').read_text().splitlines()]
    assert len(cuts)==96 and len(margins)==77
    totals=[sum(a*b for a,b in zip(x,SINGLE)) for x in margins]
    allowed=[]
    for x in margins:
        tight=[c for c in cuts if sum(x[i] for i in range(16) if c>>i&1)==13]
        visits=[sum(c>>i&1 for c in tight) for i in range(16)]
        # A term carrying an opposite singleton contributes at most its number
        # of visits to the tight restrictions. Use the largest visits first.
        cap=sorted((v for v,num in zip(visits,x) for _ in range(num)),reverse=True)
        allowed.append({s for s in set(totals) if sum(cap[:s])>=9*len(tight)})
    compatible=lambda i,j:totals[j] in allowed[i] and totals[i] in allowed[j]
    pairs=[(i,j) for i,j in combinations_with_replacement(range(len(margins)),2) if compatible(i,j)]
    triples=[(i,j,k) for i,j in pairs for k in range(j,len(margins)) if compatible(i,k) and compatible(j,k)]
    assert not triples
    print('At length 37 the 15,498 axial margins have 77 orbits.')
    print('Compatible unordered axial pairs:',len(pairs),'and compatible triples:',len(triples))
    print('PASS: the unit on three boards needs at least 38 terms modulo nine and at every higher power of three.')


def main():
    with tempfile.TemporaryDirectory(dir=HERE,prefix='replay-') as temp:
        work=Path(temp)
        for source,args in [('colors',['13']),('supports',[]),('axes',['37'])]:
            exe=work/source
            subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O3',str(HERE/(source+'.cpp')),'-o',str(exe)],check=True)
            res=subprocess.run([str(exe),*args],cwd=work,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                               check=True,text=True).stdout
            print(res.strip(),flush=True)
            if source=='colors':
                assert '13 labelled 2880 orbits 23' in res and 'passed 56 colors 18' in res
            if source=='supports':
                classify(work,res)
            if source=='axes':
                assert '37 labelled 15498 orbits 77' in res
                exclude(work)


if __name__=='__main__':
    main()
