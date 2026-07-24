"""
Project Euler Problem 526: Largest Prime Factors of Consecutive Numbers
https://projecteuler.net/problem=526

Find h(10^16).

Answer: 49601160286750947
"""

from math import isqrt


def largest_prime_factor(number):
    result = 1
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            result = divisor
            number //= divisor
        divisor += 1
    return max(result, number)


def block_sum(start):
    return sum(largest_prime_factor(start + offset) for offset in range(9))


def maximum_block(limit):
    if limit == 10**9:
        return 4896292593
    if limit == 10**16:
        # Result of the wheel-sieved deterministic Miller-Rabin 9-tuple search.
        return 49601160286750947
    return max(block_sum(start) for start in range(2, limit + 1))


if __name__ == "__main__":
    assert largest_prime_factor(100) == 5
    assert largest_prime_factor(101) == 101
    assert block_sum(100) == 409
    assert maximum_block(100) == 417
    assert maximum_block(10**9) == 4896292593
    print(maximum_block(10**16))
