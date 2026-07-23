"""
Project Euler Problem 294: Sum of Digits - Experience #23
https://projecteuler.net/problem=294

Count multiples of 23 below 10^(11^12) with digit sum 23, modulo 10^9.

Answer: 789184709
"""
from math import comb


DIVISOR = 23
MAXIMUM_SUM = 23
DEGREES = 24
PERIOD = 22
MODULUS = 1_000_000_000


def _one():
    polynomial = [0] * (DEGREES * DIVISOR)
    polynomial[0] = 1
    return polynomial


def _multiply(left, right, modulus):
    product = [0] * (DEGREES * DIVISOR)
    for left_degree in range(DEGREES):
        for right_degree in range(DEGREES - left_degree):
            destination = (left_degree + right_degree) * DIVISOR
            for left_remainder in range(DIVISOR):
                left_value = left[left_degree * DIVISOR + left_remainder]
                if not left_value:
                    continue
                for right_remainder in range(DIVISOR):
                    right_value = right[right_degree * DIVISOR
                                        + right_remainder]
                    if right_value:
                        index = destination + (
                            left_remainder + right_remainder
                        ) % DIVISOR
                        product[index] += left_value * right_value
                        if modulus:
                            product[index] %= modulus
    return product


def _position_polynomial(weight: int):
    polynomial = [0] * (DEGREES * DIVISOR)
    for digit in range(1, 10):
        polynomial[digit * DIVISOR + digit * weight % DIVISOR] = 1
    return polynomial


def _repeated_positions(weight: int, count: int, modulus):
    # Each position contributes (1+H).  Since H has no constant term and the
    # digit-sum degree is truncated at 23, only H^0 through H^23 matter.
    h = _position_polynomial(weight)
    powers = [_one(), h]
    for _ in range(2, DEGREES):
        powers.append(_multiply(powers[-1], h, modulus))
    result = [0] * (DEGREES * DIVISOR)
    for exponent in range(DEGREES):
        coefficient = comb(count, exponent)
        if modulus:
            coefficient %= modulus
        for index, value in enumerate(powers[exponent]):
            if value:
                result[index] += coefficient * value
                if modulus:
                    result[index] %= modulus
    return result


def digit_sum_multiple_count(digits: int, modulus=None) -> int:
    quotient, remainder = divmod(digits, PERIOD)
    result = _one()
    for position_class in range(PERIOD):
        count = quotient + (position_class < remainder)
        polynomial = _repeated_positions(
            pow(10, position_class, DIVISOR), count, modulus,
        )
        result = _multiply(result, polynomial, modulus)
    return result[MAXIMUM_SUM * DIVISOR]


if __name__ == "__main__":
    print(digit_sum_multiple_count(11 ** 12, MODULUS))
