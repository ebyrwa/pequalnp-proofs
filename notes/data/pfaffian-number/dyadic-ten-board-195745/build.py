"""Generate a ten-board Walsh-code formula, then check every matching coefficient."""
from collections import Counter
from itertools import product
from functools import reduce
from math import gcd, prod
from operator import xor
from pathlib import Path
import json
from check_witness import check

HERE = Path(__file__).resolve().parent
COLUMNS = [(1,) + signs for signs in product((1, -1), repeat=5) if signs.count(-1) % 2]
SINGLETONS = [tuple(1 - 2*(i == g) for i in range(6)) for g in range(6)]
MAPS = {n:json.loads((HERE/f'maps{n}.json').read_text()) for n in (10,)}

def orient(v, weight):
    return COLUMNS.index(tuple(v[0]*x for x in v)), weight*v[0]

def walsh():
    choices = []
    signed = COLUMNS + [tuple(-x for x in v) for v in COLUMNS]
    for h in range(8):
        v = tuple(sum((-1)**((h&g).bit_count())*SINGLETONS[g][i] for g in range(6)) for i in range(6))
        if h == 0:
            b = tuple(1-2*(i<3) for i in range(6))
            row = [orient(c,2) for c in SINGLETONS[:3]] + [orient(b,-2)]
        elif h % 2:
            row = [orient(tuple(x//2 for x in v),2)]
        else:
            a,b = next((a,b) for a in signed for b in signed if all(2*(x+y)==z for x,y,z in zip(a,b,v)))
            row = [orient(a,2),orient(b,2)]
        assert all(sum(c*COLUMNS[i][j] for i,c in row)==v[j] for j in range(6))
        choices.append(row)
    return choices

def syndrome(word, maps):
    return reduce(xor, (mask for g,row in zip(word,maps) for j,mask in enumerate(row) if (g>>j)&1), 0)

def corrections(character, rows, bases):
    zeros = [i for i,h in enumerate(character) if h==0]
    if len(zeros)<2:
        for selection in product(*(rows[h] for h in character)):
            ids,coefs=zip(*selection)
            yield ids,prod(coefs)
        return
    base=bases[len(zeros)]
    other=[i for i,h in enumerate(character) if h]
    for selection in product(*(rows[character[i]] for i in other)):
        ids=[None]*len(character)
        factor=1
        for pos,(atom,c) in zip(other,selection):
            ids[pos]=atom
            factor*=c
        for word in base:
            for j,atom in zip(zeros,word[:-1]):ids[j]=atom
            yield tuple(ids),factor*(2**len(zeros))*word[-1]

def samples(maps,e):
    n=len(maps)
    low={}
    for bits in product(range(2),repeat=n):
        low.setdefault(syndrome(bits,maps),[]).append(bits)
    assert len(low)==1<<e
    for even in product((0,2,4),repeat=n):
        for bits in low[syndrome(even,maps)]:
            yield tuple(a+b for a,b in zip(even,bits))

def build(n):
    maps=MAPS[n]
    dim=max(max(row) for row in maps).bit_length()
    terms=Counter()
    sample_count=0
    for word in samples(maps,dim):
        ids,weights=zip(*(orient(SINGLETONS[g],1) for g in word))
        terms[ids]+=(1<<dim)*prod(weights)
        sample_count+=1
    assert sample_count==6**n//(1<<dim)
    rows=walsh()
    bases={k:[tuple(map(int,s.split())) for s in (HERE/f'base-{k}.txt').read_text().splitlines()] for k in (2,3,4)}
    for k,base in bases.items():
        assert len(base)=={2:13,3:45,4:154}[k] and all(
            sum(word[-1]*prod(COLUMNS[j][site[i]] for i,j in enumerate(word[:-1])) for word in base)==2**k
            for site in product(range(6),repeat=k))
    count=0
    for z in range(1,1<<dim):
        chars=[sum((((z&mask).bit_count()%2)<<j) for j,mask in enumerate(row)) for row in maps]
        for ids,c in corrections(chars,rows,bases):
            terms[ids]-=c
            count+=1
    terms={ids:c for ids,c in terms.items() if c}
    divisor=gcd(4**n,*terms.values())
    denominator=4**n//divisor
    data=''.join(' '.join(map(str,(*ids,c//divisor)))+'\n' for ids,c in sorted(terms.items()))
    path=HERE/f'witness-{n}-{len(terms)}-{denominator}.txt'
    path.write_bytes(data.encode('ascii'))
    print(f'{n} boards: {sample_count} sample terms and {count} correction terms.')
    return path
if __name__=='__main__':
    import sys
    for n in MAPS:
        path=build(n)
        if '--generate-only' not in sys.argv:check(path)

