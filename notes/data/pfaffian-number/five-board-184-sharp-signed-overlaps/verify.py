"""Exhaust signed overlaps of the two published 184-term five-board formulas."""
from argparse import ArgumentParser
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
import os,re,shutil,subprocess

HERE=Path(__file__).resolve().parent
B=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)==3]
P=list(permutations(range(6)));boards=list(permutations(range(5)))
labels=[[B.index(tuple(v[q[0]]*v[j]for j in q))for v in B]for q in P]
signs=[[v[q[0]]for v in B]for q in P]
perms=list(permutations(range(3)))

def maskvec(mask):
    return tuple((-1)**(sum(p[i]>p[j]for i in range(3)for j in range(i+1,3))+
                         sum((mask>>(3*i+k))&1 for i,k in enumerate(p)))for p in perms)

def recover(w):
    out=[]
    for ln in (HERE/f'five184-{w}.txt').read_text().splitlines():
        if ln.startswith('#')or not ln:continue
        vals=[maskvec(int(z))for z in ln.split()]
        out.append((tuple(B.index(tuple(a[0]*x for x in a))for a in vals),prod(a[0]for a in vals)))
    assert len(out)==len(dict(out))==184
    for I in combinations(range(5),3):assert len({tuple(t[i]for i in I)for t,s in out})==184
    return out

def evaluate(word):
    # Dense expansion on the 6^5 matching tuples, with exact signed integers.
    ev=[0]*7776
    for t,c in word.items():
        v=[c]
        for i in t:v=[a*b for a in v for b in B[i]]
        ev=[a+b for a,b in zip(ev,v)]
    assert all(a%3==1 for a in ev)

def compose(p,q):return tuple(p[i]for i in q)

def representatives(gl,gr):
    seen=set();reps=[]
    for i,q in enumerate(boards):
        if q not in seen:
            orb={compose(a,compose(q,b))for a in gr for b in gl}
            assert not seen.intersection(orb)
            seen|=orb;reps.append((i,len(orb)))
    assert len(seen)==120
    return reps

def native(p):return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:]if os.name=='nt'else str(p)
def run():
    ap=ArgumentParser();ap.add_argument('--work',type=Path,default=Path('work'))
    wd=ap.parse_args().work.resolve();wd.mkdir(parents=True,exist_ok=True)
    pre=['wsl'] if os.name=='nt'else[]
    fn=wd/'Overlap184'
    subprocess.run(pre+['g++','-std=c++20','-O3',native(HERE/'Overlap184.cpp'),'-o',native(fn)],check=True)
    src=[recover(0),recover(12)]
    for q in src:evaluate(dict(q))
    with (wd/'grid-cycle.txt').open('w')as f:
        for l,s in zip(labels,signs):print(*l,*s,file=f)
        for w,q in zip((0,12),src):
            print(w,file=f)
            for t,s in q:print(*t,s,file=f)
    groups=[]
    for i in (0,1):
        log=subprocess.check_output(pre+['bash',native(HERE/'board-auto.sh'),str(i)],cwd=wd,text=True)
        (wd/f'auto-{i}.log').write_text(log)
        g={boards[int(m.group(1))]for l in log.splitlines()if 'Best I+M=184' in l
           and (m:=re.search(r'board perm (\d+) ',l))}
        assert len(g)==(12 if i==0 else 120)and all(compose(a,b)in g for a in g for b in g)
        groups.append(g)
    print('Board permutation stabilizers:',len(groups[0]),len(groups[1]),flush=True)
    for a,b,wanted in ((0,0,88),(0,1,84),(1,1,76)):
        double=representatives(groups[a],groups[b]);print('Board double cosets',a,b,double,flush=True)
        best=[0,0,0];example=None
        for k,_ in double:
            log=subprocess.check_output(pre+[native(fn),str(a),str(b),str(k),'0','720','0','64'],cwd=wd,text=True)
            (wd/f'compare-{a}-{b}-{k}.log').write_text(log)
            m=re.search(r'distinct max I=(\d+), M=(\d+), I\+M=(\d+)',log)
            scores=[int(x)for x in m.groups()]
            if scores[2]>best[2]:
                g=[list(map(int,l.split()[1:]))for l in log.splitlines()if l.startswith('witness ')]
                example=(k,g[-1])
            best=[max(x,y)for x,y in zip(best,scores)]
        assert best==[wanted,wanted,2*wanted]
        k,data=example;*maps,i,m=data
        left={tuple(labels[g][e]for g,e in zip(maps,t)):s*prod(signs[g][e]for g,e in zip(maps,t))for t,s in src[a]}
        right={tuple(t[j]for j in boards[k]):s for t,s in src[b]}
        shared=left.keys()&right.keys();assert (len(shared),sum(left[t]!=right[t]for t in shared))==(i,m)==(wanted,wanted)
        total={t:(-left.get(t,0)-right.get(t,0))%3 for t in left.keys()|right.keys()}
        merged={t:1 if s==1 else -1 for t,s in total.items()if s}
        assert len(merged)==368-sum((i,m))
        evaluate(merged)
        print('Maxima I/M/(I+M):',*best,'minimum signed sum length',len(merged),'all 7,776 coefficients verified.',flush=True)
    e=list(combinations(range(6),2))
    families=[]
    for n in range(5,7):
        for fam in combinations(e,n):
            if all(set(s)&set(t)for s,t in combinations(fam,2)):families.append(fam)
    assert len(families)==6 and all(len(x)==5 and len(set.intersection(*(set(q)for q in x)))==1 for x in families)
    print('Every pairwise intersecting five-edge family in K6 is a star. There are six such families and no intersecting six-edge family.')

if __name__=='__main__':run()
