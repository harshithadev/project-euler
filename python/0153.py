"""
Project Euler Problem 153: Investigating Gaussian Integers
https://projecteuler.net/problem=153

Sum Gaussian-integer divisors with positive real part over all rational
integers from 1 through 10^8.

Answer: 17971254122360635
"""
from functools import lru_cache
from math import gcd, isqrt


def gaussian_divisor_sum(limit: int) -> int:
    """Separate rational divisors from primitive coprime Gaussian directions.
    Group all scaled copies with the cached sum of k*floor(N/k)."""
    @lru_cache(maxsize=None)
    def weighted_divisor_sum(number: int) -> int:
        total = 0
        start = 1
        while start <= number:
            quotient = number // start
            end = number // quotient
            total += quotient * (start + end) * (end - start + 1) // 2
            start = end + 1
        return total

    total = weighted_divisor_sum(limit)
    for real in range(1, isqrt(limit // 2) + 1):
        for imaginary in range(real, isqrt(limit - real * real) + 1):
            if gcd(real, imaginary) != 1:
                continue
            norm = real * real + imaginary * imaginary
            direction_weight = 2 * real if real == imaginary else 2 * (real + imaginary)
            total += direction_weight * weighted_divisor_sum(limit // norm)
    return total


if __name__ == "__main__":
    print(gaussian_divisor_sum(10 ** 8))
