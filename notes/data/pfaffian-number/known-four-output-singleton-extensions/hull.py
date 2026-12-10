"""Verify the unrestricted marked-signing join bound with exact arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import gcd, lcm, prod
from pathlib import Path
import argparse
import json
import lzma
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
B = [(1,) + w for w in product((1,-1), repeat=5) if w.count(-1) == 3]
S = [tuple(1-2*(i==j) for i in range(6)) for j in range(6)]
LABELS = B+S
N = len(LABELS)


def mask(indices):
    return sum(1<<i for i in indices)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cuts_and_supports():
    masks = {mask(i for i,c in enumerate(LABELS) if dot(f,c)%3)
             for f in product(range(3),repeat=6) if sum(f)%3==1}
    cuts = sorted(m for m in masks if not any(s!=m and s&m==s for s in masks))
    hits = [False]*(1<<N)
    supports = set()
    for m in range(1<<N):
        hits[m] = all(m&c for c in cuts)
        if hits[m] and all(not hits[m^(1<<i)] for i in range(N) if m>>i&1):
            supports.add(m)
    return cuts,supports


def group():
    to_index={tuple(z*c[0] for z in c):i for i,c in enumerate(LABELS)}
    return {tuple(to_index[tuple(c[j]*c[p[0]] for j in p)] for c in LABELS)
            for p in permutations(range(6))}


def read_rays(data):
    lines=data.splitlines()
    n,d=int(lines[0]),int(lines[1])
    assert d==N+1 and n==len(lines)-2
    rays={tuple(map(int,line.split())) for line in lines[2:]}
    assert all(len(r)==d and min(r)>=0 and gcd(*r)==1 for r in rays)
    assert len(rays)==n
    return rays


def normaliz_replay(exe,cuts,reference):
    # Homogenized coordinates (x_0,...,x_15,t): x_i>=0, t>=0, cut*x>=t.
    rows=[[int(j==i) for j in range(N+1)] for i in range(N+1)]
    rows.extend([[(c>>i)&1 for i in range(N)]+[-1] for c in cuts])
    source=f'amb_space {N+1}\ninequalities {len(rows)}\n'
    source+=''.join(' '.join(map(str,row))+'\n' for row in rows)
    with tempfile.TemporaryDirectory(prefix='normaliz-',dir=HERE) as tmp:
        p=Path(tmp)
        (p/'join.in').write_text(source)
        subprocess.run([exe,'-x=2','--ExtremeRays','--ext','join'],cwd=p,check=True)
        assert read_rays((p/'join.ext').read_bytes())==reference
    print('Exact Normaliz enumeration agrees with the archived cone.')


