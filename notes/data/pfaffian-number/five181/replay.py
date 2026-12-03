"""Necessary pair tables for any 180-term five-board formula in characteristic three."""
from pathlib import Path
from collections import Counter
from itertools import product,combinations,combinations_with_replacement
import sys,subprocess,os,argparse
source=Path(__file__).resolve().parent
sys.path.insert(0,str(source/'near'))
from run import run as check_near
from geometry import A,B,group,sets4
dual=sorted({tuple(sum(x*y for x,y in zip(f,a))%3 for a in A)for f in product(range(3),repeat=6)if sum(f)%3==1})
single=set(range(16))-set(B)
def mass(x,f):return sum(v for v,w in zip(x,f)if w)
def allowed_axis(x,H):
    if sum(x[i]for i in single)==1:return False
    clips=[(v,mass(x,v)-70)for v in dual if mass(x,v)<=71]
    parents=list(range(len(clips)));different=[]
    def root(a):
        while parents[a]!=a:a=parents[a]
        return a
    for i,(v,e)in enumerate(clips):
        for j,(w,f)in enumerate(clips[:i]):
            pos=sum(z for z,a,b in zip(x,v,w)if a and a==b)
            neg=sum(z for z,a,b in zip(x,v,w)if a*b and a!=b)
            plus=sum(z for z,a,b in zip(x,v,w)if(a+b)%3)
            minus=sum(z for z,a,b in zip(x,v,w)if(a-b)%3)
            lost=2*(e+f)
            opts=[(a,b)for a,b in H if a>=pos-lost and b>=neg-lost and a+b>=pos+neg-lost and 140-a-2*b<=plus and 140-2*a-b<=minus]
            if not opts:return False
            if (70,0)not in opts:different.append((i,j))
            if opts==[(70,0)]:parents[root(i)]=root(j)
    return all(root(i)!=root(j)for i,j in different)
def margins(work,H):
    def run(k,q):
        return [tuple(map(int,l.split()))for l in subprocess.check_output([str(work/'near_ternary'),str(k),str(q)],text=True).splitlines()]
    xs=run(180,70);assert len(xs)==4482
    xs=[x for x in xs if allowed_axis(x,H)];assert len(xs)==28
    uniform=tuple(0 if i in single else 18 for i in range(16))
    assert uniform in xs
    stats={}
    for x in xs:
        tight=[v for v in dual if mass(x,v)<=71]
        free=[j for j in range(16)if x[j] and all(not f[j]for f in tight)]
        stats[x]=(sum(x[i]for i in single),free,sum(x[j]for j in free))
    def compatible(x,y):
        sx,fx,cx=stats[x];sy,fy,cy=stats[y]
        if sx>cy or sy>cx:return False
        if x==y and x!=uniform:
            # Equal mass forces an entire label fiber on each side.
            assert sx==cx==18 and len(fx)==1 and fx[0] in B
            assert any(mass(x,f)==70 and sum(x[i]for i in single if f[i])!=7 for f in dual)
            return False
        return True
    for x,y in combinations_with_replacement(xs,2):
        if x!=uniform and y!=uniform:assert not compatible(x,y)
    print('4482 normalized margins; 28 survive signed distances. At most one axis is nonuniform.',flush=True)
    raw=run(72,28)
    patterns={tuple(x[B[j]]for j in g)for x in raw if all(x[i]==0 for i in single)for g in group}
    assert len(patterns)==175
    return patterns

def run(work):
    work=work.resolve();work.mkdir(parents=True,exist_ok=True)
    near=work/'near';check_near(near)
    H=[]
    for l in (near/'signed-overlap.txt').read_text().splitlines():
        if l.startswith('overlap '):
            i,n=int(l.split()[1]),int(l.split()[3]);H.append((i-n,n))
    pats=margins(near,H)
    for name in ('Columns','PairTables'):
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++20','-O3',str(source/(name+'.cpp')),'-o',str(work/name)],check=True)
    blocks=sorted(sets4);bm=' '.join(map(str,blocks))
    rs=subprocess.check_output([str(work/'Columns')],input=bm+'\n',text=True).splitlines();assert len(rs)==535
    inp=[bm]+[' '.join(map(str,g))for g in sorted(group)]+[str(len(rs)),*rs,str(len(pats))]+[' '.join(map(str,r))for r in sorted(pats)]
    out=subprocess.check_output([str(work/'PairTables')],input='\n'.join(inp)+'\n',text=True).splitlines()
    mats=[tuple(tuple(v>>(3*(9-j))&7 for j in range(10))for v in map(int,l.split()[1:]))for l in out if l.startswith('table ')]
    assert len(mats)==15
    stats=[]
    for m in mats:
        cells=[(i,j)for i,r in enumerate(m)for j,a in enumerate(r)if a]
        T=[{(i,j)for i,j in cells if (a>>i)&(b>>j)&1}for a,b in product(blocks,repeat=2)]
        T=[t for t in T if sum(m[i][j]for i,j in t)==28]
        assert set.union(*T)==set(cells)
        missing=[(x,y)for x,y in combinations(cells,2)if not any(x in t and y in t for t in T)]
        degree=Counter(v for e in missing for v in e)
        stats.append(dict(singles=sum(m[i][j]==1 for i,j in cells),
            collisions=sum(m[i][j]*(m[i][j]-1)//2 for i,j in cells),
            eligible=sum(m[i][j] for i,j in degree),
            common=sum(a==c or b==d for (a,b),(c,d)in missing),
            cap=sum(min(m[a][b],m[c][d])for (a,b),(c,d)in missing),
            incidences=sum(m[i][j]*min(3,degree[i,j])for i,j in cells),
            largest=max(m[i][j]for i,j in cells)))
    print('Every nonempty cell of every candidate belongs to a tight 28-term cut. All five axes are uniform.',flush=True)
    ids=list(range(15))
    def coverage(ids):return [i for i in ids if stats[i]['eligible']>=180-max(stats[j]['singles']for j in ids)]
    ids=coverage(ids);assert len(ids)==5 and all(not stats[i]['common']for i in ids)
    def pair_flags(m):
        out=[]
        for b in blocks:
            margin=tuple(sum(m[i][j]for i in range(10)if b>>i&1)for j in range(10))
            tight=[u for u in blocks if sum(margin[j]for j in range(10)if u>>j&1)==28]
            span={0}
            for u in tight:span|={z^u for z in span}
            out.append((1023 in span,len({v%2 for v in margin})==1))
        return out
    # Two other axes remain available to test parity in either orientation.
    assert all(all(covered for covered,uniform in pair_flags(mm))for i in ids for mm in (mats[i],tuple(zip(*mats[i]))))
    ids=[i for i in ids if all(all(uniform for covered,uniform in pair_flags(mm))for mm in (mats[i],tuple(zip(*mats[i]))))]
    assert len(ids)==1
    m=mats[ids[0]]
    cells=[(i,j)for i,r in enumerate(m)for j,c in enumerate(r)if c]
    tight=[{(i,j)for i,j in cells if (a>>i)&(b>>j)&1}for a,b in product(blocks,repeat=2)]
    tight=[t for t in tight if sum(m[i][j]for i,j in t)==28]
    missing={(u,v)for u,v in combinations(cells,2)if all(u not in t or v not in t for t in tight)}
    assert len(missing)==90
    assert all((v,w) not in missing or (u,w) not in missing for u,v in missing for w in cells if w>v)
    sizes=Counter(m[i][j]for i,j in cells)
    assert sizes=={1:30,2:60,3:10}
    print('One pair table survives the parity constraints. Its 90 uncovered cell pairs form a triangle-free graph.',flush=True)
    print('A disjoint pair table needs ten triple cells. Each would require a triangle. Five boards require at least 181 terms.',flush=True)
    (work/'final-table.txt').write_text('\\n'.join(' '.join(map(str,r))for r in m)+'\\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--work-dir',type=Path,required=True);run(p.parse_args().work_dir)