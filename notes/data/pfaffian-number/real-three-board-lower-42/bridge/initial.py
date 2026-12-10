"""Replay the integer color test and its four-board incidence consequence."""
import argparse
import itertools
import os
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = ("pf41_generate", "pf_fastscalar", "pf41_scalar15", "pf41_split15", "pf41_globals")


def marginal_ids(path):
    with path.open() as source:
        return {int(line.split()[1]) for line in source if line.startswith("orbit ")}


def verify_global(path):
    costs = Counter()
    with path.open() as source:
        for line in source:
            if not line.startswith("case "):
                continue
            values = list(map(int, line.split(" / ")[0].split()[1:]))
            assert len(values) == 8 and sum(values) == 41
            costs[sum(i.bit_count() * n for i, n in enumerate(values))] += 1
    assert sum(costs.values()) == 5927 and min(costs) == 55
    print("41 terms: 5927 possible color histograms, minimum total singleton count 55.", flush=True)


def check_design():
    cols = [v for v in itertools.product((1, -1), repeat=6) if v[0] == 1 and v.count(-1) % 2]
    cov = [tuple(-1 if k in pair else 1 for k in range(6)) for pair in itertools.combinations(range(6), 2)]
    cov.append((1,) * 6)
    blocks = [{i for i,v in enumerate(cols) if sum(a*b for a,b in zip(c,v))} for c in cov]
    assert len(cols) == 16 and len(set(map(frozenset, blocks))) == 16
    assert all(len(b) == 6 for b in blocks)
    for p in range(16):
        tight = [b for b in blocks if p in b]
        assert len(tight) == 6
        label_edges = {i: tuple(j for j,b in enumerate(tight) if i in b) for i in range(16) if i != p}
        assert set(label_edges.values()) == set(itertools.combinations(range(6), 2))
        for b in blocks:
            if p in b:
                continue
            edges = {label_edges[i] for i in b}
            triangles = [set(v) for v in itertools.combinations(range(6),3)
                         if set(itertools.combinations(v,2)) <= edges]
            assert len(triangles) == 2 and triangles[0].isdisjoint(triangles[1])
    assert 6 * 55 > 3 * (2 * 42 + 4 * 6)
    print("Verified all 160 complementary triangle pairs. Six cuts require 330 singleton incidences and allow at most 324.")


def full(work):
    work.mkdir(parents=True, exist_ok=True)
    def run(name,args,output,input_path=None):
        print("Running",name,*args,flush=True)
        with output.open("wb") as dest:
            if input_path is None:
                subprocess.run([work/name,*map(str,args)],stdout=dest,check=True)
            else:
                with input_path.open("rb") as source:
                    subprocess.run([work/name,*map(str,args)],stdin=source,stdout=dest,check=True)
    for name in NAMES:
        subprocess.run([os.environ.get("CXX","c++"),"-std=c++20","-O3",ROOT/"src"/(name+".cpp"),"-o",work/name],check=True)
    raw=work/"margins.txt"
    run(NAMES[0],[41,13],raw)
    rows=raw.read_text().splitlines()
    assert int(rows[0])==len(rows)-1==291130
    rows=rows[1:]
    first=work/"first.txt"
    run(NAMES[1],[],first,raw)
    initial=marginal_ids(first)
    assert len(initial)==146281
    def subset(path,ids):
        with path.open("w") as out:
            print(len(ids),file=out)
            for i in sorted(ids):
                print(i,rows[i],file=out)
    pre=work/"initial.in"
    subset(pre,initial)
    second=work/"second.txt"
    run(NAMES[2],[],second,pre)
    ids=marginal_ids(second)
    assert len(ids)==103673
    post=work/"refined.in"
    subset(post,ids)
    meta=work/"meta.txt"
    with meta.open("w") as out:
        for i in sorted(ids):
            row=list(map(int,rows[i].split()))
            print(i,sum(row[j] for j in (0,1,2,4,8,15)),0,file=out)
    split=work/"split.txt"
    run(NAMES[3],[16],split,post)
    global_path=work/"global.txt"
    run(NAMES[4],[41,0,meta,split],global_path)
    return global_path


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=Path,default=Path("replay-output"))
    parser.add_argument("--global-file",type=Path,help="Check only the final stage of a previous replay.")
    options=parser.parse_args()
    verify_global(options.global_file or full(options.work.resolve()))
    check_design()
    print("Four-board lower bound: 112.")
