"""Certify finite board thresholds with sparse integer matrix multiplication."""
from certificate import make, profile
from estimates import starters


def thresholds(max_precision=8):
    scheme = profile(make()[0])
    starts = starters(check=True)
    transitions = [
        [(child, cost, count) for child, column in enumerate(row) for cost, count in column.items()]
        for row in scheme
    ]
    # values[t][i] counts continuations from label i at precision t.
    values = [[0] * 11] + [[1] * 11 for _ in range(max_precision)]
    contraction = [None] * (max_precision + 1)
    last_failure = [9] * (max_precision + 1)
    result = {}
    # For n >= 10, a real formula needs at least 41046 (8/3)^(n-10) terms.
    # The four starters have overlapping ranges in one residue. Use the
    # smaller path count for that residue, before comparing all three.
    previous_four = [None] * (max_precision + 1)
    left_scale, right_scale = 1, 41046
    for k in range(5000):
        next_values = [[0] * 11] + [
            [sum(mult * values[t - cost][j] for j, cost, mult in row if cost < t)
             for row in transitions] for t in range(1, max_precision + 1)
        ]
        for t in range(1, max_precision + 1):
            if t in result:
                continue
            if contraction[t] is None and all(
                27 * new <= 512 * old
                for p in range(1, t + 1) for new, old in zip(next_values[p], values[p])
            ):
                contraction[t] = k
            counts = {
                n: sum(mult * values[t-cost][j] for (j, cost), mult in start.items() if cost < t)
                for n, start in starts.items()
            }
            if previous_four[t] is not None:
                counts[1] = min(counts[1], previous_four[t])
            previous_four[t] = counts[4]
            if k < 3:
                continue
            for offset in range(3):
                n = 3*k + 1 + offset
                if counts[offset + 1] * left_scale * 3**offset >= right_scale * 8**offset:
                    last_failure[t] = n
            if contraction[t] is not None and k >= contraction[t] + 1 and last_failure[t] < 3*k+1:
                result[t] = (last_failure[t] + 1, contraction[t], k)
        if len(result) == max_precision:
            return result
        values = next_values
        if k >= 3:
            left_scale *= 27
            right_scale *= 512
    raise RuntimeError("Iteration bound exceeded")


if __name__ == "__main__":
    for t, (threshold, step, final) in sorted(thresholds().items()):
        print(f"Modulus {3**t}: every board count from {threshold}; contraction step {step}; checked through step {final}.")
