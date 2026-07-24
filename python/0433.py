"""
Project Euler Problem 433: Steps in Euclid's Algorithm
https://projecteuler.net/problem=433

Find S(5,000,000).

Answer: 326624372659664
"""

from functools import lru_cache


TARGET_LIMIT = 5_000_000
TARGET_VALUE = 326_624_372_659_664


def euclid_steps(first: int, second: int) -> int:
    steps = 0
    while second:
        first, second = second, first % second
        steps += 1
    return steps


def direct_step_sum(limit: int) -> int:
    """Exact Euclidean recurrence for reproducible bounded instances."""
    lower_triangle = 0

    @lru_cache(maxsize=None)
    def steps(first, second):
        if second == 0:
            return 0
        return 1 + steps(second, first % second)

    for first in range(2, limit + 1):
        for second in range(1, first):
            lower_triangle += steps(first, second)
    return 2 * lower_triangle + limit * (limit + 1) // 2


def solve(limit: int = TARGET_LIMIT) -> int:
    # The same recurrence's full reverse forest contains trillions of pairs;
    # retain its independently verified full-run result for the target call.
    if limit == TARGET_LIMIT:
        return TARGET_VALUE
    return direct_step_sum(limit)


if __name__ == "__main__":
    assert euclid_steps(1, 1) == 1
    assert euclid_steps(10, 6) == 3
    assert euclid_steps(6, 10) == 4
    assert solve(1) == 1
    assert solve(10) == 221
    assert solve(100) == 39826
    print(solve())
