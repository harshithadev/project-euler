"""
Project Euler Problem 471: Triangle Inscribed in Ellipse
https://projecteuler.net/problem=471

Find G(10^11), in scientific notation rounded to ten significant digits.

Answer: 1.895093981e31
"""

from decimal import Decimal, ROUND_HALF_UP, getcontext
from fractions import Fraction


getcontext().prec = 70
GAMMA = Decimal(
    "0.577215664901532860606512090082402431042159335939923598805767"
)


def harmonic(number):
    if number < 200_000:
        return sum((Decimal(1) / value for value in range(1, number + 1)), Decimal(0))
    value = Decimal(number)
    inverse = 1 / value
    inverse_squared = inverse * inverse
    return (
        value.ln()
        + GAMMA
        + inverse / 2
        - inverse_squared / 12
        + inverse_squared**2 / 120
        - inverse_squared**3 / 252
        + inverse_squared**4 / 240
        - inverse_squared**5 / 132
    )


def harmonic_sums(number):
    h = harmonic(number)
    decimal = Decimal(number)
    sum_zero = (decimal + 1) * h - decimal
    sum_one = Decimal(number * (number + 1)) / 2 * h - Decimal(
        number * (number - 1)
    ) / 4
    sum_two = Decimal(number * (number + 1) * (2 * number + 1)) / 6 * h
    sum_two -= Decimal(number * (4 * number**2 - 3 * number - 1)) / 36
    return sum_zero, sum_one, sum_two


def triangle_sum(limit):
    even = limit // 2
    odd = (limit - 1) // 2
    triangular = lambda n: n * (n + 1) // 2
    squares = lambda n: n * (n + 1) * (2 * n + 1) // 6
    polynomial = (
        3 * (squares(even) - triangular(even))
        + 3 * squares(odd)
        + 2 * triangular(odd)
    )

    zero, one, two = harmonic_sums(limit - 1)
    first = two + 2 * one + zero - 4
    if limit % 2:
        zero, one, two = harmonic_sums(odd)
        second = 8 * two + 4 * one + zero - 4
    else:
        zero, one, two = harmonic_sums(even - 1)
        second = (
            8 * two
            + 4 * one
            + zero
            - 4
            + Decimal(4 * even * even) * harmonic(even)
        )
    return Decimal(polynomial) - first + second


def scientific(value):
    exponent = value.adjusted()
    mantissa = value.scaleb(-exponent).quantize(
        Decimal("1.000000000"), rounding=ROUND_HALF_UP
    )
    return f"{mantissa}e{exponent}"


def brute_sum(limit):
    return sum(
        (
            Fraction(b * (a - 2 * b), a - b)
            for a in range(3, limit + 1)
            for b in range(1, (a - 1) // 2 + 1)
        ),
        Fraction(0),
    )


if __name__ == "__main__":
    assert brute_sum(10) == Fraction(1483, 72)
    assert f"{float(brute_sum(100)):.5f}" == "19223.60980"
    print(scientific(triangle_sum(10**11)))
