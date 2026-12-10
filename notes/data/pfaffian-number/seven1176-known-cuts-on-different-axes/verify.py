"""Test all aligned lifts of a signed five-board double cut."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import os
import subprocess

import numpy as np
import children
from bounds import canonical,certificates
from fractions import Fraction
HERE=Path(__file__).resolve().parent
LABEL=np.array(children.PERM,np.int16)
SIGN=np.array(children.SIGN,np.int16)
BOARDS=np.array(children.P5,np.int16)
KEYS=['old12',(1,0,0,3),(1,0,3,4),(45,0,0,3),(45,0,3,4)]

def command(path):
    return '/mnt/'+path.drive[0].lower()+path.as_posix()[2:] if os.name=='nt' else str(path)

def rows(word):
    return np.column_stack((np.array(list(word)),np.array(list(word.values()))))

WEIGHT=10**np.arange(4,-1,-1)

def canon_partition(labels):
    # Relabel the four classes by the order of their first appearance.
    _,first,inverse=np.unique(labels,return_index=True,return_inverse=True)
    return np.argsort(np.argsort(first))[inverse].astype(np.uint8).tobytes()

def transformed_sites(sites,p,g):
    changed=np.empty_like(sites)
    changed[:,BOARDS[p]]=LABEL[g,sites]
    return changed

def run(work):
    work.mkdir(parents=True,exist_ok=True)
    pre=['wsl'] if os.name=='nt' else []
    subprocess.run(pre+['g++','-O3','-std=c++17',command(HERE/'Automorphisms.cpp'),'-o',command(work/'Automorphisms')],check=True)
    words=children.children()
    # Distinct integer coefficient histograms rule out comparisons across classes.
    assert len({children.histogram(words[k]) for k in KEYS})==5
    transports={children.key(k):(children.key(s),g) for k,s,g in json.loads((HERE/'transports.json').read_text())}
    for k,(s,g) in transports.items():assert children.transform(words[s],g)==words[k]
    seen=[]; dual=certificates(); used=set(); low=[]
    for name in KEYS:
        frame=rows(words[name])
        sites=frame[:,:5]
        signed=frame[:,5]
        with (work/'frame.bin').open('wb') as handle:
            for item in [LABEL,SIGN,frame]:handle.write(np.array(item,dtype='<i4').tobytes())
        output=subprocess.check_output(pre+[command(work/'Automorphisms'),'frame.bin'],cwd=work,text=True)
        ids=np.full(100000,-1,np.int16)
        ids[sites@WEIGHT]=np.arange(184)
        perms=[]
        for line in output.splitlines():
            p,*maps=map(int,line.split())
            g=np.array(maps)
            image=transformed_sites(sites,p,g)
            idx=ids[image@WEIGHT]
            assert idx.min()>=0 and len(set(map(int,idx)))==184
            assert np.array_equal(signed[idx],signed*SIGN[g,sites].prod(1))
            perms.append(idx)
        basic=set()
        for witness in (1,45):
            allterms=rows(children.read(f'six460-triangle-{witness}.txt'))
            local=allterms[:,:6]
            for b in range(6):
                for i,j in combinations(range(6),2):
                    kind,r=transports[witness,b,i,j]
                    if kind!=name:continue
                    selected=np.array(children.B)[local[:,b],i]==np.array(children.B)[local[:,b],j]
                    tail=np.delete(local[selected],b,axis=1)
                    atom_label=np.full(100000,-1,np.int16)
                    assert len(np.unique(tail@WEIGHT))==184
                    atom_label[tail@WEIGHT]=local[selected,b]
                    assignment=atom_label[transformed_sites(sites,r[0],np.array(r[1:]))@WEIGHT]
                    counts=np.unique(assignment,return_counts=True)[1]
                    assert assignment.min()>=0 and list(counts)==[46]*4
                    basic.add(canon_partition(assignment))
        orbit=set()
        for partition in basic:
            labels=np.frombuffer(partition,np.uint8)
            for perm in perms:orbit.add(canon_partition(labels[perm]))
        hist=Counter(); matrices=set()
        for left in basic:
            a=np.frombuffer(left,np.uint8)
            for right in orbit:
                b=np.frombuffer(right,np.uint8)
                table=np.bincount(4*a+b,minlength=16).reshape(4,4)
                assert np.all(table.sum(0)==46) and np.all(table.sum(1)==46)
                hist[int(table.max()-table.min())]+=1; matrices.add(canonical(table))
        entry=(len(perms),len(basic),len(orbit),min(hist))
        seen.append(entry); used.update(matrices); low.append(min(dual[m] for m in matrices)); print("Distinct corner tables and lowest certified total:",len(matrices),low[-1],flush=True)
        print(name,"self-maps / starting partitions / full partitions / smallest spread:",*entry,flush=True)
    assert seen==[(720,7,46,14),(240,7,16,30),(11520,10,256,14),(16,2,2,14),(48,2,2,14)]
    assert used==dual.keys() and min(low)==Fraction(34091,29); print("All ten distinct tables are certified. Minimum lower bound 34091/29; every integral length is at least 1176.")

if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--work',type=Path,default=Path('work'))
    run(parser.parse_args().work.resolve())


