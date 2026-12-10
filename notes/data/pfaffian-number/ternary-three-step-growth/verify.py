"""Test ternary equality tables on the three axes of an even-parameter endpoint."""
from tables import *
from collections import Counter


class TripleSearch:
    def __init__(self,mats,small,odd):
        self.mats=mats
        self.small=small
        degree=self.mats[0].sum(0)
        self.sym=G[np.all(degree[G]==degree,axis=1)]
        self.tight=np.flatnonzero(A@degree==(182 if odd else 162))
        self.lifts={}
        for i,small in enumerate(self.small):
            for p in G:
                key=tuple(small[0].sum(0)[p]-(96 if odd else 98))
                self.lifts[key]=i,p
        self.pairs=list(combinations(range(3),2))
        self.cols=[tuple(i for i in range(3) if i!=j) for j in range(3)]
        self.codes={m:j for j,m in enumerate(self.lifts)}
        self.values=list(self.lifts)
        self.forward=[[self.codes[tuple(row)] for row in (A@m)[self.tight]] for m in self.mats]
        self.reverse=[[self.codes[tuple(row)] for row in (A@m.T)[self.tight]] for m in self.mats]

    @cache
    def marked(self,x,y):
        i,p=self.lifts[self.values[x]];j,q=self.lifts[self.values[y]]
        if i!=j:return None
        return np.ascontiguousarray(self.small[i][:,p,:][:,:,q])

    @cache
    def parts(self,x,y,side,cut):
        t=self.marked(x,y)
        if t is None:return {}
        if side:t=t.transpose(0,2,1)
        rows=t[:,np.flatnonzero(A[self.tight[cut]]),:].sum(1).astype(np.int16)
        ans={}
        for k,row in enumerate(rows):
            key=row.tobytes()
            ans[key]=ans.get(key,0)|(1<<k)
        return ans

    @cache
    def couplings(self,x,y,side,f,r,s,other,e):
        l=self.parts(x,y,side,f);m=self.parts(r,s,other,e)
        return tuple((l[k],m[k]) for k in l.keys()&m.keys())

    def system(self,ids):
        orientation={}
        for (a,b),t in zip(self.pairs,ids):
            orientation[a,b]=self.forward[t];orientation[b,a]=self.reverse[t]
        tags=[];dom=[];types=[]
        for a,(b,c) in enumerate(self.cols):
            for e,(x,y) in enumerate(zip(orientation[a,b],orientation[a,c])):
                t=self.marked(x,y)
                if t is None:return None
                tags.append((a,e));types.append((x,y))
                dom.append((1<<len(t))-1)
        links=[]
        for i,(a,e) in enumerate(tags):
            for j,(b,f) in enumerate(tags[:i]):
                if a==b:continue
                opts=self.couplings(*types[i],self.cols[a].index(b),f,*types[j],self.cols[b].index(a),e)
                if not opts:return None
                links.append((i,j,opts))
        return tags,types,dom,links

    def solve(self,g,limit=1):
        tags,types,domain,edges=g
        self.nodes=0;answers=[]
        def dfs(ds):
            self.nodes+=1
            while True:
                changed=False
                for i,j,opts in edges:
                    p,q=ds[i],ds[j];x=y=0
                    for a,b in opts:
                        if p&a and q&b:x|=a;y|=b
                    n,m=p&x,q&y
                    if not n or not m:return
                    if n!=p or m!=q:ds[i]=n;ds[j]=m;changed=True
                if not changed:break
            todo=[(d.bit_count(),i) for i,d in enumerate(ds) if d&(d-1)]
            if not todo:
                answers.append([x.bit_length()-1 for x in ds]);return
            _,i=min(todo);v=ds[i]
            while v and len(answers)<limit:
                bit=v&-v;v-=bit;sd=ds.copy();sd[i]=bit;dfs(sd)
        dfs(domain)
        return answers

def main():
    saved=Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        try:
            os.chdir(work)
            seven.main(True)
            small=[[],[]]
            for line in Path("tables.dat").read_text().splitlines():
                i,j,*cells=map(int,line.split())
                assert i==j
                small[i].append(np.array(cells,dtype=np.int16).reshape(16,16)[np.ix_(B,B)])
            assert list(map(len,small))==[720,16]
            for odd in (False,True):
                z=TripleSearch(tables(work,odd),[np.array(a) for a in small],odd)
                counts=Counter()
                for ids in representatives(z.mats,z.sym):
                    counts['all']+=1
                    system=z.system(ids)
                    if system is not None:
                        counts['pairwise']+=1
                        assert not z.solve(system)
                assert (counts['all'],counts['pairwise'])==((500,0) if odd else (446,1))
                print('Odd' if odd else 'Even',dict(counts),'globally compatible: zero')
        finally:
            os.chdir(saved)
    print("For Q = 16u+6, the three-step bound is 250u+107 and the four-step bound is 625u+269.")

if __name__=='__main__':main()
