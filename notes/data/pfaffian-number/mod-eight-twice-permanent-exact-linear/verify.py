"""Construct a shortest formula for twice the target over Z/8."""
from itertools import product


def parity(x):
    return x.bit_count() % 2


def formula(n):
    if n < 1:
        raise ValueError("at least one board is required")
    count = 2*n + 2
    full = (1 << count) - 1
    positive = (1 << (n + 2)) - 1

    def weight(word):
        return 2*(word & positive).bit_count() - word.bit_count()

    def lift(word):
        assert not parity(word)
        return word ^ full if weight(word) % 4 else word

    axes = []
    prefix = 0
    for i in range(n):
        x0 = 3 << (2*i)
        y0 = (1 << (2*i+1)) ^ (1 << (2*n)) ^ prefix
        x, y = lift(x0), lift(y0)
        z = x ^ y ^ full
        axes.append((0,x,y,z,0,0))
        prefix ^= x0

    assert weight(full) == 2
    for i, row in enumerate(axes):
        assert row[1] ^ row[2] ^ row[3] == full
        assert all(weight(v) % 4 == 0 for v in row)
        assert all(not parity(a & b) for other in axes[:i] for a in row for b in other)
    sites = [tuple(sum(((cuts[k] >> j) & 1) << k for k in range(6))
                   for cuts in axes) for j in range(count)]
    assert len(set(sites)) == count
    assert all(not (word & 1) and parity(word) for site in sites for word in site)
    coefficients = [1]*(n+2) + [-1]*n
    return sites, coefficients


def direct(n):
    sites, cs = formula(n)
    for matchings in product(range(6), repeat=n):
        value = sum(c*(-1)**sum((z >> k) & 1 for z,k in zip(site,matchings))
                    for c,site in zip(cs,sites))
        assert value % 8 == 2


if __name__ == "__main__":
    for boards in range(1,6):
        direct(boards)
    for boards in [6,7,8,12,20,32,64,100]:
        formula(boards)
    print("Checked every matching tuple through five boards.")
    print("Checked cross-board equations and distinct sites up to 100 boards.")
