"""
Project Euler Problem 568: Reciprocal Games II
https://projecteuler.net/problem=568

Find the first seven significant digits of D(123456789).

Answer: 4228020
"""

from decimal import Decimal, ROUND_FLOOR, localcontext

EULER_GAMMA = Decimal(
    "0.577215664901532860606512090082402431042159335939923598805767"
)


def harmonic_decimal(n):
    value = Decimal(n)
    inverse = 1 / value
    squared = inverse * inverse
    return (
        value.ln()
        + EULER_GAMMA
        + inverse / 2
        - squared / 12
        + squared**2 / 120
        - squared**3 / 252
        + squared**4 / 240
    )


def significant_difference(n, digits=7):
    with localcontext() as context:
        context.prec = 120
        logarithm = harmonic_decimal(n).log10() - Decimal(n) * Decimal(2).log10()
        exponent = logarithm.to_integral_value(rounding=ROUND_FLOOR)
        mantissa = ((logarithm - exponent) * Decimal(10).ln()).exp()
        return int(
            (mantissa * Decimal(10) ** (digits - 1)).to_integral_value(
                rounding=ROUND_FLOOR
            )
        )


if __name__ == "__main__":
    print(significant_difference(123456789))
