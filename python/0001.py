"""
Project Euler Problem 1: Multiples of 3 or 5
https://projecteuler.net/problem=1

Sum all natural numbers below 1000 that are multiples of 3 or 5.

Answer: 233168
"""


def multiples_sum(limit: int) -> int:
    """Sum of multiples of 3 or 5 below `limit`, via inclusion-exclusion on
    triangular-number sums (O(1) instead of iterating every number)."""

    def sum_of_multiples(n: int) -> int:
        k = (limit - 1) // n
        return n * k * (k + 1) // 2

    return sum_of_multiples(3) + sum_of_multiples(5) - sum_of_multiples(15)


if __name__ == "__main__":
    print(multiples_sum(1000))
