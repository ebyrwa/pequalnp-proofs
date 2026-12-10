"""Count the generated formula by collecting equal passive prefixes, without listing the words."""
from collections import Counter, defaultdict, deque
from functools import cache
from star_lift import IDS, RULES, formula, start
import argparse


@cache
def normalize(m, vals):
    if not any(vals):
        return None
    while all(v%3==0 for v in vals):
        vals=tuple(v//3 for v in vals)
        m//=3
    first=next(v for v in vals if v%3)
    factor=pow(first,-1,m)
    return m,tuple(factor*v%m for v in vals)


@cache
def step(state):
    m,vals=state
    out=defaultdict(lambda:[0]*11)
    index={v:i for i,v in enumerate(IDS+[0])}
    for e,val in enumerate(vals):
        if not val:continue
        for (a,b,c),num in RULES[IDS[e]].items():
            out[a,b][index[c]]+=val*num
    states=Counter()
    emitted=0
    for v in out.values():
        v=[w%m for w in v]
        emitted+=sum(x!=0 for x in v)
        nxt=normalize(m,tuple(v[:10]))
        if nxt:
            states[nxt]+=1
    # All eleven entries share the same invertible denominator, irrelevant to support.
    return states,emitted


def starters(parity,m):
    words=start(parity,m)
    raw=defaultdict(lambda:[0]*10)
    for w,c in words.items():
        if w[-1] in IDS:
            raw[w[:-1]][IDS.index(w[-1])]+=c
    return Counter(st for v in raw.values() if (st:=normalize(m,tuple(c%m for c in v))))


def progression(parity,t,steps):
    modulus=3**t
    states=starters(parity,modulus)
    counts=[len({w for w,c in start(parity,modulus).items() if c%modulus})]
    for _ in range(steps):
        new=Counter()
        count=0
        for st,freq in states.items():
            children,emitted=step(st)
            count+=freq*emitted
            for child,ways in children.items():
                new[child]+=ways*freq
        states=new
        counts.append(count)
    return counts


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--power',type=int,default=2)
    p.add_argument('--steps',type=int,default=6)
    opt=p.parse_args()
    for parity in (1,2):
        values=progression(parity,opt.power,opt.steps)
        print(f"Start with {parity} board(s):",values)
        assert all(values[k]==len(formula(2*k+parity,opt.power)) for k in range(min(3,len(values))))
    print("Distinct live states checked:",step.cache_info().currsize)
