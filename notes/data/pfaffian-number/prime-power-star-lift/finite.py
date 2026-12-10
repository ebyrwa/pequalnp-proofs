"""Exact finite-size consequences of the star substitution."""
from fractions import Fraction
from count import starters, step, progression
from star_lift import start, v3, IDS, BAD
from collections import Counter


def reach(t):
    states=set(starters(1,3**t)) | set(starters(2,3**t))
    todo=list(states)
    while todo:
        state=todo.pop()
        children,_=step(state)
        for child in children:
            if child not in states:
                states.add(child)
                todo.append(child)
    ordered=sorted(states)
    idx={s:i for i,s in enumerate(ordered)}
    rows=[[(idx[c],ways) for c,ways in step(s)[0].items()] for s in ordered]
    emitted=[step(s)[1] for s in ordered]
    return rows,emitted


def advance(rows,vector):
    return [sum(ways*vector[j] for j,ways in row) for row in rows]


def closed(k,parity):
    assert k>=1
    if parity==1:
        q,r=divmod((97+280*k)*7**(k-1)+3*2**(k-1),5)
        assert r==0
        return q
    return (206+140*k)*7**(k-1)


def verify():
    rows,x=reach(2)
    assert len(rows)==35
    y=advance(rows,x)
    z=advance(rows,y)
    v=advance(rows,z)
    assert all(d==16*c-77*b+98*a for a,b,c,d in zip(x,y,z,v))
    for p in (1,2):
        vals=progression(p,2,4)
        assert vals[1:]==[closed(k,p) for k in range(1,5)]
    for n,k,p in [(800,399,2),(801,400,1)]:
        assert n==2*k+p
        assert 3**(n-6)*closed(k,p)<796*8**(n-6)
    marking=Fraction(1,1024)
    bound=7+14*marking+14*marking**2
    assert 1024**2*bound**1005 < Fraction(8,3)**2010
    pref=5+26*marking/bound
    assert pref**2 < 4*bound and (2+8*marking/3)*pref < 2*bound
    assert 796 > 2*Fraction(8,3)**6
    assert 15**27 * 28**28 > 7**14 * 6**28 * 27**27
    starts=Counter((v3(c),int(IDS.index(w[-1]) in BAD)) for w,c in start(2,3**12).items()
                   if c and w[-1] in IDS)
    assert starts=={(0,0):6,(0,1):4,(1,0):8,(1,1):4}
    print("Checked the order-three recurrence on all 35 reachable states modulo 9.")
    print("The modulo-nine construction beats the real lower bound for every n >= 800.")
    print("The precision slope 1/1005 gives a rate strictly below 8/3.")


if __name__=="__main__":
    verify()
