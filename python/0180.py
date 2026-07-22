"""
Project Euler Problem 180: Golden Triplets
https://projecteuler.net/problem=180

Sum the distinct reduced values x+y+z for golden triples of order 35, then
return the numerator plus denominator of that sum.

Answer: 285196020571078987
"""
from fractions import Fraction
from math import gcd, isqrt


def rational_square_root(value: Fraction) -> Fraction | None:
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator * numerator == value.numerator and denominator * denominator == value.denominator:
        return Fraction(numerator, denominator)
    return None


def golden_triplet_sum(order: int) -> Fraction:
    """Generate the four possible z closures for every allowed x,y pair."""
    allowed = {
        Fraction(numerator, denominator)
        for denominator in range(2, order + 1)
        for numerator in range(1, denominator)
        if gcd(numerator, denominator) == 1
    }
    fractions = sorted(allowed)
    distinct_sums = set()

    for index, x in enumerate(fractions):
        for y in fractions[index:]:
            candidates = [x + y, x * y / (x + y)]
            hypotenuse = rational_square_root(x * x + y * y)
            if hypotenuse is not None:
                candidates.extend((hypotenuse, x * y / hypotenuse))
            for z in candidates:
                if z in allowed:
                    distinct_sums.add(x + y + z)
    return sum(distinct_sums, Fraction())


if __name__ == "__main__":
    total = golden_triplet_sum(35)
    print(total.numerator + total.denominator)
