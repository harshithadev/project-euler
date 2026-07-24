"""
Project Euler Problem 422: Sequence of Points on a Hyperbola
https://projecteuler.net/problem=422

Find the requested coordinate sum for P_(11^14).

Answer: 92060460
"""

from fractions import Fraction


MODULUS = 1_000_000_007


def fibonacci_pair(index: int, modulus: int) -> tuple[int, int]:
    if index == 0:
        return 0, 1
    current, following = fibonacci_pair(index // 2, modulus)
    doubled = (
        current * (2 * following - current) % modulus
    )
    odd = (
        current * current + following * following
    ) % modulus
    return (
        (odd, (doubled + odd) % modulus)
        if index % 2 else (doubled, odd)
    )


def exact_point(index: int) -> tuple[Fraction, Fraction]:
    previous = Fraction(4)
    current = Fraction(-3, 2)
    if index == 1:
        parameter = previous
    elif index == 2:
        parameter = current
    else:
        for _ in range(3, index + 1):
            previous, current = (
                current, previous / current
            )
        parameter = current
    return (
        3 * parameter + 4 / parameter,
        4 * parameter - 3 / parameter,
    )


def coordinate_sum(index: int) -> int:
    exponent_modulus = MODULUS - 1
    fibonacci_n, fibonacci_next = fibonacci_pair(
        index, exponent_modulus
    )
    fibonacci_previous = (
        fibonacci_next - fibonacci_n
    ) % exponent_modulus
    fibonacci_two_back = (
        fibonacci_n - fibonacci_previous
    ) % exponent_modulus
    sign = (
        -1 if fibonacci_pair(index - 1, 2)[0] else 1
    )
    exponent_two = (
        fibonacci_n + fibonacci_two_back
    ) % exponent_modulus
    exponent_three = fibonacci_previous
    if index % 2:
        numerator = pow(2, exponent_two, MODULUS)
        denominator = pow(
            3, exponent_three, MODULUS
        )
        x_gcd, y_gcd = 12, 1
    else:
        numerator = pow(
            3, exponent_three, MODULUS
        )
        denominator = pow(2, exponent_two, MODULUS)
        x_gcd, y_gcd = 1, 12
    numerator_squared = numerator * numerator % MODULUS
    denominator_squared = (
        denominator * denominator % MODULUS
    )
    x_numerator = (
        3 * numerator_squared + 4 * denominator_squared
    ) % MODULUS
    y_numerator = (
        4 * numerator_squared - 3 * denominator_squared
    ) % MODULUS
    common_denominator = (
        numerator * denominator % MODULUS
    )
    if sign < 0:
        x_numerator = -x_numerator % MODULUS
        y_numerator = -y_numerator % MODULUS
    return (
        (x_numerator + common_denominator)
        * pow(x_gcd, -1, MODULUS)
        + (y_numerator + common_denominator)
        * pow(y_gcd, -1, MODULUS)
    ) % MODULUS


if __name__ == "__main__":
    assert exact_point(3) == (
        Fraction(-19, 2), Fraction(-229, 24)
    )
    assert exact_point(4) == (
        Fraction(1267, 144), Fraction(-37, 12)
    )
    assert exact_point(7) == (
        Fraction(17194218091, 143327232),
        Fraction(274748766781, 1719926784),
    )
    assert coordinate_sum(7) == 806236837
    print(coordinate_sum(11 ** 14))
