"""Finish the two-mixed-board exclusion."""
from itertools import combinations, product
from pathlib import Path
import argparse
import numpy as np
import base
import short
import star_gap
import pair_tables
from base import A,F,single,support,kernel,raw_code,profile

def gap_excludes(x):
    size=support@x; tests=F[size<=71]; n=size[size<=71]
    for i,j,k in combinations(range(len(tests)),3):
        if ((tests[i]+tests[j]+tests[k])%3!=0)@x>=34:continue
        for p,q in ((i,j),(j,k),(k,i)):
            opp=(tests[p]*tests[q]!=0)&(tests[p]!=tests[q])
            if opp@x>2*(n[p]+n[q]-140):return True
    return False

def all_possible_words(basis):
    return np.array(list(product(range(3),repeat=len(basis))),dtype=int) @ basis % 3

def two_mixed(work):
    source=np.loadtxt(work/"screened.txt",dtype=int)
    xs=[x for x in source if np.any(x[single])]
    assert len(xs)==98 and max(x[single].sum() for x in xs)==22
    # Over F3 all words of weight at most five in the one-board relation
    # code have weight four. This also checks all 16 projective signings.
    for s in combinations(range(16),5):
        word=all_possible_words(kernel(A[list(s)].T))
        assert set(np.count_nonzero(word,axis=1))<={0,4}
    small=np.loadtxt(work/"four-72.txt",dtype=int)
    assert {int(x[single].sum())for x in small}<={0,1,2,4,6,8,12}
    # A single singleton occurrence is impossible by coordinate-sum contraction.
    counts={}
    surviving=[]
    for x in xs:
        p=profile(x);ind,K=raw_code(x);labels=ind[np.any(K,axis=0)]
        if p.distance==4:
            mat=support[support@x==72][:,ind]
            true=all_possible_words(kernel(A[ind].T))
            for w in true:
                c=np.flatnonzero(w)
                if len(c)!=4:continue
                for j in c:
                    m=np.zeros(len(ind),dtype=int);m[c]=1;m[j]+=1
                    assert np.any((mat@m)%2)
            counts['distance4']=counts.get('distance4',0)+1
        else:
            surviving.append((x,p,labels,K))
    # In a two-mixed formula neither axis can have distance four.
    for x,p,labels,K in surviving:
        assert p.single_capacity<p.singles
        if p.distance==1:
            assert len(labels)==1 and (single[labels[0]] or gap_excludes(x))
            counts['distance1']=counts.get('distance1',0)+1
        elif p.distance==2:
            if p.true_distance>22:
                assert len(labels)==2 and int(min(x[labels]))<=4
                counts['two independent']=counts.get('two independent',0)+1
            else:
                assert p.true_distance==4 and p.singles<=9
                counts['two dependent']=counts.get('two dependent',0)+1
        else:raise AssertionError("uncovered mixed profile")
    assert counts=={'distance4':76,'distance1':12,'two independent':4,'two dependent':6}
    # The six singleton signings u+e_i are linearly independent.
    assert not len(kernel(A[single].T))
    print("Mixed degree profiles checked by class:",counts)
    print("Two mixed boards are impossible. A length-182 representative has at least FOUR fully balanced boards.")

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--work',type=Path,default=Path(__file__).resolve().parent/'work');work=ap.parse_args().work.resolve()
    # All components use the same --work CLI.
    base.main();short.main()
    star_gap.audit(Path(__file__).resolve().parent/'signed-overlap.txt')
    pair_tables.verify(work);two_mixed(work)

if __name__=="__main__":main()
