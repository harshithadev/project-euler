"""
Project Euler Problem 80: Square Root Digital Expansion
https://projecteuler.net/problem=80

For the first 100 natural numbers with irrational square roots, sum the
digit totals of the first 100 decimal digits of each root.

Answer: 40886
"""
from math import isqrt


def sqrt_digit_total(limit: int, digits: int) -> int:
    total = 0
    for n in range(1, limit + 1):
        if isqrt(n) ** 2 == n:
            continue
        # first `digits` digits of sqrt(n) = digits of isqrt(n * 10^(2*(digits-1)))
        root = isqrt(n * 10 ** (2 * (digits - 1)))
        total += sum(map(int, str(root)[:digits]))
    return total


if __name__ == "__main__":
    print(sqrt_digit_total(100, 100))
