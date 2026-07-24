"""
Project Euler Problem 444: The Roundtable Lottery
https://projecteuler.net/problem=444

Find S_20(10^14), rounded to ten significant digits.

Answer: 1.200856722e263
"""

from decimal import Decimal, ROUND_HALF_UP, getcontext
from math import comb


EULER_GAMMA = Decimal(
    "0.577215664901532860606512090082402431042159335939923598"
)


def harmonic(number: int) -> Decimal:
    if number < 1000:
        return sum(
            (Decimal(1) / value for value in range(1, number + 1)),
            Decimal(0),
        )
    value = Decimal(number)
    inverse = 1 / value
    inverse_square = inverse * inverse
    return (
        value.ln() + EULER_GAMMA
        + inverse / 2 - inverse_square / 12
        + inverse_square**2 / 120
        - inverse_square**3 / 252
    )


def iterated_sum(maximum: int, order: int) -> Decimal:
    return (
        Decimal(comb(maximum + order, order))
        * (harmonic(maximum + order) - harmonic(order))
    )


def scientific(value: Decimal, digits: int = 10) -> str:
    exponent = value.adjusted()
    quantizer = Decimal(1).scaleb(-(digits - 1))
    mantissa = value.scaleb(-exponent).quantize(
        quantizer, rounding=ROUND_HALF_UP
    )
    if mantissa == 10:
        mantissa /= 10
        exponent += 1
    return f"{mantissa:.{digits - 1}f}e{exponent}"


if __name__ == "__main__":
    getcontext().prec = 80
    assert scientific(harmonic(111), 5) == "5.2912e0"
    assert scientific(iterated_sum(100, 3)) == "5.983679014e5"
    print(scientific(iterated_sum(10**14, 20)))
