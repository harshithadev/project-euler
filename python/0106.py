"""
Project Euler Problem 106: Special Subset Sums: Meta-testing
https://projecteuler.net/problem=106

For a strictly increasing twelve-element set satisfying the size/sum rule,
count the disjoint equal-sized subset pairs that still need equality tests.

Answer: 21384
"""
from math import comb


def required_subset_pair_tests(size: int) -> int:
    """For each 2k-element selection, subtract the Catalan-number partitions
    whose elementwise ordering already proves the two sums unequal."""
    total = 0
    for subset_size in range(2, size // 2 + 1):
        partitions = comb(2 * subset_size, subset_size) // 2
        ordered = comb(2 * subset_size, subset_size) // (subset_size + 1)
        total += comb(size, 2 * subset_size) * (partitions - ordered)
    return total


if __name__ == "__main__":
    print(required_subset_pair_tests(12))
