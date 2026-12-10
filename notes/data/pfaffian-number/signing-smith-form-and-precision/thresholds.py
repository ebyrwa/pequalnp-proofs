from math import comb
from collections import Counter

def thresholds(n,checks,p=3):
    levels=Counter({0:1})
    for _ in range(n):
        levels=Counter({j:levels[j]+4*levels[j-1]+levels[j-2] for j in range(max(levels)+3)})
    costs=sorted(levels.elements())
    wanted=set(checks)
    cap=0;val=0
    results={}
    for s,cost in enumerate(costs[:max(wanted)],1):
        val+=cost
        e=val-cost//2
        bound=s**s
        while p**(2*cap)*4**e<=bound:
            cap+=1
        if s in wanted:results[s]=cap
    return results

if __name__=="__main__":
    for n,checks in [(2,[13]),(3,[41,42,43]),(4,[113,154]),(5,[303,534]),(6,[811,1810])]:
        print(n,thresholds(n,checks))
