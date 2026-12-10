from pathlib import Path
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent

def check_logs(work):
    scalar=(work/'single.log').read_text().splitlines()
    assert scalar and all(len(row.split())==4 and row.split()[1]=='COMPLETE' for row in scalar)
    joint=(work/'joint.log').read_text().splitlines()
    assert len(joint)==3951 and all(row.endswith(' NO') for row in joint)
    print('Every one of the 9167 scalar and 3951 joint obstruction requests excludes all primes above 31.')

def check_sizes():
    maxima={}
    for dim,limit in ((1,11),(2,10),(4,10),(8,10)):
        for t in range(limit+1):
            for r in range(min(t,dim-1)+1):
                for m in range(r,t+1):
                    if not r and m:
                        continue
                    b=t-m
                    free=4*((m-r+1)**2//4) if r else 0
                    for half in (False,True):
                        if half and b<2:
                            continue
                        pinned=2*b*b+(0 if half else 6*b)
                        norm=2 if dim==8 and r>=6 else 1
                        bound=norm*(16+4*(41-t)+pinned+free)//(1 if half else 2)
                        maxima[dim]=max(maxima.get(dim,0),bound)
    print('Nonzero integer pairing bounds by residual dimension',maxima)
    assert maxima=={1:378,2:340,4:340,8:344}

def main(bridge):
    # The real bridge regenerates these inputs directly from its unrestricted
    # raw margin table and hint file. Never infer a refusal from a timeout.
    def go(args,out=None):
        subprocess.run(list(map(str,args)),check=True,stdout=out)
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        cxx=os.environ.get('CXX','g++')
        for name,sources,flags in [('single',['one_axis.cpp'],[]),('joint',['pf41_joint.cpp','pf41_jointweights.cpp'],['-DUSE_JOINT_WEIGHTS']),('sep',['separators.cpp'],[])]:
            go([cxx,'-O3','-std=c++20',*flags,*(ROOT/n for n in sources),'-o',base/name])
        # Independently compare the test inputs with the same margin bridge's
        # JSON hints and unrestricted raw margin file.
        import json
        from collections import defaultdict
        allx=(bridge/'margins.txt').read_text().splitlines()[1:]
        hints=json.loads((ROOT/'hints.json').read_text())
        assert list(map(len,hints))==[9167,3951]
        geo=(bridge/'geometry.txt').read_text()
        for requests,filename in zip(hints,('single.in','joint.in')):
            qs=defaultdict(list)
            for i,*q in requests:qs[i].append(q)
            out=[]
            if filename=='single.in':out.append(geo.rstrip())
            out.append(str(len(qs)))
            for i,entries in sorted(qs.items()):
                out.append(f'{i} {allx[i]} {len(entries)}')
                out.extend(' '.join(map(str,q))for q in entries)
            (base/filename).write_text('\n'.join(out)+'\n')
        with (base/'single.log').open('w') as f:go([base/'single',base/'single.in',15000000],f)
        with (base/'joint.log').open('w') as f:go([base/'joint',bridge/'geometry.txt',base/'joint.in',1000000,0],f)
        check_logs(base)
        result=subprocess.run([str(base/'sep')],text=True,capture_output=True,check=True)
        assert result.stdout.splitlines()==['1 3 1 2','2 15 1 4','3 795 2 11']
        rows=[list(map(int,line.split())) for line in result.stderr.splitlines()]
        assert [row[2] for row in rows]==[0,0,0,0,0,0,224]
        print('Three two-dimensional boards, independent directions and low-norm separator failures:')
        for row in rows:print(*row)
        check_sizes()
        print('PASS: the unrestricted three-board lower bound 42 holds for every prime p>378.')
if __name__=='__main__':
    main(Path(sys.argv[1]).resolve())
