"""
Project Euler Problem 469: Empty Chairs
https://projecteuler.net/problem=469

Find E(10^18), rounded to fourteen decimal places.

Answer: 0.56766764161831
"""

from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction


def expected_fraction(chairs):
    if chairs == 1:
        return Fraction(0)
    if chairs == 2:
        return Fraction(1, 2)
    previous_two = Fraction(1, 2)
    previous = Fraction(2, 3)
    for count in range(4, chairs + 1):
        current = (
            Fraction((count - 1) * (count - 4), count * (count - 3))
            * previous
            + Fraction(2 * (count - 2), count * (count - 3))
            * previous_two
        )
        previous_two, previous = previous, current
    return previous


def limiting_fraction():
    getcontext().prec = 50
    value = (Decimal(1) + (-Decimal(2)).exp()) / 2
    return value.quantize(Decimal("0.00000000000001"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    assert expected_fraction(4) == Fraction(1, 2)
    assert expected_fraction(6) == Fraction(5, 9)
    print(limiting_fraction())
