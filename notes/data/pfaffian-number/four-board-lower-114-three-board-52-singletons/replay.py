"""Exclude a three-board formula of length 42 with 48 through 51 singleton occurrences."""
import argparse
from collections import defaultdict
from itertools import combinations,product
import json,os,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from lowhist import generate
from route import query

ROOT=Path(__file__).resolve().parent
LABELS=[(1,*v)for v in product((1,-1),repeat=5) if v.count(-1)%2]
def pop(h,a):
    return sum(n for i,n in enumerate(h) if i>>(2-a)&1)

def check_weights(rows,x):
    cov=[tuple(-1 if j in sub else 1 for j in range(6)) for sub in combinations(range(6),2)]
    rows=set(rows)
    assert len(rows)==10
    conflict=separated=0
    for record in rows:
        part=[record[i:i+4]for i in range(0,64,4)]
        assert list(map(sum,part))==x
        n=[q[3] for q in part]
        fixed={}
        consistent=True
        for w in cov:
            s=[sum(a*b for a,b in zip(w,c))//4 for c in LABELS]
            shape=[sum(q[j]for q,g in zip(part,s)if g)for j in range(4)]
            if sum(shape)!=15 or shape[-1]!=3:continue
            assert shape==[10,1,1,3]
            for j,(g,count) in enumerate(zip(s,n)):
                if not g or not count:continue
                value=g*3*count
                if j in fixed and fixed[j]!=value:
                    assert abs(fixed[j]-value) in (6,12)
                    consistent=False
                fixed[j]=value
        if not consistent:
            conflict+=1
            continue
        u=[18-sum(v*LABELS[j][k]for j,v in fixed.items())for k in range(6)]
        free=[j for j,p in enumerate(n) if p and j not in fixed]
        assert len(free)==2
        assert any(abs(u[i]-g*u[k])==6 and all(LABELS[j][i]==g*LABELS[j][k] for j in free)
                   for i,k in combinations(range(6),2) for g in (1,-1))
        separated+=1
    assert (conflict,separated)==(4,6)
    print('Ten local color assignments: four contradictory weights and six surviving-coordinate differences of six.',flush=True)

def replay(work,previous=None):
    work.mkdir(parents=True,exist_ok=True)
    def call(args,name=None,src=None):
        print('Running',Path(str(args[0])).name,flush=True)
        with open(name or os.devnull,'wb') as out, open(src or os.devnull,'rb') as inp:
            subprocess.run(list(map(str,args)),stdout=out,stdin=inp,check=True,cwd=work)
    for name in ['margins','geometry','signature','profile','exactcolors','enumerate']:
        call([os.environ.get('CXX','g++'),'-O3','-std=c++20',ROOT/'src'/f'{name}.cpp','-o',work/name])
    geo=work/'geometry.txt'
    call([work/'geometry'],geo)
    lines=geo.read_text().splitlines();head=lines[0]
    blocks=[int(l.split()[0])for l in lines[17:]]
    sigin=work/'sig.in';sigin.write_text(head+'\n'+' '.join(map(str,blocks))+'\n')
    sig=work/'sig.txt';call([work/'signature',16],sig,sigin)
    body=sig.read_text().splitlines()
    assert body[0]=='margins 147007 directional signatures 471'
    profile16={tuple(map(int,l.split()))for l in body[1:]}
    def allones(h):
        for a in range(3):
            if pop(h,a)!=16:continue
            q=[0]*4
            for i,n in enumerate(h):
                if i>>(2-a)&1:
                    b,c=[i>>(2-j)&1 for j in range(3)if a!=j]
                    q[2*b+c]+=n
            u,v=q[2]+q[3],q[1]+q[3]
            if (u,v,q[3]) not in profile16 or (v,u,q[3]) not in profile16:return False
        return True
    hs=[h for h in generate(42,51)if 48<=sum(pop(h,a)for a in range(3))<=51 and allones(h)]
    assert len(hs)==24207
    hin=work/'hist.txt';hin.write_text(str(len(hs))+'\n'+'\n'.join(' '.join(map(str,h))for h in hs)+'\n')
    xfile=previous/'margins.txt' if previous else work/'margins.txt'
    if not previous:call([work/'margins',42,13],xfile)
    out=work/'axes.txt';call([work/'profile',geo,hin,xfile],out)
    opts=defaultdict(set)
    for l in out.read_text().splitlines():
        tag,i,*keys=l.split();assert tag=='axis'
        for k in keys:opts[int(k)].add(int(i))
    hints=json.loads((ROOT/'hints.json').read_text());assert len(hints)==4254
    queries=defaultdict(list)
    for i,*q in hints:queries[i].append(tuple(q))
    rows={}
    with xfile.open()as f:
        assert int(next(f))==1555056
        for i,l in enumerate(f):
            if i in queries or i==1458730:rows[i]=list(map(int,l.split()))
    def requests(path,wanted):
        with path.open('w')as f:
            print(len(wanted),file=f)
            for i,qs in sorted(wanted.items()):
                print(i,*rows[i],len(qs),file=f)
                for q in sorted(qs):print(*q,file=f)
    req=work/'req.txt';requests(req,queries)
    ans=work/'exact.txt';call([work/'exactcolors',geo,req,sig,55000000],ans)
    excluded={tuple(map(int,r.split()[:7]))for r in ans.read_text().splitlines()if r.split()[7]=='NO'}
    assert excluded==set(map(tuple,hints))
    saved=[]
    for k,h in enumerate(hs):
        axes=[]
        for a in range(3):
            if pop(h,a)>21:
                axes.append(None)
                continue
            vals=[i for i in opts[3*k+a] if (i,*query(h,a))not in excluded]
            if not vals:break
            axes.append(vals)
        if len(axes)==3:saved.append((h,axes))
    expected=(20,2,2,2,2,2,2,10)
    assert saved==[(expected,[[1458730],[1458730],[1458730]])]
    print('24,207 histograms; 4254 exact refusals; one rooted triple remains.',flush=True)
    last=work/'last.in';requests(last,{1458730:[query(expected,0)]})
    placements=work/'last.txt';call([work/'enumerate',geo,last,sig,45000000],placements)
    result=placements.read_text().splitlines();assert result[-1].split()[7]=='NO'
    # In enumeration mode each actual assignment is printed, then the search
    # continues. NO here means the complete traversal ended below its budget.
    check_weights([tuple(map(int,l.split()))for l in result[:-1]],rows[1458730])
    from four import check_four
    check_four()
    print('PASS: every 42-term three-board formula has at least 52 singleton occurrences outside characteristics two and three.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--work',type=Path);p.add_argument('--previous',type=Path)
    opts=p.parse_args()
    if opts.work:replay(opts.work.resolve(),opts.previous.resolve() if opts.previous else None)
    else:
        with TemporaryDirectory()as tmp:replay(Path(tmp),opts.previous.resolve()if opts.previous else None)
