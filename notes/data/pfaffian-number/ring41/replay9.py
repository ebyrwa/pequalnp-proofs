"""Rebuild the modulo-nine lower bound from the attached C++ and Python sources."""
from collections import Counter,defaultdict
from itertools import product,permutations
from pathlib import Path
import argparse,os,subprocess,sys
source=Path(__file__).resolve().parent
sys.path.insert(0,str(source/'field'))
import replay as field
from weights9 import verify9
from separators import all_separators
def canonical_case(p,x):
    return min((tuple(p[sum(((i>>(2-j))&1)<<(2-k)for j,k in enumerate(g))]for i in range(8)),tuple(x[j]for j in g))for g in permutations(range(3)))
def read_slabs(f):
    lines=f.read_text().splitlines();k=1+720+13+15;n=int(lines[k]);out={}
    for j in range(n):
        q,*mat=lines[k+1+4*j:k+5+4*j];i,*p=map(int,q.split());t=[tuple(map(int,c.split()))for c in mat]
        out[canonical_case(p,t)]=i
    assert len(out)==n;return out
def run(work):
    work=work.resolve();work.mkdir(parents=True,exist_ok=True)
    ref=work/'field'
    field.replay(ref)
    def execute(exe,args,file,inp=None):
        path=work/file
        with path.open('w') as out:
            if inp is None:subprocess.run([str(exe),*map(str,args)],cwd=work,stdout=out,check=True)
            else:
                with Path(inp).open()as handle:subprocess.run([str(exe),*map(str,args)],cwd=work,stdin=handle,stdout=out,check=True)
        return path
    for name in ('RingCounts','Ring41','ring41pf_fastscalar','ring41pf_split','unitcuts','ring41sig','ring41moment'):
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++20','-O3',str(source/(name+'.cpp')),'-o',str(work/name)],check=True)
    execute(work/'RingCounts',[],'counts.txt')
    graph=execute(work/'Ring41',['graphs'],'graphs.txt')
    supports=lambda f:{tuple(sorted(tuple(map(int,z.split(',')))for z in l.split()[1:]))for l in f.read_text().splitlines()if l.startswith('shape ')}
    rs=supports(graph);assert len(rs)==52
    verify9(rs)
    all_separators(sorted(rs))
    unit=execute(work/'unitcuts',[],'unit.txt');units=set(map(int,unit.read_text().split()));assert len(units)==96
    small=work/'input-signatures.txt';small.write_text((ref/'small.in').read_text()+'96\n'+unit.read_text())
    for k in (15,16):
        path=execute(work/'ring41sig',[k],f'signature{k}.txt',small)
        vecs=[]
        for line in path.read_text().splitlines()[1:]:
            a,b,c=map(int,line.split());vecs.append((c,k-a-b+c,a-c,a,a+b-2*c))
        lo=tuple(map(min,zip(*vecs)));hi=tuple(map(max,zip(*vecs)))
        assert lo==(0,0,0,4,0) and hi==((11,10,9,12,14)if k==15 else(12,11,12,13,16))
    path=execute(work/'Ring41',['margins'],'margins.txt')
    x=[tuple(map(int,l.split()))for l in path.read_text().splitlines()[1:]];assert len(x)==110172
    out=execute(work/'ring41pf_fastscalar',[],'scalar.txt',path)
    ids=[int(l.split()[1])for l in out.read_text().splitlines()if l.startswith('orbit ')];assert len(ids)==7136
    color=work/'colors.in';color.write_text(str(len(ids))+'\n'+''.join(' '.join(map(str,[i,*x[i]]))+'\n'for i in ids))
    (work/'meta.in').write_text(''.join(f'{i} {sum(x[i][j]for j in (0,1,2,4,8,15))} 0\n'for i in ids))
    execute(work/'ring41pf_split',[16],'colors.txt',color)
    path=execute(ref/'pf_globals',[40,0,'meta.in','colors.txt'],'histograms.txt')
    raw=list(field.read_cases(path));assert len(raw)==1213;want=defaultdict(set)
    for p,g in raw:
        for a,ids in enumerate(g):
            for i in ids:want[i].add((p[7],p[[3,5,6][a]]))
    assert len(want)==709
    geo=(ref/'geometry.txt').read_text().splitlines();S=int(geo[0].split()[0]);cuts=[s for s in geo[17:]if int(s.split()[0])in units];assert len(cuts)==96
    with(work/'pf-fieldmoment.in').open('w')as dest:
        print(S,len(cuts),file=dest);print('\n'.join(geo[1:17]+cuts),file=dest);print(len(want),file=dest)
        for i,w in sorted(want.items()):print(i,*x[i],len(w),*(c for p in sorted(w)for c in p),file=dest)
    path=execute(work/'ring41moment',[0,1,1800,0],'moments.txt')
    ps={}
    for l in path.read_text().splitlines():
        i,flag,_,_,*w=l.split();assert flag=='COMPLETE'
        ps[int(i)]={tuple(map(int,z.split(':')[0].split(','))) for z in w}
    assert set(ps)==set(want)
    kept=set()
    for p,g in raw:
        for t in product(*g):
            if all((p[7],p[[3,5,6][a]])in ps[v]for a,v in enumerate(t)):kept.add(canonical_case(p,[x[i]for i in t]))
    base=read_slabs(ref/'pf-slabs.in')
    status={int(l.split()[0]):l.split()[1]for l in (ref/'slabs.txt').read_text().splitlines()[1:]}
    assert len(kept)==208 and all(v in base and status[base[v]]=='INFEASIBLE'for v in kept)
    print('All 208 candidate modulo-nine cases fail signed slice reconstruction. Three boards require at least 41 terms modulo nine.',flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--work-dir',type=Path,required=True);run(p.parse_args().work_dir)
