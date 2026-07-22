"""
Project Euler Problem 171: Square Sum of the Digital Squares
https://projecteuler.net/problem=171

Find the last nine digits of the sum of qualifying n below 10^20.

Answer: 142989277
"""
from math import isqrt


def square_digit_sum_total(digits: int, modulus: int = 10 ** 9) -> int:
    """Track the count and numeric sum for every possible digit-square sum."""
    maximum = digits * 81
    counts = [0] * (maximum + 1)
    totals = [0] * (maximum + 1)
    counts[0] = 1

    for _ in range(digits):
        next_counts = [0] * (maximum + 1)
        next_totals = [0] * (maximum + 1)
        for square_sum, count in enumerate(counts):
            if count == 0:
                continue
            for digit in range(10):
                target = square_sum + digit * digit
                next_counts[target] += count
                next_totals[target] = (
                    next_totals[target]
                    + totals[square_sum] * 10
                    + count * digit
                ) % modulus
        counts, totals = next_counts, next_totals

    return sum(totals[root * root] for root in range(1, isqrt(maximum) + 1)) % modulus


if __name__ == "__main__":
    print(square_digit_sum_total(20))
