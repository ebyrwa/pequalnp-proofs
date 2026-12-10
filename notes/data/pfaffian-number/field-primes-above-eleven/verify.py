"""Check the prime-characteristic exclusions using integer arithmetic only."""
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
import json
from rare import masks
from traces import COLS,SINGLE,norm,spectra
from largeprime import main as check_weights

ROOT=Path(__file__).resolve().parent

def main():
    check_weights()
    b=sorted(set(range(16))-SINGLE)
    pairs=list(combinations(range(6),2))
    assert all(sum(norm(i,q)!=0 for q in pairs)==6 for i in b)
    for k in range(4):
        for labels in combinations_with_replacement(b,k):
            assert any(all(norm(i,q)==0 for i in labels)for q in pairs)
    assert 22*36<225*4
    spectra()
    allowed=masks()
    hints=json.loads((ROOT/'cover.json').read_text())
    for (n,p),orbits in allowed.items():
        key=f'{n},{p}'
        if p>=13 or (n==13 and p in (7,11)):
            for idx,yes in enumerate(orbits):
                cap=35-n
                if 4*sum(not a for a in yes)>cap*36:continue
                w={int(i):v for i,v in hints[key][idx].items()}
                assert all(v>0 and not yes[i]for i,v in w.items())
                weights=[]
                for i,j in product(b,repeat=2):
                    weights.append(sum(w.get(k,0)for k,(q,r) in enumerate(product(pairs,repeat=2))
                                       if norm(i,q)and norm(j,r)))
                assert 4*sum(w.values())>cap*max(weights)
            print('Excluded histogram',n,'in characteristic',p)
    print('The lower bounds 113, 303, and 811 hold in characteristic zero and every prime characteristic at least 13.')

if __name__=='__main__':main()
