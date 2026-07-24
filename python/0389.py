"""
Project Euler Problem 389: Platonic Dice
https://projecteuler.net/problem=389

Find Var(I), rounded to four decimal places.

Answer: 2406376.3623
"""

from fractions import Fraction


def die_moments(sides: int) -> tuple[Fraction, Fraction]:
    return (
        Fraction(sides + 1, 2),
        Fraction(sides * sides - 1, 12),
    )


def platonic_variance() -> Fraction:
    mean, variance = die_moments(4)
    for sides in (6, 8, 12, 20):
        die_mean, die_variance = die_moments(sides)
        variance = (
            mean * die_variance
            + variance * die_mean * die_mean
        )
        mean *= die_mean
    return variance


def fixed_decimal(value: Fraction, places: int) -> str:
    scale = 10 ** places
    quotient, remainder = divmod(
        value.numerator * scale, value.denominator
    )
    if 2 * remainder >= value.denominator:
        quotient += 1
    return f"{quotient // scale}.{quotient % scale:0{places}d}"


if __name__ == "__main__":
    print(fixed_decimal(platonic_variance(), 4))
