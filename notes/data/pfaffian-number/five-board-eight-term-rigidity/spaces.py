"""Bit-plane vector arithmetic in characteristic three."""
from model import *
from functools import cache

faces=[tuple(k for k in range(1,6) if c[k]==1) for c in labels]
splits=list(combinations(range(5),2))


def vec_add(x,y):
    a,b=x;c,d=y
    return ((a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c))


class Basis:
    def __init__(self,vs=()):
        self.piv={}
        for v in vs:self.add(v)

    def run(self,v,insert=False):
        while v[0]|v[1]:
            e=(v[0]|v[1])&-(v[0]|v[1])
            if e not in self.piv:
                if insert:self.piv[e]=v if v[0]&e else v[::-1]
                return False
            q=self.piv[e];v=vec_add(v,q[::-1] if v[0]&e else q)
        return True

    def add(self,v):self.run(v,True)


@cache
def incident(v):
    vals=(sum((j-1)*5**k for k,j in enumerate(coord)) for coord in product(*(faces[i] for i in v)))
    return sum(1<<t for t in vals),0
