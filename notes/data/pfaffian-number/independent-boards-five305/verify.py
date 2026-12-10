"""Exact incidence certificate excluding 304 raw signed products on five K_3,3 boards."""
from collections import Counter, defaultdict
from itertools import combinations, product

LABELS = [(1,) + signs for signs in product((1,-1),repeat=5) if signs.count(-1)%2]
COVECTORS = [(1,)*6] + [tuple(-1 if i in edge else 1 for i in range(6))
                        for edge in combinations(range(6),2)]
CUTS = [sum(1<<i for i,c in enumerate(LABELS) if sum(a*b for a,b in zip(c,f)))
        for f in COVECTORS]
FULL = (1<<16)-1


def half(indices,total,cap):
    """Generate the vector, its sum, and its sixteen through-label residues modulo four."""
    levels = [((),0,0,0)]
    for i in indices:
        new = []
        m = CUTS[i]
        for vector,s,a,b in levels:
            for t in range(min(cap,total-s)+1):
                lo = m if t&1 else 0
                hi = m if t&2 else 0
                new.append((vector+(t,),s+t,a^lo,b^hi^(a&lo)))
        levels=new
    return levels


def join(total,cap,target):
    """All slack vectors of given total with D^T*slack = target (mod 4)."""
    right=defaultdict(list)
    for v,s,a,b in half(range(8,16),total,cap):
        right[s,a,b].append(v)
    for v,s,a,b in half(range(8),total,cap):
        # -r has the same low bits as r; the high bits change exactly at odd residues.
        needlo,needhi=a,b^a
        if target==2:
            needhi ^= FULL
        else:
            assert target==0
        for w in right.get((total-s,needlo,needhi),()):
            yield v+w


def through(slack,i):
    return sum(v for m,v in zip(CUTS,slack) if m>>i&1)


def block_sums(x):
    return tuple(sum(x[i] for i in range(16) if c>>i&1) for c in CUTS)


def main():
    assert len(set(CUTS))==16 and all(c.bit_count()==6 for c in CUTS)
    assert all(sum(((m>>i)&1)*((m>>j)&1) for m in CUTS)==(6 if i==j else 2)
               for i,j in product(range(16),repeat=2))
    hist=Counter()
    row_sizes=set()
    for slack in join(12,12,0):
        # A row x has size 114.  D^T(Dx-42)=4x-24.
        z=[through(slack,i) for i in range(16)]
        assert all(v%4==0 for v in z)
        x=[6+v//4 for v in z]
        assert sum(x)==114
        assert block_sums(x)==tuple(42+v for v in slack)
        t=slack.count(0)
        six,nine=x.count(6),x.count(9)
        assert 2*t>=12+3*six-2*nine
        hist[(six,nine,t)]+=1
        row_sizes.update(42+v for v in slack)
    assert sum(hist.values())==2152 and len(hist)==9
    assert row_sizes=={42,43,44,46,48,50,54}
    print('Projected row types (size-6 entries, size-9 entries, tight cuts):',sorted(hist.items()))
    columns=Counter()
    for slack in join(18,3,2):
        # A parent label has size 19. Its six-label projections are 6+slack.
        # Thus D^T*slack = 4m+2, where m is its actual column.
        z=[through(slack,i) for i in range(16)]
        assert all(v%4==2 for v in z)
        m=[(v-2)//4 for v in z]
        if min(m)<0:
            continue
        assert sum(m)==19 and block_sums(m)==tuple(6+v for v in slack)
        six,nine=slack.count(0),slack.count(3)
        assert 3*six-2*nine>=7
        columns[six,nine]+=1
    assert sum(columns.values())==5376 and len(columns)==6
    print('Parent column types (size-6 entries, size-9 entries):',sorted(columns.items()))
    # At equality all column weights take their minimum, and all row bounds bind.
    assert {nine for six,nine in columns if 3*six-2*nine==7}=={1}
    assert {nine for six,nine,t in hist if 2*t==12+3*six-2*nine}=={0,6}
    assert 16%6
    tight=16*(12+7)//2+1
    budget=3*114*36
    required=256*87-36*304+7*tight
    assert (tight,budget,required)==(153,12312,12399) and required>budget
    print('At least',tight,'tight double cuts require',required,'singleton occurrences.')
    print('Exact available singleton occurrences:',budget)
    print('PASS: five real boards require at least 305 terms.')


if __name__=='__main__':
    main()
