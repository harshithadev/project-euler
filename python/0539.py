"""
Project Euler Problem 539: Odd Elimination
https://projecteuler.net/problem=539

Find S(10^18) modulo 987654321.

Answer: 426334056
"""

from functools import cache

MODULUS = 987654321


@cache
def last_remaining(n):
    return 1 if n == 1 else 2 * (1 + n // 2 - last_remaining(n // 2))


@cache
def elimination_sum(n):
    if n <= 1:
        return n
    quotient = n // 2
    if n & 1:
        return (
            1 + 2 * quotient * (quotient + 3) - 4 * elimination_sum(quotient)
        ) % MODULUS
    return (
        2 * quotient * quotient
        + 4 * quotient
        - 1
        - 4 * elimination_sum(quotient - 1)
        - 2 * last_remaining(quotient)
    ) % MODULUS


if __name__ == "__main__":
    assert last_remaining(9) == 6
    assert last_remaining(1000) == 510
    assert elimination_sum(1000) == 268271
    print(elimination_sum(10**18))
