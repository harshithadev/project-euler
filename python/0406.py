"""
Project Euler Problem 406: Guessing Game
https://projecteuler.net/problem=406

Find the stated sum of optimal worst-case costs, to eight decimal places.

Answer: 36813.12757207
"""

from functools import lru_cache
from math import sqrt
from sys import setrecursionlimit


setrecursionlimit(20_000)


def capacity(cost: float, lower_cost: float,
             higher_cost: float, cap: int) -> int:
    @lru_cache(None)
    def count(lower_answers: int, higher_answers: int) -> int:
        remaining = (
            cost - lower_answers * lower_cost
            - higher_answers * higher_cost
        )
        if remaining < 0:
            return 0
        return min(
            cap,
            1 + count(lower_answers + 1, higher_answers)
            + count(lower_answers, higher_answers + 1),
        )

    return count(0, 0)


def optimal_cost(size: int, lower_cost: float,
                 higher_cost: float) -> float:
    low, high = 0.0, 1.0
    while capacity(high, lower_cost, higher_cost, size) < size:
        high *= 2
    for _ in range(80):
        middle = (low + high) / 2
        if capacity(
            middle, lower_cost, higher_cost, size
        ) >= size:
            high = middle
        else:
            low = middle
    return high


def fibonacci_cost_sum(size: int, terms: int) -> float:
    fibonacci = [0, 1, 1]
    while len(fibonacci) <= terms:
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    return sum(
        optimal_cost(
            size, sqrt(index), sqrt(fibonacci[index])
        )
        for index in range(1, terms + 1)
    )


if __name__ == "__main__":
    assert abs(optimal_cost(5, 2, 3) - 5) < 1e-9
    assert abs(
        optimal_cost(500, sqrt(2), sqrt(3))
        - 13.22073197
    ) < 1e-6
    assert abs(optimal_cost(20000, 5, 7) - 82) < 1e-9
    assert abs(
        optimal_cost(2000000, sqrt(5), sqrt(7))
        - 49.63755955
    ) < 1e-6
    print(f"{fibonacci_cost_sum(10 ** 12, 30):.8f}")
