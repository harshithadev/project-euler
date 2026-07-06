"""
Project Euler Problem 33: Digit Cancelling Fractions
https://projecteuler.net/problem=33

There are exactly four non-trivial two-digit fractions where naively
"cancelling" a shared digit gives the correct value. Find the denominator
of their product in lowest terms.

Answer: 100
"""
from fractions import Fraction


def cancelling_fractions_denominator() -> int:
    product = Fraction(1)
    for numerator in range(10, 100):
        for denominator in range(numerator + 1, 100):
            n1, n0 = divmod(numerator, 10)
            d1, d0 = divmod(denominator, 10)
            # shared digit must be non-zero to be non-trivial
            if n0 == d1 and d0 and Fraction(n1, d0) == Fraction(numerator, denominator):
                product *= Fraction(numerator, denominator)
            elif n1 == d0 and n1 and d1 and Fraction(n0, d1) == Fraction(numerator, denominator):
                product *= Fraction(numerator, denominator)
    return product.denominator


if __name__ == "__main__":
    print(cancelling_fractions_denominator())
