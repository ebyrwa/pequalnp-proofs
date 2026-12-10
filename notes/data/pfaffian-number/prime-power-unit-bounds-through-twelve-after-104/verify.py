"""Verify signed-determinant lower bounds from short three-board projections."""
import json
from fractions import Fraction as F
from functools import cache
from math import comb
from pathlib import Path

PRICE = {"A": (F(1,6),F(1)), "B": (F(1,3), F(2,5)), "T": (F(1),F(0)),
         "I": (F(1),F(1)), "V": (F(5,21),F(2,7)), "W": (F(1,6),F(1,2)),
         "C": (F(3,11),F(2,11)), "S": (F(1),F(0))}
ORDER3 = [1,4,10,28,70,184,460,1152,2883,7209]
while len(ORDER3) < 12:
    ORDER3.append((5*ORDER3[-1]+1)//2)
TRIPLE = {11:471,9:393,3:153}

@cache
def cost(word):
    polynomial = [F(1)]
    for symbol in word:
        single,balanced = PRICE[symbol]
        new = [F(0)]*(len(polynomial)+1)
        for j,value in enumerate(polynomial):
            new[j] += balanced*value
            new[j+1] += single*value
        polynomial = new
    return tuple(x/comb(len(word),j) for j,x in enumerate(polynomial))

def rows(n, unit, marked):
    result = {}
    def add(word,demand):
        result[word] = (cost(word),demand)
    for trace in range(2):
        for a in range(n-trace+1):
            for b in range(n-trace-a+1):
                remaining = n-a-b-trace
                if remaining == n:
                    continue
                prefix = "A"*a+"B"*b+"T"*trace
                word = prefix+"I"*remaining
                add(word, (ORDER3 if trace else unit)[remaining])
                if remaining == 1:
                    for symbol in ("WV" if trace else "WCS"):
                        add(prefix+symbol,1)
                if remaining == 3 and not trace and marked:
                    marked_cost = cost(prefix+"TII")
                    for slope,demand in TRIPLE.items():
                        charge = tuple(slope*x+3*y for x,y in zip(cost(word), marked_cost))
                        result[f"{word}@{slope}"] = (charge,demand)
    return result

def ceil4(n):
    return -(-n//4)

def possible(k,q,r):
    if 6*k < 15*q+r:
        return False
    single_low = max(0,ceil4(5*q+r-2*k))
    bal_low = max(0,ceil4(6*q-2*k))
    single_high = k-ceil4(10*q)
    bal_high = k-ceil4(9*q+r)
    low = max(6*single_low,k-10*bal_high,r)
    high = min(6*single_high,k-10*bal_low,6*k-15*q)
    return single_low<=single_high and bal_low<=bal_high and low<=high

def certified_bound(weights, constraints, n, q):
    assert weights and all(k in constraints and type(v) is int and v>0 for k,v in weights.items())
    cap = max(sum(w*constraints[k][0][j] for k,w in weights.items()) for j in range(n+1))
    demand = sum(w*constraints[k][1] for k,w in weights.items())
    bound = F(demand)/cap
    first = -(-bound.numerator//bound.denominator)
    k = first
    while not possible(k,q,ORDER3[n-1]):
        k += 1
    return first,k

def check():
    for z,h in [(38,53),(39,42),(40,33),(41,30)]:
        assert all(h+s*z>=v for s,v in TRIPLE.items())
    cert = json.loads(Path(__file__).with_name("certificates.json").read_text())
    for mode,marked in [("seed",False),("marked",True)]:
        unit = [1,4,13,38,104]
        for n in range(5,13):
            weights,claim = cert[mode][str(n)]
            first,k = certified_bound(weights,rows(n,unit,marked),n,unit[-1])
            assert k==claim
            print(mode,n,first,k)
            unit.append(k)

if __name__ == "__main__":
    check()
