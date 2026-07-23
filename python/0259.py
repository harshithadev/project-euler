"""
Project Euler Problem 259: Reachable Numbers
https://projecteuler.net/problem=259

Sum every positive integer reachable by applying binary arithmetic operations
and concatenation to the digits 1 through 9 in order.

Answer: 20101196798
"""
from functools import cache
from math import gcd


Rational = tuple[int, int]


def reduced(numerator: int, denominator: int) -> Rational:
    if denominator < 0:
        numerator, denominator = -numerator, -denominator
    common = gcd(abs(numerator), denominator)
    return numerator // common, denominator // common


@cache
def expression_values(digits: str) -> frozenset[Rational]:
    values = {(int(digits), 1)}
    for split in range(1, len(digits)):
        for left_numerator, left_denominator in expression_values(digits[:split]):
            for right_numerator, right_denominator in expression_values(digits[split:]):
                common_denominator = left_denominator * right_denominator
                values.add(
                    reduced(
                        left_numerator * right_denominator
                        + right_numerator * left_denominator,
                        common_denominator,
                    )
                )
                values.add(
                    reduced(
                        left_numerator * right_denominator
                        - right_numerator * left_denominator,
                        common_denominator,
                    )
                )
                values.add(
                    reduced(
                        left_numerator * right_numerator, common_denominator
                    )
                )
                if right_numerator:
                    values.add(
                        reduced(
                            left_numerator * right_denominator,
                            left_denominator * right_numerator,
                        )
                    )
    return frozenset(values)


def reachable_integer_sum(digits: str = "123456789") -> int:
    return sum(
        numerator
        for numerator, denominator in expression_values(digits)
        if denominator == 1 and numerator > 0
    )


if __name__ == "__main__":
    print(reachable_integer_sum())
