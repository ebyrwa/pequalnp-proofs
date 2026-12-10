"""Compare the six-board witnesses using an opposite five-board cut as a seed."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import os
import subprocess

import numpy as np
import children

HERE=Path(__file__).resolve().parent
LABEL=np.array(children.PERM,np.int16)
SIGN=np.array(children.SIGN,np.int16)
BOARDS=np.array(children.P5,np.int16)
ID={tuple(z):i for i,z in enumerate(LABEL)}
COMP=np.array([[ID[tuple(row)] for row in LABEL[g][LABEL]] for g in range(720)],np.int16)
PP=np.array([[children.P5.index(tuple(x[j] for j in y)) for y in children.P5] for x in children.P5],np.int16)
GENERATORS=[
    (0,[1,54,120,24,14]),(0,[2,80,80,6,80]),(1,[120,264,21,52,37]),
    (2,[264,21,605,167,390]),(6,[120,395,631,1,5]),(24,[171,261,214,663,420])]
KEYS=['old12',(1,0,0,3),(1,0,3,4),(45,0,0,3),(45,0,3,4)]

def combine(t,s):
    p,g=t
    q,h=s
    return int(PP[p,q]),COMP[g[BOARDS[q]],h]

def automorphisms(word):
    generators=[(p,np.array(g,np.int16)) for p,g in GENERATORS]
    for p,g in generators:
        assert children.transform(word,(p,*g))==word
    identity=(0,np.zeros(5,np.int16))
    elements=[identity]
    seen={(0,0,0,0,0,0)}
    for element in elements:
        for generator in generators:
            p,g=combine(generator,element)
            key=(p,*map(int,g))
            if key not in seen:
                seen.add(key)
                elements.append((p,g))
    assert len(elements)==720 and len({p for p,g in elements})==120
    return elements

def command(path):
    return '/mnt/'+path.drive[0].lower()+path.as_posix()[2:] if os.name=='nt' else str(path)

def rows(word):
    return np.column_stack((np.array(list(word)),np.array(list(word.values()))))

def run(work):
    work.mkdir(parents=True,exist_ok=True)
    pre=['wsl'] if os.name=='nt' else []
    for name in ('Seeds','Extend'):
        subprocess.run(pre+['g++','-O3','-std=c++17',command(HERE/(name+'.cpp')),'-o',command(work/name)],check=True)
    words=children.children()
    group=automorphisms(words['old12'])
    first=sorted({min(int(COMP[g,h[0]]) for p,h in group if p==0) for g in range(720)})
    assert len(first)==120
    seeds={}
    for key in KEYS:
        with (work/'grid-cycle.txt').open('w') as f:
            for v,s in zip(LABEL,SIGN):print(*v,*s,file=f)
            for j,word in enumerate((words['old12'],words[key])):
                assert len(word)==184
                for subset in combinations(range(5),3):
                    assert len({tuple(t[i] for i in subset) for t in word})==184
                print(j,file=f)
                for t,c in word.items():print(*t,c,file=f)
        output=subprocess.check_output(pre+[command(work/'Seeds'),'0','1','0','88',','.join(map(str,first))],cwd=work,text=True).splitlines()
        assert output[-1]=='complete 0 1 0 88 120'
        seeds[key]=[]
        for line in output[:-1]:
            assert line.startswith('match ')
            maps=np.array(list(map(int,line.split()[1:])),np.int16)
            mapped=children.transform(words['old12'],(0,*maps))
            assert sum(words[key].get(t)==-s for t,s in mapped.items())>=88
            seeds[key].append((0,maps))
    print("Seed transforms in the five child classes:",*[len(seeds[k]) for k in KEYS],flush=True)
    assert [len(seeds[k]) for k in KEYS]==[0,1,48,2,6]
    maps={children.key(k):(children.key(s),q) for k,s,q in json.loads((HERE/'transports.json').read_text())}
    assert words[45,0,1,2]==words['old12']
    source=rows(children.read('six460-triangle-45.txt'))
    grand=Counter()
    best=0
    per=Counter()
    for axis in range(6):
        target=source[:,[axis]+[i for i in range(6)if i!=axis]+[6]]
        for i,j in combinations(range(6),2):
            word_name=(45,axis,i,j)
            kind,tr=maps[word_name]
            assert children.transform(words[kind],tr)==words[word_name]
            if not seeds[kind]:continue
            transport=(tr[0],np.array(tr[1:],np.int16))
            plans=set()
            for seed in seeds[kind]:
                fixed=combine(transport,seed)
                for auto in group:
                    p,g=combine(fixed,auto)
                    plans.add((p,*map(int,g)))
            heads=[k for k,h in enumerate(children.P6) if {h[i],h[j]}=={1,2}]
            assert len(heads)==48
            with (work/'plans.bin').open('wb') as out:
                for data in (LABEL,SIGN,BOARDS,source,target,heads,sorted(plans)):
                    out.write(np.array(data,dtype='<i4').tobytes())
            result=subprocess.check_output(pre+[command(work/'Extend'),'plans.bin'],cwd=work,text=True)
            n,m,b,e,v=map(int,result.split())
            assert n==len(plans) and m==48*n
            grand.update(plans=n,extensions=m,eligible=e)
            best=max(best,b)
            per[kind]+=1
    assert [per[key] for key in KEYS]==[0,18,6,36,12]
    assert grand==dict(plans=324000,extensions=15552000,eligible=0) and best==184
    print("Five-board plans:",grand['plans'],"six-board extensions:",grand['extensions'])
    print("Largest opposite intersection in these extensions:",best)
    print("No witness-45 pair meets all disjoint-cut conditions at seven-board length 1152.")

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--work',type=Path,default=Path('work'))
    run(ap.parse_args().work.resolve())
