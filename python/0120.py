"""
Project Euler Problem 120: Square Remainders
https://projecteuler.net/problem=120

Sum the maximum remainders of (a-1)^n + (a+1)^n modulo a^2 for every a
from 3 through 1000.

Answer: 333082500
"""


def maximum_remainder_sum(limit: int) -> int:
    """For odd n the binomial expansion reduces modulo a^2 to 2an; the
    largest attainable residue is 2a*floor((a-1)/2)."""
    return sum(2 * a * ((a - 1) // 2) for a in range(3, limit + 1))


if __name__ == "__main__":
    print(maximum_remainder_sum(1000))
