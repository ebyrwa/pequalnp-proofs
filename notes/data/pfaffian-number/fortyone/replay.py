"""Rebuild the length-40 exclusion from the 13- and 14-term classifications."""
import argparse
import json
import os
import subprocess
from collections import Counter,defaultdict
from itertools import permutations,product
from pathlib import Path
from tempfile import TemporaryDirectory
from weights import verify

SOURCE=Path(__file__).resolve().parent
CANONICAL=[(0,0,1),(1,1,1),(2,2,1),(3,15,-1),(4,4,1),(4,8,1),
           (8,4,1),(8,8,1),(12,12,-1),(13,13,-1),(14,14,-1),(15,3,-1),(15,15,2)]

def canonical(p,t):
    out=[]
    for g in permutations(range(3)):
        h=tuple(p[sum(((i>>(2-j))&1)<<(2-k)for j,k in enumerate(g))]for i in range(8))
        out.append((h,tuple(t[j]for j in g)))
    return min(out)

def read_cases(path):
    for line in path.read_text().splitlines():
        first,*gs=line.split(" / ")
        assert first.startswith("case ") and len(gs)==3
        yield tuple(map(int,first.split()[1:])),[tuple(map(int,g.split()))for g in gs]

def count_mismatches(p,axis,own):
    others=[j for j in range(3)if j!=axis]
    return sum(n for i,n in enumerate(p)if (i>>(2-axis))&1==own and
               ((i>>(2-others[0]))&1)!=((i>>(2-others[1]))&1))

def elementary(p,t,x,S,cuts):
    for a,idx in enumerate(t):
        margin=x[idx]
        blocks=[mask for mask,sign in cuts if any(sign) and sum(z for j,z in enumerate(margin)if(mask>>j)&1)==14]
        if not blocks:continue
        degree=[sum((m>>i)&1 for m in blocks)for i in range(16)]
        mass=0;mis=0
        for own,ss in ((1,p[7]),(0,p[[3,5,6][a]])):
            slots=sorted((degree[j]for j in range(16)if(S>>j)&1==own for _ in range(margin[j])),reverse=True)
            mass+=sum(slots[:ss])
            count=count_mismatches(p,a,own);mis+=sum(slots[ss:ss+count])
        # At equality all cuts have seven SS terms. Their mismatch count is four.
        if mass==7*len(blocks) and mis<4*len(blocks):return True
    return False

def replay(work):
    work.mkdir(parents=True,exist_ok=True)
    programs=('geometry','minimum13','supports14','pf_generate','pf_fastscalar','pf_signature','pf_split','pf_globals','pf_fieldmoment','pf_slabs')
    for prog in programs:
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++20','-O3',str(SOURCE/(prog+'.cpp')),'-o',str(work/prog)],check=True)
    def run(prog,args,out,inp=None,env=None):
        with (work/out).open('w')as f:
            if inp:
                with(work/inp).open()as src:subprocess.run([str(work/prog),*map(str,args)],cwd=work,stdin=src,stdout=f,check=True,env=env)
            else:subprocess.run([str(work/prog),*map(str,args)],cwd=work,stdout=f,check=True,env=env)
        return work/out
    geo=run('geometry',[],'geometry.txt').read_text().splitlines();S,ncuts=map(int,geo[0].split())
    A=[tuple(map(int,s.split()))for s in geo[1:17]]
    cuts=[(int(s.split()[0]),tuple(map(int,s.split()[1:])))for s in geo[17:]]
    assert len(cuts)==ncuts==127 and len([1 for _,g in cuts if any(g)])==15
    small=run('minimum13',[],'minimum13.txt').read_text().splitlines()
    larger=run('supports14',[0,14],'supports14.txt').read_text().splitlines()
    verify(A,S,CANONICAL,small,larger)
    print('Checked the minimum 13-term orbit and 52 candidate 14-term orbits by exact integer minors.',flush=True)
    (work/'small.in').write_text(f"{S} {ncuts}\n"+' '.join(str(m)for m,_ in cuts)+'\n')
    lower={15:(1,0,0,4,0),16:(1,0,0,4,0)}
    upper={15:(11,10,9,12,14),16:(12,11,11,13,15)}
    for k in (15,16):
        lines=run('pf_signature',[k],f'signature{k}.txt','small.in').read_text().splitlines()
        for line in lines[1:]:
            a,b,c=map(int,line.split());values=(c,k-a-b+c,a-c,a,a+b-2*c)
            assert all(l<=v<=h for l,v,h in zip(lower[k],values,upper[k]))
    print('Verified one-copy color bounds for the 15- and 16-term relaxations.',flush=True)
    margins=run('pf_generate',[40,13],'margins.txt').read_text().splitlines()
    x=[tuple(map(int,l.split()))for l in margins[1:]];assert len(x)==int(margins[0])==44103
    scalar=run('pf_fastscalar',[],'scalar.txt','margins.txt').read_text().splitlines()
    ids=[int(l.split()[1])for l in scalar if l.startswith('orbit ')];assert len(ids)==7071
    (work/'colors.in').write_text(str(len(ids))+'\n'+''.join(' '.join(map(str,(i,*x[i])))+'\n'for i in ids))
    (work/'metadata.in').write_text(''.join(f"{i} {sum(x[i][j]for j in range(16)if (S>>j)&1)} 0\n"for i in ids))
    run('pf_split',[16],'colors.txt','colors.in')
    path=run('pf_globals',[40,0,'metadata.in','colors.txt'],'histograms.txt')
    raw=list(read_cases(path));wanted=defaultdict(set)
    for p,group in raw:
        for a,cls in enumerate(group):
            for i in cls:wanted[i].add((p[7],p[[3,5,6][a]]))
    assert len(raw)==1212 and len(wanted)==708
    with(work/'pf-fieldmoment.in').open('w')as f:
        print(*geo,sep='\n',file=f);print(len(wanted),file=f)
        for i,opts in sorted(wanted.items()):
            print(i,*x[i],len(opts),*(v for z in sorted(opts)for v in z),file=f)
    lines=run('pf_fieldmoment',[0,1,1800,0],'moments.txt').read_text().splitlines();fields={}
    for line in lines:
        i,flag,nodes,leaves,*ds=line.split();assert flag=='COMPLETE',line
        opts={}
        for item in ds:
            k,v=item.split(':');opts[tuple(map(int,k.split(',')))]=set(map(int,v.rstrip(',').split(',')))
        fields[int(i)]=opts
    assert len(fields)==708
    kept={}
    for p,gr in raw:
        for t in product(*gr):
            possible=[fields[v].get((p[7],p[[3,5,6][a]]),set())for a,v in enumerate(t)]
            if any(not v for v in possible):continue
            restricted=[v for v in possible if 0 not in v]
            allowed=set.intersection(*restricted)if restricted else {0}
            if allowed:
                k=canonical(p,t);assert k not in kept or allowed==kept[k];kept[k]=allowed
    tally=Counter(tuple(sorted(v))for v in kept.values())
    assert tally=={(0,):207,(5,):146,(5,7):12,(7,):8},tally
    print('Candidate histograms and normalized margins after local weight tests:',dict(sorted(tally.items())),flush=True)
    pending=[];eliminated=0
    for (p,t),allowed in sorted(kept.items()):
        if elementary(p,t,x,S,cuts):eliminated+=1;continue
        pending.append((p,t))
        assert all(any(any(sg) and sum(x[i][j]for j in range(16)if (m>>j)&1)==13 for m,sg in cuts)for i in t)
    with(work/'pf-slabs.in').open('w')as f:
        print(S,file=f)
        for q in permutations(range(6)):
            flips=[v[q[0]]for v in A];g=[A.index(tuple(s*v[j]for j in q))for s,v in zip(flips,A)]
            print(*g,*flips,file=f)
        for edge in CANONICAL:print(*edge,file=f)
        for _,sg in cuts:
            if any(sg):print(*sg,file=f)
        print(len(pending),file=f)
        for j,(p,t)in enumerate(pending):
            print(j,*p,file=f)
            for i in t:print(*x[i],file=f)
    log=run('pf_slabs',[1800,f'0:{len(pending)-1}'],'slabs.txt').read_text().splitlines()
    checked={int(l.split()[0]):l.split()[1]for l in log[1:]}
    assert len(checked)==len(pending) and set(checked.values())=={'INFEASIBLE'},checked
    print(f'Excluded {eliminated} cases by incidence counts and {len(checked)} by signed slice reconstruction. Lower bound 41.',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--work-dir',type=Path);a=parser.parse_args()
    if a.work_dir:replay(a.work_dir.resolve())
    else:
        with TemporaryDirectory()as name:replay(Path(name).resolve())
