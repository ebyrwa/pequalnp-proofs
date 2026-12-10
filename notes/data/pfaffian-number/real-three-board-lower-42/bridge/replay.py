from pathlib import Path
from collections import defaultdict
from itertools import product
from math import prod
from subprocess import run
import argparse, json, os, sys, tempfile
import initial
ROOT=Path(__file__).resolve().parent

def parse_cases(path):
    for line in path.read_text().splitlines():
        if not line.startswith('case '):continue
        h,*axes=line.split(' / ')
        yield tuple(map(int,h.split()[1:])),[list(map(int,a.split())) for a in axes]

def joint_query(h,a):
    pool=[[0]*4 for _ in range(2)]
    for i,n in enumerate(h):
        b,c=[i>>(2-j)&1 for j in range(3) if j!=a]
        pool[(i>>(2-a))&1][2*b+c]=n
    mixed=sorted((pool[1][j],pool[0][j]) for j in (1,2))
    return (*mixed[0],*mixed[1],pool[1][3],pool[0][3])

def runbridge(d,checkpoint=None):
    d.mkdir(parents=True,exist_ok=True)
    def cmd(args,*,out=None):
        print('Running',Path(str(args[0])).name,' '.join(Path(str(v)).name for v in args[1:]),flush=True)
        if out:
            with out.open('wb') as sink:run(list(map(str,args)),cwd=d,stdout=sink,check=True)
        else:run(list(map(str,args)),cwd=d,check=True)
    for name, sources, args in [
        ('geometry',['geometry.cpp'],[]),('degree',['pf41_degree.cpp'],[]),('single',['one_axis.cpp'],[]),
        ('joint',['pf41_joint.cpp','pf41_jointweights.cpp'],['-DUSE_JOINT_WEIGHTS'])]:
        cmd([os.environ.get('CXX','g++'),'-O3','-std=c++20',*args,*[ROOT/'src'/f for f in sources],'-o',d/name])
    geo=d/'geometry.txt';cmd([d/'geometry'],out=geo)
    if checkpoint:
        src=Path(checkpoint)
        initial_file=src/'pf41-work/global.log'
        raw=src/'pf-gen41-lowmemory.in'
        refined=src/'pf41-work/refined.in'
    else:
        initial_file=initial.full(d);raw=d/'margins.txt';refined=d/'refined.in'
    initial.verify_global(initial_file)
    from gauge import audit
    audit([h for h,axes in parse_cases(initial_file)])
    degrees=d/'degrees.txt'
    cmd([d/'degree',geo,refined,initial_file,'1'],out=degrees)
    candidates=list(parse_cases(degrees))
    print('Degree filter',len(candidates),sum(prod(map(len,axes))for _,axes in candidates),flush=True)
    assert len(candidates)==5637
    xs=raw.read_text().splitlines()[1:]
    sreq,jreq=json.loads((ROOT/'hints.json').read_text())
    def write(requests,file,header=''):
        grouped=defaultdict(list)
        for i,*key in requests:grouped[i].append(key)
        with file.open('w')as out:
            if header:print(header.rstrip(),file=out)
            print(len(grouped),file=out)
            for i,rows in sorted(grouped.items()):
                print(i,xs[i],len(rows),file=out)
                for rec in rows:print(*rec,file=out)
    sp=d/'single.in';jp=d/'joint.in'
    write(sreq,sp,geo.read_text());write(jreq,jp)
    sr=d/'single.log';jr=d/'joint.log'
    cmd([d/'single',sp,15000000],out=sr)
    cmd([d/'joint',geo,jp,1000000,1],out=jr)
    single=set()
    expected=defaultdict(set)
    for i,s,b in sreq:expected[i].add((s,b))
    for ln in sr.read_text().splitlines():
        i,kind,leaf,nodes,*pairs=ln.split();i=int(i)
        if kind!='COMPLETE':continue
        allowed={tuple(map(int,z.split(':')[0].split(',')))for z in pairs}
        for s,b in expected[i]-allowed:single.add((i,s,b))
    joint={tuple(map(int,line.split()[:-1]))for line in jr.read_text().splitlines()if line.endswith(' NO')}
    print('Confirmed claims',len(single),'of',len(sreq),'scalar;',len(joint),'of',len(jreq),'joint',flush=True)
    final={}
    for h,axes in candidates:
        v=[[i for i in ids if (i,h[7],h[(3,5,6)[a]])not in single and (i,*joint_query(h,a))not in joint]for a,ids in enumerate(axes)]
        if all(v):final[h]=v
    checked=json.loads((ROOT.parent/'checker/cases.json').read_text());target={tuple(h):axes for h,axes in checked['cases']}
    missing=[(h,v)for h,v in final.items()if h not in target or any(set(g)-set(t) for g,t in zip(v,target[h]))]
    (d/'missing.json').write_text(json.dumps(missing,separators=(',',':')))
    print('Remaining',len(final),'histograms;',sum(prod(map(len,r))for r in final.values()),'triples; outside checkpoint:',len(missing))
    assert not missing
    wanted={i for axes in target.values() for ls in axes for i in ls}
    assert set(map(int,checked['margins']))==wanted
    for i in wanted: assert list(map(int,xs[i].split()))==checked['margins'][str(i)]
    print('PASS: all unrestricted 41-term real formulas enter the listed checkpoint.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);p.add_argument('--initial-checkpoint',type=Path)
 a=p.parse_args();runbridge(a.work.resolve(),a.initial_checkpoint)
