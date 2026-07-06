"""
Project Euler Problem 71: Ordered Fractions
https://projecteuler.net/problem=71

Find the numerator of the fraction immediately to the left of 3/7 in the
sorted set of reduced proper fractions with denominator <= 1,000,000.

Answer: 428570
"""


def left_neighbour_numerator(limit: int) -> int:
    """Stern-Brocot/mediant property: the closest fraction below 3/7 with
    bounded denominator is (3k-1)/(7k) for the largest 7k <= limit."""
    k = limit // 7
    return 3 * k - 1


if __name__ == "__main__":
    print(left_neighbour_numerator(1_000_000))
