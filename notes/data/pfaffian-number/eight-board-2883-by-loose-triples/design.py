from fractions import Fraction
from itertools import combinations,combinations_with_replacement,permutations,product
from math import ceil
import os,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
columns=[(1,)+p for p in product((1,-1),repeat=5) if p.count(-1)%2]
single=[sum(c)!=0 for c in columns]
balanced=[i for i,b in enumerate(single) if not b]
edges=list(combinations(range(6),2))
cuts=[tuple(i for i,c in enumerate(columns) if sum(v*(-1 if k in p else 1)for k,v in enumerate(c))%3)for p in edges]
hit=[[int(i in c) for i in range(16)]for c in cuts]

def step(q):return 10*(q//4)+(0,4,6,9)[q%4]
def run(program,args,rows=None):
    data=None if rows is None else '\n'.join(' '.join(map(str,row))for row in rows)+'\n'
    return subprocess.check_output([program,*args],input=data,text=True).splitlines()
def singleton_rows(d,capacity):
    out=[]
    for chosen in combinations_with_replacement([k for k,v in enumerate(capacity) if v],d):
        x=tuple(chosen.count(i)for i in range(16))
        if all(z<=v for z,v in zip(x,capacity)):out.append(x)
    return out

