"""Rebuild the scalar carry and the starting formulas with exact integer arithmetic."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod
from source import B, Z, U, HERE, WORDS, source, frame_inverse, coordinates, expanded, profile, v3
import json

COL = [U[:1] + w for w in product((1, -1), repeat=5) if w.count(-1) % 2]
BI = [COL.index(b) for b in B]
MARKS = BI + [COL.index(Z)]
FRAME = [2, 5, 7, 8, 9]

def transfer():
    rows = source()
    basis = [B[j] for j in FRAME] + [Z]
    inverse, d = frame_inverse(basis)
    coords = [coordinates(inverse, v) for v in COL]
    target = coordinates(inverse, U)
    raw = [{tuple(BI[j] for j in word): c for word, c in row.items()} for row in rows]
    images = expanded(raw, coords)
    # The raw images define one exact dyadic map on the entire balanced space.
    for i in range(10):
        c = coordinates(inverse, B[i])
        assert c[5] == 0
        assert all(d * images[i][j] == sum(c[k] * images[axis][j] for k, axis in enumerate(FRAME))
                   for j in range(len(WORDS)))
    Q = [[sum(w[-1] == j for w in row) for j in range(10)] + [0] for row in rows] + [[0]*11]
    entries = json.loads((HERE / "digit.json").read_text())
    digit = {tuple(w): s for *w, s in entries}
    assert len(digit) == len(entries) == 178
    assert all(abs(s) == 1 and w[-1] in MARKS for w, s in digit.items())
    first = expanded([digit], coords)[0]
    entries2 = json.loads((HERE / "digit2.json").read_text())
    digit2 = {tuple(w): s for *w, s in entries2}
    assert len(digit2) == len(entries2) == 310
    assert all(abs(s) == 1 and w[-1] in MARKS for w, s in digit2.items())
    second = expanded([digit2], coords)[0]
    # C = u^4 - T(u). The displayed integer word coefficients all use denominator 2 d^5.
    scale = 2 * d**5
    carry = Counter({w: -3 * d**5 * s for w, s in digit.items()})
    for w,s in digit2.items():
        carry[w] += 9 * scale * s
    for i, site in enumerate(WORDS):
        c = d * prod(target[j] for j in site) - sum(
            target[k] * images[j][i] for k, j in enumerate(FRAME))
        rest = 2 * c + 3 * d * first[i] - 18 * d * second[i]
        assert rest % 27 == 0
        if rest:
            word = tuple(COL.index(basis[j]) for j in site)
            carry[word] += rest
    assert scale > 0 and not scale & (scale - 1)
    D = Counter((v3(c), MARKS.index(w[-1])) for w, c in carry.items() if c)
    assert all(e >= 1 for e, _ in D)
    assert sum(v for (e, j), v in D.items() if e == 1) == 178
    return Q, D

def evaluate(terms, n, modulus=0):
    if n == 0:
        return [sum(c for _,c in terms)]
    groups = {}
    for w, c in terms:
        groups.setdefault(w[0], []).append((w[1:],c))
    images = [(COL[j], evaluate(xs,n-1,modulus)) for j,xs in groups.items()]
    width = 6**(n-1)
    out = []
    for k in range(6):
        row = [0]*width
        for v, ys in images:
            if v[k] == 1:
                row = [a+b for a,b in zip(row,ys)]
            else:
                row = [a-b for a,b in zip(row,ys)]
        out.extend((x % modulus for x in row) if modulus else row)
    return out

def starters():
    seeds = {}
    for obj in json.loads((HERE / "seeds.json").read_text()):
        n, den = obj["boards"], obj["den"]
        assert den > 0 and not den & (den-1)
        terms = [(tuple(w), c) for *w, c in obj["terms"]]
        assert len(set(w for w,c in terms)) == len(terms)
        assert evaluate(terms,n) == [den]*(6**n)
        seeds[n] = Counter((MARKS.index(w[-1]),v3(c)) for w,c in terms)
    extra = {}
    for n, name in [(5,"five184-0.txt"),(6,"six490.txt")]:
        terms = []
        for line in (HERE / name).read_text().splitlines():
            if not line or line.startswith("#"):
                continue
            vals = [profile(int(x)) for x in line.split()]
            assert len(vals) == n
            w = tuple(COL.index(tuple(v[0]*x for x in v)) for v in vals)
            terms.append((w,prod(v[0] for v in vals)))
        assert evaluate(terms,n,3) == [1]*(6**n)
        marginals = set()
        for axis in range(n):
            cnt = Counter(MARKS.index(w[axis]) for w,c in terms)
            marginals.add(tuple(cnt[j] for j in range(11)))
        extra[n] = sorted(marginals)
    return seeds, extra

if __name__ == "__main__":
    Q,D = transfer()
    print("Carry entries by valuation:", sorted(Counter({e:sum(v for (d,j),v in D.items() if d==e) for e,j in D}).items()))
    starters()
    print("All six starting formulas passed their matching-coordinate checks.")

