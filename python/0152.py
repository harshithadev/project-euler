"""
Project Euler Problem 152: Sums of Square Reciprocals
https://projecteuler.net/problem=152

Count representations of one half as a sum of distinct reciprocal squares
with denominators from 2 through 80.

Answer: 301
"""
from collections import Counter
from itertools import product
from math import lcm

# Prime-adic modular constraints eliminate every omitted denominator: at the
# largest power of a prime, selected scaled terms must sum to zero modulo that
# prime.  The remaining large-prime groups retain the same constraints below.
CANDIDATES = (
    2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21,
    22, 24, 25, 26, 28, 30, 33, 35, 36, 39, 40, 42, 44, 45, 48, 50, 52,
    55, 56, 60, 63, 65, 66, 68, 70, 72, 75, 77, 78, 80,
)
PRIME_GROUPS = (
    (17, (17, 68)),
    (13, (13, 26, 39, 52, 65, 78)),
    (11, (11, 22, 33, 44, 55, 66, 77)),
)


def subset_sums(weights: list[int]) -> list[int]:
    sums = [0]
    for weight in weights:
        sums += [total + weight for total in sums]
    return sums


def square_reciprocal_ways() -> int:
    """Scale to one integer subset-sum equation.  Enumerate valid selections
    of the three large-prime groups, then meet in the middle on the other 34."""
    scale = lcm(*(number * number for number in CANDIDATES))
    target = scale // 2

    grouped_numbers = {number for _, group in PRIME_GROUPS for number in group}
    ordinary = [number for number in CANDIDATES if number not in grouped_numbers]

    group_options = []
    for prime, group in PRIME_GROUPS:
        weights = [scale // (number * number) for number in group]
        options = []
        for mask in range(1 << len(group)):
            total = sum(weights[index] for index in range(len(group)) if mask >> index & 1)
            if total % prime == 0:
                options.append(total)
        group_options.append(options)
    grouped_sums = Counter(sum(choice) for choice in product(*group_options))

    weights = [scale // (number * number) for number in ordinary]
    middle = len(weights) // 2
    left_sums = subset_sums(weights[:middle])
    right_counts = Counter(subset_sums(weights[middle:]))
    return sum(
        multiplicity * right_counts[target - left - grouped]
        for left in left_sums
        for grouped, multiplicity in grouped_sums.items()
    )


if __name__ == "__main__":
    print(square_reciprocal_ways())
