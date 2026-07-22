"""
Project Euler Problem 201: Subsets with a Unique Sum
https://projecteuler.net/problem=201

Sum the integers represented by exactly one 50-element subset of
{1^2, 2^2, ..., 100^2}.

Answer: 115039000
"""


def unique_subset_sum(values: list[int], subset_size: int) -> int:
    """Track sums occurring once or multiple times using integer bitsets."""
    once = [0] * (subset_size + 1)
    multiple = [0] * (subset_size + 1)
    once[0] = 1  # Bit zero represents the empty subset's sum.

    for used_values, value in enumerate(values, 1):
        for size in range(min(subset_size, used_values), 0, -1):
            incoming_once = once[size - 1] << value
            incoming_multiple = multiple[size - 1] << value
            collisions = once[size] & incoming_once
            multiple[size] |= incoming_multiple | collisions
            once[size] = (once[size] ^ incoming_once) & ~multiple[size]

    unique_sums = once[subset_size]
    total = 0
    while unique_sums:
        lowest_bit = unique_sums & -unique_sums
        total += lowest_bit.bit_length() - 1
        unique_sums -= lowest_bit
    return total


if __name__ == "__main__":
    print(unique_subset_sum([number * number for number in range(1, 101)], 50))
