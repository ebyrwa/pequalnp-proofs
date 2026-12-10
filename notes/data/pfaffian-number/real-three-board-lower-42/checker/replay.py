"""Build and run the exact search from the archived cases and one positive witness."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from itertools import product
from pathlib import Path

SRC = Path(__file__).resolve().parent
suffix = '.exe' if os.name == 'nt' else ''

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,help='optional path for the full list of remaining records')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as name:
        d=Path(name)
        for file in ['cases.json','formula45.txt']:
            shutil.copyfile(SRC/file,d/file)
        def command(args,out=None,work=d):
            print('Running',Path(args[0]).name,*[Path(str(z)).name for z in args[1:]],flush=True)
            if out:
                with (work/out).open('w') as f:
                    subprocess.run(args,cwd=work,stdout=f,check=True)
            else:
                subprocess.run(args,cwd=work,check=True)
        def py(stem):
            command([sys.executable,'-B',str(SRC/(stem+'.py'))])
        def cpu(stem,args=(),out=None,work=d):
            command([str(d/(stem+suffix)),*args],out,work)
        for source in ['min12','weights41','moment','allparts','fastroles','binaryjoin','finaljoin','localbound','signedjoin','trijoin','fullroles','fullsigned']:
            command([os.environ.get('CXX','g++'),'-std=c++20','-O3',str(SRC/(source+'.cpp')),'-o',str(d/(source+suffix))])
        py('binary')
        cpu('min12',['binary.in'],'min12.log')
        py('prepare')
        cpu('weights41',['weights41.in'],'weights41rows.log')
        py('export')
        cpu('moment',['200000'],'moment.log')
        py('live')
        cpu('allparts',['5000000','selector.in','all.bin'],'all.log')
        completed=[list(map(int,l.split())) for l in (d/'all.log').read_text().splitlines()]
        assert len(completed)==5692 and all(result==0 and nodes<=5000000 for _,result,nodes in completed)
        cpu('fastroles',['all.bin','all-rec.in','allroles.in'])
        py('requests')
        for c in range(2):
            cpu('binaryjoin',['allroles.in',f'all-pair{c}.in',str(c)],f'pass{c}.in')
        cpu('finaljoin',out='binarytuples.in')
        py('prunejoin')
        py('exportsmooth')
        py('groupmax')
        cpu('localbound',out='localbound.log')
        py('sigreq')
        cpu('signedjoin',out='signedpass.in')
        py('virtual')
        cpu('trijoin',out='signedtuples.in')
        cases=json.loads((d/'ref.json').read_text())[0]
        records=[list(map(int,line.split())) for line in (d/'signedtuples.in').read_text().splitlines()]
        result=sorted((cases[q][0],i,j,k,tuple(cases[q][2])) for q,i,j,k in records)
        roots={r[:4] for r in result}
        assert len(result)==len(set(result))==569 and len(roots)==342 and len({r[0] for r in roots})==18
        if args.output:
            args.output.write_text(json.dumps(result,separators=(',',':'))+'\n')
        print('Histogram counts:',sorted(Counter(r[0] for r in roots).items()),flush=True)
        py('fullprep')
        cpu('fullroles')
        py('rolesrequests')
        cpu('fullsigned',out='fullpass.in')
        py('finish')
        pos=d/'positive'
        pos.mkdir()
        terms=[tuple(map(int,line.split())) for line in (d/'formula45.txt').read_text().splitlines()]
        cols=[(1,)+r for r in product((1,-1),repeat=5) if r.count(-1)%2]
        ss=sum(1<<i for i,v in enumerate(cols) if sum(v))
        assert len(terms)==45 and len({t[:3] for t in terms})==45
        assert all(sum(w*cols[a][i]*cols[b][j]*cols[c][k] for a,b,c,w in terms)==8 for i,j,k in product(range(6),repeat=3))
        h=Counter(sum(((ss>>l)&1)<<(2-j) for j,l in enumerate(t[:3])) for t in terms)
        e=Counter(sum(((ss>>l)&1)<<(2-j) for j,l in enumerate(t[:3])) for t in terms if t[3]%2==0)
        assert not any(e[v] for v in range(1,7)) and all(abs(t[3]) in (1,2) for t in terms)
        for color in (0,1):
            roles=[]
            for c in range(3):
                for a in range(3):
                    if a==c:continue
                    b=3-a-c;role=[[0]*16 for _ in range(2)]
                    for t in terms:
                        if t[3]%2 and (ss>>t[c])&1==color:
                            role[(ss>>t[b])&1][t[a]]+=1
                    roles.append(role[0]+role[1])
            (pos/'allroles.in').write_text('6\n'+''.join(' '.join(map(str,r))+'\n' for r in roles))
            expected=[(2*c,2*c+1) for c in range(3)]
            (pos/'pairs.in').write_text('3\n'+''.join(f'{a} {b}\n' for a,b in expected))
            shutil.copyfile(d/'binary.in',pos/'binary.in')
            cpu('binaryjoin',['allroles.in','pairs.in',str(color)],'result',pos)
            assert [tuple(map(int,l.split())) for l in (pos/'result').read_text().splitlines()]==expected
            if color:
                (pos/'signedtests.in').write_text(f'1\n1 1 1 3 {h[7]} {e[7]}\n3\n'+''.join(f'0 {a} {b}\n' for a,b in expected))
                cpu('signedjoin',out='result',work=pos)
                assert [tuple(map(int,l.split())) for l in (pos/'result').read_text().splitlines()]==[(0,*p) for p in expected]
        positive_full(pos,d,terms,cols,ss,cpu)
        print('PASS: all 587,980 length-41 checkpoint triples are excluded. The 45-term witness passes the matching equations and the three full signed tests.',flush=True)
def positive_full(pos,d,terms,cols,ss,cpu):
    cuts = []
    for k,l in __import__('itertools').combinations(range(6),2):
        cov=[-1 if j in (k,l) else 1 for j in range(6)]
        cuts.append(sum(1<<i for i,col in enumerate(cols) if sum(x*y for x,y in zip(col,cov))))
    records=[]
    for c in range(3):
        for a in range(3):
            if a==c:continue
            b=3-a-c
            buckets=[[0]*16 for _ in range(6)]
            for t in terms:
                buckets[5][t[a]]+=1
                if (ss>>t[c])&1:
                    buckets[2*(t[3]%2==0)+((ss>>t[b])&1)][t[a]]+=1
            for i in range(16):
                crossing=[sum(n for j,n in enumerate(buckets[5]) if cut>>j&1) for cut in cuts if cut>>i&1]
                buckets[4][i]=min(5,min(crossing)-11)+8*(13 in crossing)
            records.append(sum(buckets,[]))
    (pos/'fullroles.in').write_text('6\n'+''.join(' '.join(map(str,r))+'\n' for r in records))
    (pos/'fulltests.in').write_text('1\n3 3 3 3 26 1\n3\n0 0 1\n0 2 3\n0 4 5\n')
    cpu('fullsigned',out='result',work=pos)
    assert [tuple(map(int,l.split())) for l in (pos/'result').read_text().splitlines()]==[(0,0,1),(0,2,3),(0,4,5)]

if __name__=='__main__':main()
