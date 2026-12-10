"""Generate rank-preserving test maps and examine the remaining local deletions."""
from flats import *
import random
ROOT=Path(__file__).parent


def embedding(k):
    rng=random.Random(201136+k)
    basis=list(product(range(5),repeat=k))
    matrix=[[rng.randrange(3) for _ in basis] for _ in range(25)] if k==3 else [[int(i==j) for j in range(25)] for i in range(25)]
    out=[]
    for w in product(range(10),repeat=k):
        col=[(-1)**sum(labels[u][i]<0 for u,i in zip(w,coord)) for coord in basis]
        code=[sum(a*b for a,b in zip(row,col))%3 for row in matrix]
        out.append((sum((a==1)<<i for i,a in enumerate(code))<<32)+sum((a==2)<<i for i,a in enumerate(code)))
    return ' '.join(map(str,out))
