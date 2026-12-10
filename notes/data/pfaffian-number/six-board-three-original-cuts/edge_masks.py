"""Check the six-board signed-mask certificates with exact integer arithmetic."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MATCHINGS = list(permutations(range(3)))

def matching_vector(mask):
    values = []
    for p in MATCHINGS:
        inversions = sum(p[i] > p[j] for i, j in combinations(range(3), 2))
        negatives = sum((mask >> (3*i + p[i])) & 1 for i in range(3))
        values.append(1 if (inversions + negatives) % 2 == 0 else -1)
    return tuple(values)

def expand(vectors):
    result = [1]
    for vector in vectors:
        result = [a*b for a in result for b in vector]
    return result

def check(path):
    terms = [[int(v) for v in line.split()] for line in path.read_text().splitlines()
             if line.strip() and not line.startswith("#")]
    assert len(terms) == 460
    totals = [0] * 46656
    sites = []
    for masks in terms:
        assert len(masks) == 6 and all(0 <= m < 512 for m in masks)
        vectors = [matching_vector(m) for m in masks]
        sites.append(tuple(tuple(v[0]*x for x in v) for v in vectors))
        values = expand(vectors)
        totals = [a + b for a, b in zip(totals, values, strict=True)]
    assert len(set(sites)) == 460
    assert all(v % 3 == 1 for v in totals)
    for j in range(6):
        population = Counter(w[j] for w in sites)
        assert len(population) == 10 and set(population.values()) == {46}
        assert all(sum(v) == 0 for v in population)
    histogram = Counter(abs(v) for v in totals)
    expected = (460,3) if "-1.txt" in path.name else (268,0)
    assert (max(histogram),histogram[460]) == expected
    print(f"{path.name}: largest absolute integer coefficient {max(histogram)}, magnitude-460 entries {histogram[460]}.")
    print(f"{path.name}: 460 distinct sites; 46,656 coefficients equal one modulo 3; all six axes have ten labels of size 46.")

def cuts():
    signs = {tuple(v[0]*s for s in v) for v in map(matching_vector, range(512))}
    assert len(signs) == 16
    counts = Counter()
    for v in signs:
        survivors = sum(sum(v) - 2*(v[i]+v[j]) != 0 for i,j in combinations(range(6),2))
        counts[(abs(sum(v)), survivors)] += 1
    assert counts == {(0,6): 10, (4,5): 6}
    assert 15*184 == 6*460
    print("The fifteen integral cuts retain each balanced label six times and each singleton label five times.")
    print("The published five-board lower bound of 184 gives 15*184/6 = 460.")

if __name__ == "__main__":
    for witness in ["six460-triangle-1.txt", "six460-triangle-45.txt"]:
        check(ROOT/witness)
    cuts()
