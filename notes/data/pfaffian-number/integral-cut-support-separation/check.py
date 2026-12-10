"""Replay the two-board witness using exact rational and modular arithmetic."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def main():
    data=json.loads(Path(__file__).with_name("support.json").read_text())
    signs=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
    cut=data["cut"]
    assert len(set(cut))==len(cut)==5
    rational=[Fraction(0)]*36
    mod9=[0]*36
    pairs=set()
    for i,j,num,den in data["terms"]:
        assert 0<=i<16 and 0<=j<16 and (i,j) not in pairs
        pairs.add((i,j))
        column=[a*b for a in signs[i] for b in signs[j]]
        assert sum(column[k] for k in cut)%3==0
        w=Fraction(num,den)
        assert w
        triple=3*w
        c=triple.numerator*pow(triple.denominator,-1,9)%9
        for pos,v in enumerate(column):
            rational[pos]+=v*w
            mod9[pos]=(mod9[pos]+v*c)%9
    assert rational==[1]*36 and mod9==[3]*36
    assert len(cut)%3==2
    print(f"{len(pairs)} distinct signing pairs express the real target and three times the target modulo nine.")
    print("The five-coordinate functional kills every pair modulo three and takes target value two.")


if __name__=="__main__":
    main()
