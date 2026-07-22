"""
Project Euler Problem 183: Maximum Product of Parts
https://projecteuler.net/problem=183

Sum D(N) for 5 <= N <= 10000.

Answer: 48861552
"""
from math import e, gcd, log


def maximizing_parts(number: int) -> int:
    """Choose the better integer on either side of the continuous optimum N/e."""
    lower = int(number / e)
    return max((lower, lower + 1), key=lambda parts: parts * (log(number) - log(parts)))


def has_terminating_maximum(number: int) -> bool:
    denominator = maximizing_parts(number) // gcd(number, maximizing_parts(number))
    while denominator % 2 == 0:
        denominator //= 2
    while denominator % 5 == 0:
        denominator //= 5
    return denominator == 1


def signed_maximum_sum(first: int, last: int) -> int:
    return sum(
        -number if has_terminating_maximum(number) else number
        for number in range(first, last + 1)
    )


if __name__ == "__main__":
    print(signed_maximum_sum(5, 10_000))
