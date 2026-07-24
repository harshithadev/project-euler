"""
Project Euler Problem 512: Sums of Totients of Powers
https://projecteuler.net/problem=512

Find g(5*10^8).

Answer: 50660591862310323
"""

from functools import cache


def odd_part_sum(limit):
    total = 0
    while limit:
        odd = (limit + 1) // 2
        total += odd * odd
        limit //= 2
    return total


@cache
def odd_totient_sum(limit):
    total = odd_part_sum(limit)
    lower = 2
    while lower <= limit:
        quotient = limit // lower
        upper = limit // quotient
        total -= (upper - lower + 1) * odd_totient_sum(quotient)
        lower = upper + 1
    return total


if __name__ == "__main__":
    assert odd_totient_sum(10) == 19
    print(odd_totient_sum(500_000_000))
