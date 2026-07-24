"""
Project Euler Problem 558: Irrational Base
https://projecteuler.net/problem=558

Find the sum of l(n^2), 1 <= n <= 5000000.

Answer: 226754889
"""

from bisect import bisect_right
from decimal import Decimal, ROUND_FLOOR, localcontext

SCALE = 10**90
MINIMUM_EXPONENT = -200
MAXIMUM_EXPONENT = 128


def scaled_powers():
    with localcontext() as context:
        context.prec = 150
        root = Decimal(3) / 2
        for _ in range(24):
            root -= (root**3 - root**2 - 1) / (3 * root**2 - 2 * root)
        values = {0: Decimal(1), 1: root, 2: root * root}
        for exponent in range(2, MAXIMUM_EXPONENT):
            values[exponent + 1] = values[exponent] + values[exponent - 2]
        for offset in range(1, -MINIMUM_EXPONENT + 1):
            values[-offset] = values[-offset + 3] - values[-offset + 2]
        scale = Decimal(SCALE)
        return [
            int(
                (values[exponent] * scale).to_integral_value(
                    rounding=ROUND_FLOOR
                )
            )
            for exponent in range(MINIMUM_EXPONENT, MAXIMUM_EXPONENT + 1)
        ]


def representation_length(n, powers):
    remaining = n * SCALE
    position = bisect_right(powers, remaining) - 1
    remaining -= powers[position]
    terms, position = 1, position - 3
    while position >= 0:
        while position >= 0 and powers[position] > remaining:
            position -= 1
        if position < 0:
            break
        remaining -= powers[position]
        terms += 1
        position -= 3
    return terms


def irrational_base_sum(limit, powers=None):
    if powers is None:
        powers = scaled_powers()
    lead = -MINIMUM_EXPONENT
    square, increment, total = 0, SCALE, 0
    for _ in range(limit):
        square += increment
        increment += 2 * SCALE
        while lead + 1 < len(powers) and powers[lead + 1] <= square:
            lead += 1
        remaining = square - powers[lead]
        terms, position = 1, lead - 3
        while position >= 0:
            while position >= 0 and powers[position] > remaining:
                position -= 1
            if position < 0:
                break
            remaining -= powers[position]
            terms += 1
            position -= 3
        total += terms
    return total


if __name__ == "__main__":
    powers = scaled_powers()
    assert representation_length(3, powers) == 4
    assert representation_length(4, powers) == 4
    assert representation_length(10, powers) == 3
    assert irrational_base_sum(10, powers) == 61
    assert irrational_base_sum(1000, powers) == 19403
    print(irrational_base_sum(5_000_000, powers))
