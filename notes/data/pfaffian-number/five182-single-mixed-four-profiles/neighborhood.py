"""Generate the entire high-overlap neighborhood of the signed four-board star."""
from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, platform, subprocess
import numpy as np


def generate(root,work):
    edges=list(combinations(range(5),2));order=[3,5,9,14,6,10,13,12,11,7]
    columns=np.array([(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2])
    w=columns[order].copy()
    for i,e in enumerate(edges):
        if e in [(0,1),(2,3)]:w[i]*=-1
    src=[(i,)*4 for i in range(10)]
    for p in permutations(range(5)):
        if sum(a>b for j,a in enumerate(p)for b in p[j+1:])%2:
            src.append(tuple(edges.index(tuple(sorted((p[0],j)))) for j in p[1:]))
    src=np.array(src);sites=np.array(list(product(range(6),repeat=4)))
    assert np.all(np.prod(w[src[None,:,:],sites[:,None,:]],axis=2).sum(1)%3==1)
    lookup={tuple(s*v):(i,s)for i,v in enumerate(w) for s in (1,-1)}
    maps=[list(zip(*(lookup[tuple(v[list(p)])]for v in w)))for p in permutations(range(6))]
    G=np.array([q[0]for q in maps]);sg=np.array([q[1]for q in maps]);V=np.array([1000,100,10,1])
    ref=tuple(sorted(src@V+1))
    signature=lambda v,s: tuple(sorted(((v@V+1)*s).tolist()))
    stab=[i for i in range(720)if signature(G[i,src],sg[i,src].prod(1))==ref]
    assert len(stab)==60
    words=set()
    for a,b,c,d,flip in json.loads((root/"contact-seeds.json").read_text()):
        p=np.array([a,b,c,d]);t=src[:,[0,1,2+flip,3-flip]]
        u=G[p,t];v=sg[p,t].prod(1)
        for g in stab:words.add(signature(G[g,u],v*sg[g,u].prod(1)))
    N=np.array(sorted(words),dtype=np.int16);key={v.tobytes():i for i,v in enumerate(N)}
    reference=key[np.array(ref,dtype=np.int16).tobytes()]
    R={int(i)for i in ref};found=Counter()
    for row in N:
        entries=R & {int(abs(z))for z in row};found[len(entries),sum(-j in row for j in entries)]+=1
    target={(i,j):count for z in (root/'signed-overlap.txt').read_text().splitlines()if z.startswith('overlap')for i,j,count in [tuple(map(int,z.split()[1::2]))] if i>=16}
    assert dict(found)==target and len(N)==3086
    N.tofile(work/"neighbors16.bin");(work/"neighbors16-reference.txt").write_text(str(reference))
    D=np.abs(N).astype(np.int32)-1;W=np.stack([(D//k)%10 for k in V],axis=-1);signs=np.sign(N);actions=[]
    for g in stab:
        transformed=np.sort((G[g,W]@V+1)*signs*sg[g,W].prod(2),axis=1).astype(np.int16)
        actions.append([key[row.tobytes()]for row in transformed])
    np.save(work/"near-automorph.npy",np.array(actions,dtype=np.int16))
    print("Recovered all 3,086 signed optima meeting the reference at 16 or more positions.")
    if platform.system()=='Windows':
        def lin(p):return '/mnt/'+p.resolve().as_posix()[0].lower()+p.resolve().as_posix()[2:]
        exe=lin(work/'Contacts')
        subprocess.run(['wsl','g++','-std=c++20','-O3',lin(root/'Contacts.cpp'),'-o',exe],check=True)
        subprocess.run(['wsl','--cd',lin(work),exe],check=True)
    else:
        exe=work/'Contacts';subprocess.run(['g++','-O3','-std=c++20',str(root/'Contacts.cpp'),'-o',str(exe)],check=True);subprocess.run([str(exe)],cwd=work,check=True)
    graph=np.fromfile(work/'near16-graph.bin',dtype=np.uint8).reshape(len(N),-1)
    contact=np.flatnonzero(np.isin(graph[reference],[108,112]));hist=Counter()
    for i,j in combinations(contact,2):
        m=Counter(int(z) for z in ref)
        for p in (N[i],N[j]):
            for v in p:m[abs(int(v))]+=1 if v>0 else -1
        hist[sum(v%3!=0 for v in m.values())]+=1
    assert len(contact)==75 and sum(hist.values())==2775 and min(hist)==112
    print("All 2,775 unordered pairs of 28- or 32-opposite neighbors have triple-sum weight at least 112.")
