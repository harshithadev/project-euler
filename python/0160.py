"""
Project Euler Problem 160: Factorial Trailing Digits
https://projecteuler.net/problem=160

Find the last five nonzero digits of 1,000,000,000,000 factorial.

Answer: 16576
"""
from functools import lru_cache


def prime_valuation_factorial(number: int, prime: int) -> int:
    total = 0
    while number:
        number //= prime
        total += number
    return total


def last_nonzero_digits(number: int, digits: int = 5) -> int:
    """Remove matching factors of 2 and 5, then work modulo 10**digits."""
    modulus = 10 ** digits
    prefix = [1] * modulus
    for value in range(1, modulus):
        prefix[value] = prefix[value - 1]
        if value % 2 and value % 5:
            prefix[value] = prefix[value] * value % modulus
    block_product = prefix[-1]

    def coprime_product(limit: int) -> int:
        return pow(block_product, limit // modulus, modulus) * prefix[limit % modulus] % modulus

    @lru_cache(maxsize=None)
    def unit_product(limit: int) -> int:
        if limit == 0:
            return 1
        # Inclusion-exclusion over multiples of 2 and 5 strips every such
        # factor while retaining the remaining unit part of each integer.
        return (
            coprime_product(limit)
            * unit_product(limit // 2)
            * unit_product(limit // 5)
            * pow(unit_product(limit // 10), -1, modulus)
            % modulus
        )

    excess_twos = (
        prime_valuation_factorial(number, 2)
        - prime_valuation_factorial(number, 5)
    )
    return unit_product(number) * pow(2, excess_twos, modulus) % modulus


if __name__ == "__main__":
    print(last_nonzero_digits(10 ** 12))
