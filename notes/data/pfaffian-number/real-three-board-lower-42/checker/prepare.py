from pathlib import Path
from binary import cuts, select, V
from staging import X,S

allowed=set()
for line in Path('min12.log').read_text().splitlines():
    if line.startswith("row "):
        row=list(map(int,line.split()[1:]))
        for c in cuts:
            y=[(c&r).bit_count() for r in row]
            cap=sum(y)
            for d in cuts:
                ss=sum(y[j] for j in select(d))
                sy=sum(row[j].bit_count() for j in select(d))
                allowed.add((12-sy-cap+ss,cap-ss,sy-ss,ss))
assert len(allowed)==17
Path('profiles.in').write_text('\n'.join(' '.join(map(str,v)) for v in sorted(allowed)))
with open('weights41.in','w') as f:
    print(len(X),S,file=f)
    for i,x in X.items():
        print(i,*x,file=f)
    print(*V,file=f)
    print(*cuts,file=f)
