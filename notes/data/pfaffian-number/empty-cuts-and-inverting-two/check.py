"""Check the finite ring examples with all one-board covectors."""
from itertools import product


C = [(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2]
FULL = (1<<len(C))-1


def supports(modulus):
    masks=set()
    for f in product(range(modulus),repeat=6):
        if sum(f)%modulus:
            mask=0
            for i,v in enumerate(C):
                if sum(x*y for x,y in zip(f,v))%modulus:
                    mask |= 1<<i
            masks.add(mask)
    return masks


def main():
    assert supports(2)=={FULL}
    ternary=supports(3)
    assert 0 not in ternary and supports(6)==ternary
    assert 0 in supports(4)
    for m in (4,8,12,16,20,24,100):
        q=m//4
        assert 6*q%m and all(sum(v)*q%m==0 for v in C)
    for i in range(6):
        single=[1-2*int(i==j) for j in range(3)]
        triple=1-2*int(i<3)
        assert sum(single)-triple==2
    assert all(all((1-x)%2==0 for x in v) for v in C)
    print("All detecting one-board supports agree modulo 3 and 6.")
    print("Modulo 2 all detecting supports are full; modulo 4 an empty detecting support occurs.")
    print("Verified explicit order-four witnesses and the integral four-term identity for twice the target.")


if __name__=="__main__":
    main()
