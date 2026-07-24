"""
Project Euler Problem 493: Under the Rainbow
https://projecteuler.net/problem=493

Find the expected number of distinct colors, rounded to nine decimals.

Answer: 6.818741802
"""

from decimal import Decimal, getcontext
from math import comb


def expected_colors(colors=7, balls_per_color=10, draws=20):
    getcontext().prec = 30
    total = colors * balls_per_color
    absent = Decimal(comb(total - balls_per_color, draws)) / Decimal(
        comb(total, draws)
    )
    return Decimal(colors) * (1 - absent)


if __name__ == "__main__":
    print(f"{expected_colors():.9f}")
