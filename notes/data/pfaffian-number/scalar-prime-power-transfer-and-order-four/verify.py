"""Check the Smith-row implications including zero diagonal entries."""
from math import gcd
from itertools import product


def main():
    tested=0
    for p in (2,3,5):
        for t in range(1,9):
            target=p**t
            for d in range(1,t+1):
                for e in range(1,9):
                    source=p**e
                    for s in range(e+1):
                        r=p**s
                        equals=(p**(d-1)*r)%gcd(target,source)!=0
                        transfers=True
                        for a,m in product([0]+[p**j for j in range(9)],repeat=2):
                            if (m*r)%gcd(a,source)==0 and (p**(t-d)*m)%gcd(a,target)!=0:
                                transfers=False
                                break
                        assert transfers==equals
                        tested+=1
    assert (12%gcd(4,24),12%gcd(8,24))==(0,4)
    print(tested,"cyclic source and target choices checked.")


if __name__=="__main__":
    main()
