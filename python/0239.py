"""
Project Euler Problem 239: Twenty-two Foolish Primes
https://projecteuler.net/problem=239

Find the probability that exactly 22 of the 25 prime-numbered disks among
100 randomly permuted disks are away from their natural positions.

Answer: 0.001887854841
"""
from decimal import Decimal, ROUND_HALF_UP, localcontext
from fractions import Fraction
from math import comb, factorial


def partial_derangement_probability(
    total_disks: int, special_disks: int, displaced_special_disks: int
) -> Fraction:
    fixed_special_disks = special_disks - displaced_special_disks
    arrangements = 0
    for additionally_fixed in range(displaced_special_disks + 1):
        arrangements += (
            (-1) ** additionally_fixed
            * comb(displaced_special_disks, additionally_fixed)
            * factorial(total_disks - fixed_special_disks - additionally_fixed)
        )
    arrangements *= comb(special_disks, fixed_special_disks)
    return Fraction(arrangements, factorial(total_disks))


def decimal_probability(probability: Fraction, places: int = 12) -> str:
    with localcontext() as context:
        context.prec = places + 20
        value = Decimal(probability.numerator) / Decimal(probability.denominator)
        quantum = Decimal(1).scaleb(-places)
        return format(value.quantize(quantum, rounding=ROUND_HALF_UP), "f")


if __name__ == "__main__":
    probability = partial_derangement_probability(100, 25, 22)
    print(decimal_probability(probability))
