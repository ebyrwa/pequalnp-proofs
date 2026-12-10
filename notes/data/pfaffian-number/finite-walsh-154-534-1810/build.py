"""Generate three finite Walsh-code formulas, then check every matching coefficient."""
from collections import Counter
from itertools import product
from functools import reduce
from math import gcd, prod
from operator import xor
from pathlib import Path
from check_witness import check

HERE = Path(__file__).resolve().parent
COLUMNS = [(1,) + signs for signs in product((1, -1), repeat=5) if signs.count(-1) % 2]
SINGLETONS = [tuple(1 - 2*(i == g) for i in range(6)) for g in range(6)]
MAPS = {
    4: [(1,6,12), (2,12,9), (4,9,3), (8,3,6)],
    5: [(1,6,26), (2,12,21), (4,24,11), (8,17,22), (16,3,13)],
    6: [(1,22,46), (2,28,41), (4,25,35), (8,7,51), (16,11,38), (32,14,21)],
}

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

def corrections(character, rows, pair):
    zeros = [i for i,h in enumerate(character) if h==0]
    if len(zeros)<2:
        for selection in product(*(rows[h] for h in character)):
            ids,coefs = zip(*selection)
            yield ids, prod(coefs)
        return
    assert len(zeros)==2
    other = [i for i,h in enumerate(character) if h]
    for selection in product(*(rows[character[i]] for i in other)):
        ids = [None]*len(character)
        factor = 1
        for pos,(atom,c) in zip(other,selection):
            ids[pos]=atom
            factor*=c
        for a,b,c in pair:
            ids[zeros[0]],ids[zeros[1]] = a,b
            yield tuple(ids),factor*4*c

def build(n):
    maps=MAPS[n]
    assert all(row[0]==1<<i for i,row in enumerate(maps))
    terms=Counter()
    samples=0
    for word in product(range(6),repeat=n):
        if syndrome(word,maps):continue
        ids,weights=zip(*(orient(SINGLETONS[g],1) for g in word))
        terms[ids]+=(1<<n)*prod(weights)
        samples+=1
    assert samples==3**n
    rows=walsh()
    pair=[tuple(map(int,s.split())) for s in (HERE/'base-2.txt').read_text().splitlines()]
    assert len(pair)==13 and all(sum(c*COLUMNS[a][i]*COLUMNS[b][j] for a,b,c in pair)==4
                                 for i,j in product(range(6),repeat=2))
    count=0
    for z in range(1,1<<n):
        chars=[sum((((z&mask).bit_count()%2)<<j) for j,mask in enumerate(row)) for row in maps]
        for ids,c in corrections(chars,rows,pair):
            terms[ids]-=c
            count+=1
    terms={ids:c for ids,c in terms.items() if c}
    divisor=gcd(4**n,*terms.values())
    denominator=4**n//divisor
    data=''.join(' '.join(map(str,(*ids,c//divisor)))+'\n' for ids,c in sorted(terms.items()))
    path=HERE/f'witness-{n}-{len(terms)}-{denominator}.txt'
    path.write_text(data)
    print(f'{n} boards: {samples} sample terms and {count} correction terms.')
    check(path)
if __name__=='__main__':
    for n in MAPS:build(n)
