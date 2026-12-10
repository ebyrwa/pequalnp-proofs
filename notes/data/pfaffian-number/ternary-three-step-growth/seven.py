"""Check all necessary two-axis tables at equality in the ordinary two-step bound."""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import argparse
import os
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parent
columns=[(1,) + c for c in product((1,-1),repeat=5) if c.count(-1)%2]
singleton=[sum(c)!=0 for c in columns]
edges=list(combinations(range(6),2))
cuts=[tuple(i for i,c in enumerate(columns) if sum(t*(-1 if k in e else 1) for k,t in enumerate(c))%3)
      for e in edges]
hit=[[int(i in q) for i in range(16)] for q in cuts]
group=[[columns.index(tuple(c[p[0]]*c[k] for k in p)) for c in columns] for p in permutations(range(6))]
B=[i for i in range(16) if not singleton[i]]


def degree_orbits(total, demand):
    reps=set()
    for s,flip,t in product(range(6*total-15*demand+1),range(2),range(4)):
        parity=[flip^(a<t)^(b<t) for a,b in edges]
        extra=6*total-15*demand-s-sum(parity)
        if extra<0 or extra%2:continue
        base=[s*singleton[i]-2*total+sum(demand+r for r,q in zip(parity,cuts) if i in q) for i in range(16)]
        for extra_pairs in combinations_with_replacement(range(15),extra//2):
            v=base.copy()
            for j in extra_pairs:
                for i in cuts[j]:v[i]+=2
            if any(z<0 or z%4 for z in v):continue
            x=tuple(z//4 for z in v)
            assert sum(x)==total and sum(z for i,z in enumerate(x) if singleton[i])==s
            if min(sum(x[i] for i in q) for q in cuts)<demand:continue
            reps.add(min(tuple(x[i] for i in perm) for perm in group))
    return sorted(reps)


def axes():
    reps=degree_orbits(1142,456)
    assert len(reps)==18
    ans=[x for x in sorted(reps) if sum(x[i]>0 and singleton[i] for i in range(16)) not in range(1,5)]
    assert len(ans)==8
    return ans


def compile_and_run(source,rows,folder):
    exe=folder/source
    cmd=[os.environ.get("CXX","g++"),"-O3","-std=c++17",str(ROOT/(source+".cpp")),"-o",str(exe)]
    subprocess.run(cmd,check=True)
    raw="\n".join(" ".join(map(str,line)) for line in rows)+"\n"
    return subprocess.check_output([exe],input=raw,text=True).splitlines()


def dictionary(xs,folder):
    degrees=sorted({x[i] for x in xs for i in B})
    data=[list(map(int,singleton)),*hit,[len(xs)*len(degrees)]]
    for x in xs:
        ns=[sum(x[i] for i in q) for q in cuts]
        bounds=[v for n in ns for v in ((6*182-2*n+3)//4,n-(9*182+3)//4)]
        for d in degrees:data.append([d,*x,*bounds])
    result=iter(compile_and_run("fibers",data,folder))
    table={}
    for h in range(len(xs)):
        for d in degrees:
            n,*cells=map(int,next(result).split())
            assert len(cells)==16*n
            table[h,d]=[tuple(cells[i:i+16]) for i in range(0,len(cells),16)]
    assert next(result,None) is None
    return table


@cache
def singleton_rows(d,opposite):
    out=[]
    for choose in combinations_with_replacement([i for i,y in enumerate(opposite) if y],d):
        row=tuple(choose.count(i) for i in range(16))
        if all(a<=b for a,b in zip(row,opposite)):out.append(row)
    return out


def main(all_tables=False):
    xs=axes()
    with tempfile.TemporaryDirectory() as temporary:
        folder=Path(temporary)
        db=dictionary(xs,folder)
        tasks=list(combinations_with_replacement(range(8),2))
        data=[*hit,[182,0 if all_tables else 1,len(tasks)]]
        for first,second in tasks:
            data.append([first,second])
            for r,c in [(first,second),(second,first)]:
                for i,d in enumerate(xs[r]):
                    options=singleton_rows(d,xs[c]) if singleton[i] else db[c,d]
                    data.append([len(options)]);data.extend(options)
        result=compile_and_run("feasible",data,folder)
    accepted=[]
    for task,line in zip(tasks,result,strict=True):
        i,j,n,nodes,*cells=map(int,line.split())
        assert (i,j)==task
        if not n:continue
        assert len(cells)==256
        tab=[cells[z:z+16] for z in range(0,256,16)]
        assert tuple(map(sum,tab))==xs[i] and tuple(map(sum,zip(*tab)))==xs[j]
        assert min(sum(tab[a][b] for a in q for b in p) for q in cuts for p in cuts)>=182
        accepted.append(task)
        print("Compatible axes",i,j,"tables found",n,"search nodes",nodes)
    assert accepted==[(0,0),(1,1)]
    for i in (0,1):
        print("Balanced degrees at the seven-board size",sorted(xs[i][j] for j in B))
    print("Checked 18 degree orbits, eight normalized orbits and all 36 unordered pairs.")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--all-tables",action="store_true",help="also count labeled tables in the two allowed classes")
    main(ap.parse_args().all_tables)
