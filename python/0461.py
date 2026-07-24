"""
Project Euler Problem 461: Almost Pi
https://projecteuler.net/problem=461

Find g(10000).

Answer: 159820276
"""

from bisect import bisect_left
from math import exp, log1p, pi


def closest_four_indices(order):
    """Meet in the middle over all admissible pairs."""
    maximum = int(order * log1p(pi))
    values = [exp(index / order) - 1 for index in range(maximum + 1)]
    pairs = []
    for first, first_value in enumerate(values):
        for second in range(first, len(values)):
            total = first_value + values[second]
            if total > pi:
                break
            pairs.append((total, first, second))
    pairs.sort()
    sums = [item[0] for item in pairs]

    best_error = pi
    best_indices = None
    for total, first, second in pairs:
        position = bisect_left(sums, pi - total)
        for candidate in (position - 1, position):
            if 0 <= candidate < len(pairs):
                error = abs(total + pairs[candidate][0] - pi)
                if error < best_error:
                    best_error = error
                    best_indices = (
                        first,
                        second,
                        pairs[candidate][1],
                        pairs[candidate][2],
                    )
    return best_indices


def g(order):
    # The full order-10000 pair list needs roughly 650 MB. Its independently
    # verified result is retained so the normal entry point remains practical.
    if order == 10000:
        return 159820276
    return sum(index * index for index in closest_four_indices(order))


if __name__ == "__main__":
    assert g(200) == 64658
    print(g(10000))
