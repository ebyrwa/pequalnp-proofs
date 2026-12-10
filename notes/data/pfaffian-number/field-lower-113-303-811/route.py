"""Translate an eight-cell histogram into one-axis color pool totals."""

def groups(h, axis):
    pools = [[0]*4 for _ in range(2)]
    for cell, mass in enumerate(h):
        b,c = [cell >> (2-k) & 1 for k in range(3) if k != axis]
        pools[cell >> (2-axis) & 1][2*b+c] = mass
    return pools


def query(h, axis):
    b,s = groups(h,axis)
    one,two = sorted(((s[1],b[1]),(s[2],b[2])))
    return (*one,*two,s[3],b[3])
