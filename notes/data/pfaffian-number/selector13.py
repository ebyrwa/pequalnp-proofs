"""Boolean Fourier extension of the optimal two-board formula on two quadratic pieces."""
from itertools import product
from collections import Counter
terms=[(0,0,1),(1,1,1),(2,2,1),(3,15,-1),(4,4,1),(4,8,1),(8,4,1),(8,8,1),(12,12,-1),(13,13,-1),(14,14,-1),(15,3,-1),(15,15,2)]
def dot(a,b):return (a&b).bit_count()%2
F=[sum(w*(-1)**dot(16*i+j,x)for i,j,w in terms)for x in range(256)]
assert set(F)=={-4,4}
def degree(f):
    v=[int(a<0)for a in f];bits=len(f).bit_length()-1
    for j in range(bits):
        for m in range(len(f)):
            if m>>j&1:v[m]^=v[m^(1<<j)]
    return max((m.bit_count()for m in range(len(f))if v[m]),default=0)
def restrictions(k):
    i=(k&-k).bit_length()-1;bits=[1<<j for j in range(8)if j!=i]
    reps=[]
    for b in range(2):
        f=[]
        for y in range(128):
            x=sum(t for j,t in enumerate(bits)if y>>j&1)
            x|=(b^dot(x,k))<<i;f.append(F[x])
        reps.append(degree(f))
    return reps
print([(k,restrictions(k))for k in range(1,256)if max(restrictions(k))<=2])
D=[0,1,2,4,8,15]
assert all(F[x*16+y]==4*(-1)**((x==15)+(y==15))for x,y in product(D,repeat=2))
frequencies=[16*i+j for i,j,w in terms];span={0}
for a in frequencies:
    span|={v^(a^frequencies[0])for v in span}
assert len(span)==32 and restrictions(204)==[2,2]
