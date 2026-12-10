"""Check the threshold endpoints by sending the four starting distributions forward."""
import json
from collections import Counter
from certificate import HERE, make, v3


TARGET = {2: 544, 3: 1204, 4: 1873, 5: 2551, 6: 3232, 7: 3913, 8: 4597}


def main():
    full, _ = make()
    edges = {label: Counter((word[-1], v3(c)) for word, c in row.items()) for label, row in full.items()}
    thresholds = {n + offset for n in TARGET.values() for offset in (-1, 0, 1, 2)}
    max_cost = max(TARGET) - 1
    candidates = {}
    for seed in json.loads((HERE / "seeds.json").read_text()):
        state = Counter((row[-2], v3(row[-1])) for row in seed["terms"])
        for n in range(seed["boards"], max(thresholds) + 1, 3):
            if n in thresholds:
                for t, begin in TARGET.items():
                    if begin-1 <= n <= begin+2:
                        count = sum(mult for (_, cost), mult in state.items() if cost < t)
                        key = (n,t)
                        candidates[key] = min(candidates.get(key, count), count)
            following = Counter()
            for (label,cost), ways in state.items():
                for (child,extra), mult in edges[label].items():
                    if cost + extra <= max_cost:
                        following[child,cost+extra] += ways * mult
            state = following
    for t, begin in TARGET.items():
        for n in range(begin-1, begin+3):
            passed = candidates[n,t] * 3**(n-10) < 41046 * 8**(n-10)
            assert passed == (n >= begin), (n,t)
        print(f"Forward count checked both sides of {begin} at modulus {3**t}.")


if __name__ == "__main__":
    main()
