"""Verify the finite modulo-nine bounds with exact rational arithmetic."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from margins import refine
from rows import constraints,cost,TERNARY,P

EXPECTED_UNIT=[38,102,268,702,1834,4788,12513,32691,85343,222577]
EXPECTED_EXTRA=[15,43,123,351,1004,2861,8107,22782,63282,174024]

def geometry():
    labels=[(1,)+v for v in product((1,-1), repeat=5) if v.count(-1)%2]
    for key,form in {"A":(1,1,1,1,1,6),"B":(1,1,1,1,-1,-1),"T":(1,1,1,1,1,1)}.items():
        for i,single in enumerate([True,False]):
            group=[w for w in labels if bool(sum(w))==single]
            def hit(w):
                return sum(x*y for x,y in zip(w,form))%9!=0
            assert F(sum(hit(w) for w in group),len(group))==P[key][i]
            if key!="T":
                assert sum(form)%3 and all(hit(w)==bool(sum(x*y for x,y in zip(w,form))%3) for w in group)
    for pairs,keys in [([(0,4),(2,3),(3,1),(6,0)],"WV"), ([(1,4),(2,3),(3,1),(6,0)],"WCS")]:
        for key in keys:
            x,y=P[key]
            assert all(x*s+y*b>=1 for s,b in pairs)

def main():
    geometry()
    certs=json.loads(Path(__file__).with_name("certificates.json").read_text())
    unit=[1,4,13]
    for n in range(3,13):
        vals={}
        for mode in ("unit","additional"):
            rows=constraints(n,mode,unit)
            claim,weights=certs[str(n)][mode]
            assert all(k in rows and isinstance(w,int) and w>0 for k,w in weights.items())
            cap=max(sum(w*cost(k)[j] for k,w in weights.items()) for j in range(n+1))
            bound=sum(w*rows[k] for k,w in weights.items())/cap
            assert -(-bound.numerator//bound.denominator)==claim
            vals[mode]=claim
        unit.append(refine(max(vals["unit"],{3:38,4:102}.get(n,0)),unit[-1],TERNARY[n-1]))
        assert unit[-1]==EXPECTED_UNIT[n-3] and vals["additional"]==EXPECTED_EXTRA[n-3]
        print(n,unit[-1],vals["additional"],TERNARY[n]+vals["additional"])

if __name__=="__main__":
    main()
