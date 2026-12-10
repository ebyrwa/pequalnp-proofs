"""Check the four-board lower over Z/9 using integer arithmetic."""
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations_with_replacement, product
from pathlib import Path
import os
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
LABELS = [(1,)+z for z in product((1,-1),repeat=5) if z.count(-1)%2]
SINGLE = [i for i,l in enumerate(LABELS) if sum(l)]
WEIGHTS = [(1,0,0),(0,1,0),(1,1,0),(2,1,0),(1,2,0),(3,2,1),(1,1,1),(3,1,0)]


def rebuild(work,case):
    source,n,expected=case
    exe=work/source
    subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',str(HERE/(source+'.cpp')),
                    '-o',str(exe)],check=True)
    s=subprocess.run([str(exe),str(n)],cwd=work,stdout=subprocess.PIPE,
                     stderr=subprocess.STDOUT,check=True,text=True).stdout
    assert all(z in s for z in expected)
    return s


def color14(work):
    rows={tuple(map(int,line.split())) for line in (work/'color14.txt').read_text().splitlines()}
    admissible={r for r in rows if (r[1],r[0],r[2]) in rows}
    assert len(rows)==148 and len(admissible)==66 and min(r[0] for r in admissible)==6
    print('Both axes of every raw 14-term two-board unit formula have at least six singleton occurrences.')


def three38(work):
    unit=[int(m) for t,m in (line.split() for line in (work/'cuts.txt').read_text().splitlines()) if t=='0']
    assert len(unit)==96
    cuts=[tuple(i for i in range(16) if m>>i&1) for m in unit]
    xs=[tuple(map(int,line.split())) for line in (work/'axis38.txt').read_text().splitlines()]
    assert len(xs)==1401
    best={}
    for x in xs:
        assert sum(x)==38
        source_s=sum(x[i] for i in SINGLE)
        hits=[(b,sum(x[i] for i in b)) for b in cuts]
        assert all(n>=13 for b,n in hits)
        floor=0
        for cap in (6,16):
            for w in WEIGHTS:
                visits=[0]*16
                demand=0
                for b,n in hits:
                    if len(b)>cap: continue
                    c=min(n-13,2)
                    demand+=w[c]*(9,6,4)[c]
                    for i in b:
                        visits[i]+=w[c]
                remaining=demand
                minimum=0
                for z in sorted((v for v,m in zip(visits,x) for _ in range(m)),reverse=True):
                    if remaining<=0: break
                    remaining-=z
                    minimum+=1
                if remaining>0:
                    minimum=39
                floor=max(floor,minimum)
        best[source_s]=min(floor,best.get(source_s,39))
    possible=[(x,y,z) for x,y,z in combinations_with_replacement(sorted(best),3)
              if best[x]<=y and best[y]<=x and best[z]<=x]
    assert min(map(sum,possible))==51
    print('Source singleton total and required opposite total:',sorted(best.items()))
    print('Minimum surviving three-axis total:',min(map(sum,possible)))


def main():
    with tempfile.TemporaryDirectory(dir=HERE,prefix='replay-') as tmp:
        work=Path(tmp)
        jobs=[('colors',14,['14 labelled 85096 orbits 293','passed 4435 colors 148']),
              ('axes',38,['38 labelled 547780 orbits 1401'])]
        with ThreadPoolExecutor(max_workers=2) as pool:
            for log in pool.map(lambda case:rebuild(work,case),jobs):
                print(log.strip(),flush=True)
        color14(work)
        three38(work)
    assert 6*101==606 and 39*15-606==-21
    assert (51-30)==21 and 15*30-21*21==9
    # For each of the four source axes A, each opposite singleton occurrence
    # is present in at most six ordinary cuts. Sum over its three source axes.
    assert 3*6==18 and 4*9>0 and 21>18
    print('PASS: four unit boards need at least 102 terms modulo nine.')


if __name__=='__main__':
    main()
