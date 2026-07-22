"""
Project Euler Problem 192: Best Approximations
https://projecteuler.net/problem=192

Sum best-approximation denominators for nonsquare sqrt(n), n <= 100000,
with denominators at most 10^12.

Answer: 57060635927998347
"""
from math import isqrt


def best_denominator(number: int, bound: int) -> int:
    """Compare the last convergent with the maximal allowed semiconvergent."""
    root = isqrt(number)
    if root * root == number:
        raise ValueError("number must not be a square")

    offset, denominator, term = 0, 1, root
    p_older, p_previous = 0, 1
    q_older, q_previous = 1, 0
    while True:
        p_current = term * p_previous + p_older
        q_current = term * q_previous + q_older
        if q_current > bound:
            multiplier = (bound - q_older) // q_previous
            p_semi = multiplier * p_previous + p_older
            q_semi = multiplier * q_previous + q_older

            # The candidate on the side closer to sqrt(number) is determined
            # by whether their exact rational midpoint is above or below it.
            orientation = p_semi * q_previous - p_previous * q_semi
            midpoint_numerator = p_semi * q_previous + p_previous * q_semi
            midpoint_denominator = q_semi * q_previous
            midpoint_comparison = (
                midpoint_numerator * midpoint_numerator
                - 4 * number * midpoint_denominator * midpoint_denominator
            )
            semi_is_closer = (
                midpoint_comparison < 0
                if orientation > 0
                else midpoint_comparison > 0
            )
            return q_semi if semi_is_closer else q_previous

        p_older, p_previous = p_previous, p_current
        q_older, q_previous = q_previous, q_current
        offset = denominator * term - offset
        denominator = (number - offset * offset) // denominator
        term = (root + offset) // denominator


def denominator_sum(maximum_number: int, bound: int) -> int:
    return sum(
        best_denominator(number, bound)
        for number in range(2, maximum_number + 1)
        if isqrt(number) ** 2 != number
    )


if __name__ == "__main__":
    print(denominator_sum(100_000, 10 ** 12))
