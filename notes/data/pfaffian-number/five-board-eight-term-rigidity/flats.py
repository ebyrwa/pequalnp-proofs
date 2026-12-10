"""Encode the local characteristic-three ranks and coordinate flats."""
from model import *
from functools import cache

def rank(vectors):
    piv={}
    for v in vectors:
        row=[i%3 for i in v]
        for j in range(len(row)):
            if row[j] and j in piv:
                a=row[j]
                row=[(x-a*y)%3 for x,y in zip(row,piv[j])]
            elif row[j]:
                a=row[j]
                piv[j]=[a*x%3 for x in row];break
    return len(piv)

def dataset(path):
    ranks=[rank([x for j,x in enumerate(labels) if (m>>j)&1]) for m in range(1<<10)]
    flats=[m for m in range(1,1<<10) if all(ranks[m|(1<<j)]>ranks[m]
           for j in range(10) if not (m>>j)&1)]
    w,_=terms(path)
    lines=[str(len(flats)),' '.join(map(str,ranks)),*map(str,flats)]
    lines+=[' '.join(map(str,x)) for x in w]
    lines.append(' '.join(str(sum((a<0)<<j for j,a in enumerate(c[:5]))) for c in labels))
    return '\n'.join(lines)+'\n'
