"""
Project Euler Problem 236: Luxury Hampers
https://projecteuler.net/problem=236

Find the largest common factor between B's and A's per-product spoilage
rates that can also reverse their overall rates by that same factor.

Answer: 123/59
"""
from fractions import Fraction
from math import gcd, isqrt


A_SUPPLIES = (5248, 1312, 2624, 5760, 3936)
B_SUPPLIES = (640, 1888, 3776, 3776, 5664)


def spoilage_steps(
    numerator: int, denominator: int, supplied_a: int, supplied_b: int
) -> tuple[int, int, int]:
    """Return the smallest bad-item counts and their maximum multiplier."""
    common = gcd(numerator * supplied_b, denominator * supplied_a)
    bad_a = denominator * supplied_a // common
    bad_b = numerator * supplied_b // common
    multiples = min(supplied_a // bad_a, supplied_b // bad_b)
    return bad_a, bad_b, multiples


def can_reverse_overall_rate(numerator: int, denominator: int) -> bool:
    steps = [
        spoilage_steps(numerator, denominator, supplied_a, supplied_b)
        for supplied_a, supplied_b in zip(A_SUPPLIES, B_SUPPLIES)
    ]
    if any(maximum == 0 for _, _, maximum in steps):
        return False

    total_a = sum(A_SUPPLIES)
    total_b = sum(B_SUPPLIES)
    coefficients = [
        denominator * total_b * bad_a - numerator * total_a * bad_b
        for bad_a, bad_b, _ in steps
    ]

    # Cake, gammon, and truffles have the same reduced supply ratio.  Their
    # three positive multipliers can therefore be combined into one interval.
    assert steps[1][:2] == steps[2][:2] == steps[4][:2]
    repeated_minimum = 3
    repeated_maximum = steps[1][2] + steps[2][2] + steps[4][2]
    repeated_coefficient = coefficients[1]

    for caviar_count in range(1, steps[0][2] + 1):
        for port_count in range(1, steps[3][2] + 1):
            remainder = -(
                coefficients[0] * caviar_count
                + coefficients[3] * port_count
            )
            if repeated_coefficient == 0:
                if remainder == 0:
                    return True
            elif remainder % repeated_coefficient == 0:
                repeated_count = remainder // repeated_coefficient
                if repeated_minimum <= repeated_count <= repeated_maximum:
                    return True
    return False


def possible_factors() -> list[Fraction]:
    factors: list[Fraction] = []

    # For the cake, whose reduced supplies are 32*41 and 32*59, the gcd in
    # spoilage_steps is one of 1, 41, 59, or 41*59.  These four cases give the
    # finite numerator/denominator ranges below.  The theoretical upper bound
    # m^2 < 10086/1475 follows by using the smallest product supply ratio.
    for numerator_has_41, denominator_has_59, limit in (
        (False, False, 32),
        (True, False, 1312),
        (False, True, 1888),
    ):
        for denominator in range(1, limit + 1):
            if (denominator % 59 == 0) != denominator_has_59:
                continue
            maximum_numerator = min(
                limit, isqrt((10086 * denominator * denominator - 1) // 1475)
            )
            for numerator in range(denominator + 1, maximum_numerator + 1):
                if (numerator % 41 == 0) != numerator_has_41:
                    continue
                if gcd(numerator, denominator) == 1 and can_reverse_overall_rate(
                    numerator, denominator
                ):
                    factors.append(Fraction(numerator, denominator))

    # In the fourth case numerator=41P and denominator=59Q.
    for reduced_denominator in range(1, 1313):
        denominator = 59 * reduced_denominator
        maximum_numerator = isqrt(
            (10086 * denominator * denominator - 1) // 1475
        )
        maximum_reduced_numerator = min(1888, maximum_numerator // 41)
        for reduced_numerator in range(
            denominator // 41 + 1, maximum_reduced_numerator + 1
        ):
            numerator = 41 * reduced_numerator
            if gcd(numerator, denominator) == 1 and can_reverse_overall_rate(
                numerator, denominator
            ):
                factors.append(Fraction(numerator, denominator))

    return sorted(factors)


if __name__ == "__main__":
    answer = max(possible_factors())
    print(f"{answer.numerator}/{answer.denominator}")
