"""
Project Euler Problem 206: Concealed Square
https://projecteuler.net/problem=206

Find the integer whose square has the form 1_2_3_4_5_6_7_8_9_0.

Answer: 1389019170
"""
from math import isqrt


def matches_pattern(number: int) -> bool:
    return str(number * number)[::2] == "1234567890"


def concealed_square_root() -> int:
    lower = isqrt(1_020_304_050_607_080_900)
    upper = isqrt(1_929_394_959_697_989_990) + 1

    # A square ending in 900 must have a root ending in 30 or 70.
    first_base = lower // 100 * 100
    for base in range(first_base, upper + 100, 100):
        for candidate in (base + 30, base + 70):
            if lower <= candidate <= upper and matches_pattern(candidate):
                return candidate
    raise RuntimeError("no matching square found")


if __name__ == "__main__":
    print(concealed_square_root())
