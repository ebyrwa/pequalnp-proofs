"""Exact expected costs of independently permuted matching-coordinate cuts."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

P = {"A":(F(1,6),F(1)), "B":(F(1,3),F(2,5)), "T":(F(1),F(0)),
     "I":(F(1),F(1)), "V":(F(5,21),F(2,7)), "W":(F(1,6),F(1,2)),
     "C":(F(3,11),F(2,11)), "S":(F(1),F(0))}
# A unit target has at least one singleton. Its remaining lower hull joins
# (1,4) to (3,1), and (3,1) to (6,0).
TERNARY=[1,4,10,28,70,184,460,1152,2883,7209]
for _ in range(12):
    TERNARY.append((5*TERNARY[-1]+1)//2)

@lru_cache(None)
def cost(pattern):
    p=[F(1)]
    for key in pattern:
        s,b=P[key]
        p=[(p[i]*b if i<len(p) else 0)+(p[i-1]*s if i else 0) for i in range(len(p)+1)]
    return tuple(v/comb(len(pattern),i) for i,v in enumerate(p))

def constraints(n,mode,unit):
    result={}
    def add(keys,goal):
        keys="".join(sorted(keys));result[keys]=max(result.get(keys,0),goal)
    for trace in ([1] if mode=="additional" else [0,1]):
        for a in range(n-trace+1):
            for b in range(n-trace-a+1):
                r=n-a-b-trace
                prefix="T"*trace+"A"*a+"B"*b
                if r<n:
                    add(prefix+"I"*r, (TERNARY if trace else unit)[r])
                if r==1:
                    for facet in ("WV" if trace else "WCS"):
                        add(prefix+facet,1)
    return result
