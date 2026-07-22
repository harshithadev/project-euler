"""
Project Euler Problem 125: Palindromic Sums
https://projecteuler.net/problem=125

Sum the distinct palindromes below 10^8 that are sums of at least two
consecutive positive squares.

Answer: 2906969179
"""
from math import isqrt


def palindromic_square_sum(limit: int) -> int:
    """Extend each consecutive-square interval until its sum reaches the
    limit, storing palindromes in a set to remove duplicate representations."""
    palindromes = set()
    max_start = isqrt(limit // 2) + 1
    for start in range(1, max_start):
        total = start * start
        for number in range(start + 1, isqrt(limit) + 1):
            total += number * number
            if total >= limit:
                break
            text = str(total)
            if text == text[::-1]:
                palindromes.add(total)
    return sum(palindromes)


if __name__ == "__main__":
    print(palindromic_square_sum(10 ** 8))
