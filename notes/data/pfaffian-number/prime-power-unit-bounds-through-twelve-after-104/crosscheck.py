"""Cross-check every used row by assigning all singleton positions individually."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb,lcm,prod
from pathlib import Path
import json
from verify import PRICE, rows

@cache
def direct(key):
    word,sep,extra=key.partition("@")
    n=len(word)
    scale=prod(lcm(PRICE[s][0].denominator,PRICE[s][1].denominator) for s in word)
    base=[]
    for s in word:
        single,balanced=PRICE[s]
        den=lcm(single.denominator,balanced.denominator)
        base.append((int(den*balanced),int(den*single)))
    total=[0]*(n+1)
    for assignment in product(range(2),repeat=n):
        score=prod(q[j] for q,j in zip(base,assignment))
        if sep:
            marked=sum(j for s,j in zip(word,assignment) if s=="I")
            score*=int(extra)+marked
        total[sum(assignment)]+=score
    return tuple(F(x,scale*comb(n,j)) for j,x in enumerate(total))

data=json.loads(Path(__file__).with_name("certificates.json").read_text())
for mode,items in data.items():
    initial=[1,4,13,38,104]
    for n in range(5,13):
        active,lower=items[str(n)]
        normal=rows(n,initial,mode=="marked")
        for key in active:
            assert direct(key)==normal[key][0],key
        initial.append(lower)
    print(mode, "verified all active charges by assigning singleton positions directly")

