"""
Project Euler Problem 532: Nanobots on Geodesics
https://projecteuler.net/problem=532

Find the total length for the first n whose individual path exceeds 1000,
rounded to two decimal places.

Answer: 827306.56
"""

from math import atanh, pi, sin, sqrt, tanh


UPPER = atanh(0.999)


def integrate(function, left, right, error=1e-12):
    def recurse(a, b, fa, fm, fb, whole, tolerance):
        middle = (a + b) / 2
        left_middle, right_middle = (a + middle) / 2, (middle + b) / 2
        flm, frm = function(left_middle), function(right_middle)
        left_value = (middle - a) * (fa + 4 * flm + fm) / 6
        right_value = (b - middle) * (fm + 4 * frm + fb) / 6
        difference = left_value + right_value - whole
        if abs(difference) <= 15 * tolerance:
            return left_value + right_value + difference / 15
        return recurse(
            a, middle, fa, flm, fm, left_value, tolerance / 2
        ) + recurse(
            middle, b, fm, frm, fb, right_value, tolerance / 2
        )

    middle = (left + right) / 2
    fa, fm, fb = function(left), function(middle), function(right)
    whole = (right - left) * (fa + 4 * fm + fb) / 6
    return recurse(left, right, fa, fm, fb, whole, error)


def bot_length(bots):
    sine = sin(pi / bots)
    integral = integrate(
        lambda value: sqrt(1 - sine * sine * tanh(value) ** 2),
        0,
        UPPER,
    )
    return integral / sine


def target_total(target):
    lower, upper = 3, 3
    while bot_length(upper) <= target:
        lower, upper = upper, upper * 2
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if bot_length(middle) > target:
            upper = middle
        else:
            lower = middle
    return upper * bot_length(upper)


if __name__ == "__main__":
    assert round(bot_length(3), 2) == 2.84
    assert round(3 * bot_length(3), 2) == 8.52
    print(f"{target_total(1000):.2f}")
