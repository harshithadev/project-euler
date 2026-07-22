"""
Project Euler Problem 118: Pandigital Prime Sets
https://projecteuler.net/problem=118

Count sets of primes that collectively use each digit 1 through 9 exactly
once.

Answer: 44680
"""
from functools import lru_cache
from itertools import permutations

from sympy import isprime


def pandigital_prime_set_count() -> int:
    """Count prime permutations for every digit mask, then recursively
    partition masks while forcing each step to contain the lowest unused bit."""
    prime_counts = [0] * (1 << 9)
    for mask in range(1, 1 << 9):
        digits = [index + 1 for index in range(9) if mask & (1 << index)]
        if len(digits) > 1 and sum(digits) % 3 == 0:
            continue
        for ordering in permutations(digits):
            if len(ordering) > 1 and ordering[-1] not in (1, 3, 7, 9):
                continue
            number = 0
            for digit in ordering:
                number = 10 * number + digit
            prime_counts[mask] += isprime(number)

    @lru_cache(maxsize=None)
    def partitions(remaining: int) -> int:
        if remaining == 0:
            return 1
        lowest = remaining & -remaining
        total = 0
        subset = remaining
        while subset:
            if subset & lowest and prime_counts[subset]:
                total += prime_counts[subset] * partitions(remaining ^ subset)
            subset = (subset - 1) & remaining
        return total

    return partitions((1 << 9) - 1)


if __name__ == "__main__":
    print(pandigital_prime_set_count())
