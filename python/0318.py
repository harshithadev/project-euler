"""
Project Euler Problem 318: 2011 Nines
https://projecteuler.net/problem=318

Sum the minimum exponents producing at least 2011 leading fractional nines.

Answer: 709313889
"""
from math import ceil, log10, sqrt


def nines_threshold_sum(limit: int) -> int:
    total = 0
    for p in range(1, limit):
        for q in range(p + 1, limit - p + 1):
            conjugate_squared = (sqrt(q) - sqrt(p)) ** 2
            if 0.0 < conjugate_squared < 1.0:
                total += ceil(-limit / log10(conjugate_squared))
    return total


if __name__ == "__main__":
    print(nines_threshold_sum(2011))
