"""Verify the adjacent-tight-cut exclusion for all three pairs of known six-board orbits."""
from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path
import json
import os
import subprocess

import numpy as np
import children
from verify import HERE, LABEL, SIGN, BOARDS, COMP, PP, KEYS, automorphisms, combine, command, rows

EDGES=list(combinations(range(6),2))
INVERSE=COMP.argmin(axis=1)
INVERSE_ORDER=PP.argmin(axis=1)

def inverse(record):
    p=INVERSE_ORDER[record[0]]
    return [int(p),*map(int,INVERSE[np.array(record[1:])[BOARDS[p]]])]

def run(work):
    work.mkdir(parents=True,exist_ok=True)
    pre=['wsl'] if os.name=='nt' else []
    for name in ('Seeds','Adjacent'):
        subprocess.run(pre+['g++','-O3','-std=c++17',command(HERE/(name+'.cpp')),'-o',command(work/name)],check=True)
    words=children.children()
    group=automorphisms(words['old12'])
    first=sorted({min(int(COMP[g,h[0]]) for p,h in group if p==0) for g in range(720)})
    assert len(first)==120
    seeds=[]
    for key in KEYS:
        with (work/'grid-cycle.txt').open('w') as f:
            for v,s in zip(LABEL,SIGN):print(*v,*s,file=f)
            for j,word in enumerate((words['old12'],words[key])):
                assert len(word)==184
                assert all(len({tuple(t[i] for i in subset) for t in word})==184 for subset in combinations(range(5),3))
                print(j,file=f)
                for t,c in word.items():print(*t,c,file=f)
        output=subprocess.check_output(pre+[command(work/'Seeds'),'0','1','0','46',','.join(map(str,first))],cwd=work,text=True).splitlines()
        assert output[-1]=='complete 0 1 0 46 120'
        family=[]
        for line in output[:-1]:
            assert line.startswith('match ')
            transform=[0,*map(int,line.split()[1:])]
            mapped=children.transform(words['old12'],transform)
            common=mapped.keys()&words[key].keys()
            assert len(common)==46 and all(mapped[t]==words[key][t] for t in common)
            family.append(transform)
        seeds.append(family)
    print("Reduced five-board maps:",*[len(y) for y in seeds],flush=True)
    assert list(map(len,seeds))==[272,92,0,88,28]
    edge_maps=[[EDGES.index(tuple(sorted((p.index(i),p.index(j))))) for i,j in EDGES] for p in children.P6]
    transports={children.key(k):(children.key(s),q) for k,s,q in json.loads((HERE/'transports.json').read_text())}
    for k,(s,g) in transports.items():
        assert children.transform(words[s],g)==words[k]
    totals=0
    for fw,gw in ((1,1),(1,45),(45,45)):
        source=rows(children.read(f'six460-triangle-{fw}.txt'))
        target_raw=rows(children.read(f'six460-triangle-{gw}.txt'))
        source_edges=[]
        back=[]
        for k,(i,j) in enumerate(EDGES):
            kind,g=transports[fw,0,i,j]
            if kind=='old12':
                source_edges.append(k);back.append(inverse(g))
                assert children.transform(words[fw,0,i,j],back[-1])==words['old12']
        assert len(source_edges)==3 and len({x for k in source_edges for x in EDGES[k]})==3
        for axis in range(6):
            target=target_raw[:,[axis]+[i for i in range(6)if i!=axis]+[6]]
            target_class=[]
            forward=[]
            for i,j in EDGES:
                kind,g=transports[gw,axis,i,j]
                target_class.append(KEYS.index(kind))
                forward.append(g)
            with (work/'adjacent.bin').open('wb') as handle:
                def write(data):handle.write(np.array(data,dtype='<i4').tobytes())
                for item in (COMP,BOARDS,PP,LABEL,SIGN,edge_maps,[[p,*g] for p,g in group]):write(item)
                for family in seeds:
                    write(len(family));write(family)
                for item in (source_edges,back,target_class,forward,source,target):write(item)
            output=subprocess.check_output(pre+[command(work/'Adjacent'),'adjacent.bin'],cwd=work,text=True)
            n,two,checks,largest,solutions=map(int,output.split())
            expected={(1,1):(1654560,99360,12545280,184),(1,45):(2072160,280800,4769280,144),(45,45):(2145504,98208,2108160,184)}
            assert (n,two,checks,largest)==expected[fw,gw] and solutions==0
            totals+=checks
        print("Witness pair",fw,gw,"checked on all six target axes;",checks,"extensions per target axis; no match.",flush=True)
    assert totals==116536320
    print("Total extensions checked:",totals)

if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--work',type=Path,default=Path('work'))
    run(parser.parse_args().work.resolve())
