"""Certify every exchange deleting at most eight of the 184 given signed terms."""
from collections import Counter,defaultdict
from pathlib import Path
import json,os,subprocess,tempfile
import numpy as np
from model import labels,paths,terms
from flats import dataset,rank
from closure import embedding
from orbits import certify,signature,T
from biorthogonal import inspect
from defect_one import trial_rank

ROOT=Path(__file__).resolve().parent
def first_flats(path,w,s):
    certificates=json.loads((ROOT/(path.stem+'-sym.json')).read_text())
    original=dict(zip(w,s));perms=[]
    for image,maps in certificates:
        assert image[0]==0 and sorted(image)==list(range(5))
        trans={}
        for word,coef in zip(w,s):
            v=[-1]*5
            for j,(h,k) in enumerate(zip(maps,image)):
                p,sign=T[h];v[k]=p[word[j]];coef*=sign[word[j]]
            trans[tuple(v)]=coef
        assert trans==original
        perms.append(T[maps[0]][0])
    ranks=[rank(labels[i] for i in range(10) if m>>i&1) for m in range(1024)]
    flats=[m for m in range(1,1024) if all((m>>i)&1 or ranks[m|(1<<i)]>ranks[m] for i in range(10))]
    def change(m,p):return sum(1<<p[i] for i in range(10) if m>>i&1)
    # Orbit closure also handles a nonclosed list of certified generators.
    good=[];seen=set()
    for m in flats:
        if m in seen:continue
        good.append(m);seen.add(m);todo=[m]
        while todo:
            h=todo.pop()
            for p in perms:
                q=change(h,p)
                if q not in seen:seen.add(q);todo.append(q)
    assert seen==set(flats)
    return good

def group_cases(lines,w,s):
    groups=[];buckets=defaultdict(list)
    for line in lines:
        ids=list(map(int,line.split()))[1:]
        data=([w[i] for i in ids],[s[i] for i in ids])
        bucket=buckets[signature(data[0])]
        for k in bucket:
            if certify(groups[k],data):break
        else:
            bucket.append(len(groups));groups.append(data)
    return groups

def main():
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        for name in ('flats','close'):
            subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(ROOT/(name+'.cpp')),'-o',str(work/name)],check=True)
        maps=embedding(2)+'\n'+embedding(3)+'\n'
        for path in paths():
            w,s=terms(path);canonical=first_flats(path,w,s)
            inp=dataset(path)+str(len(canonical))+'\n'+' '.join(map(str,canonical))+'\n'
            emb=work/'embed'
            emb.write_text('\n'.join(' '.join(map(str,row))for row in w)+'\n'+maps)
            for n in range(2,9):
                regions=work/'regions'
                with regions.open('w') as f:
                    subprocess.run([work/'flats',str(n)],input=inp,stdout=f,text=True,check=True)
                cases=subprocess.check_output([work/'close',emb,regions],text=True).splitlines()
                groups=group_cases(cases,w,s);kinds=Counter()
                for sub,sign in groups:
                    answer,_=inspect(sub,sign)
                    kind='full rank'
                    if answer is None:answer,_=trial_rank(sub,sign,n);kind='one below full rank'
                    assert answer is True,(path,n,sub)
                    kinds[kind]+=1
                print(path.name,n,'remaining subsets',len(cases),'orbits',len(groups),dict(kinds),flush=True)
    print('Both witnesses have unique shortest signed subdecompositions through eight summands.')

if __name__=='__main__':main()
