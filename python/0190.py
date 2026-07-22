"""
Project Euler Problem 190: Maximising a Weighted Product
https://projecteuler.net/problem=190

Sum floor(P_m) for 2 <= m <= 15.

Answer: 371048281
"""
from fractions import Fraction


def maximum_product_floor(terms: int) -> int:
    """Lagrange multipliers give x_i = 2i/(m+1)."""
    product = Fraction(1)
    for index in range(1, terms + 1):
        product *= Fraction(2 * index, terms + 1) ** index
    return product.numerator // product.denominator


if __name__ == "__main__":
    print(sum(maximum_product_floor(terms) for terms in range(2, 16)))
