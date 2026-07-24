"""
Project Euler Problem 378: Triangle Triples
https://projecteuler.net/problem=378

Find Tr(60,000,000), modulo 10^18.

Answer: 147534623725724718
"""

import numpy as np
from numba import njit


MODULUS = 10 ** 18
TAU_MASK = (1 << 11) - 1


@njit
def divisor_attributes(limit: int):
    """Pack tau(n) and the smallest-prime exponent into uint16."""
    odd_factors = np.zeros((limit >> 1) + 1, dtype=np.int32)
    root = int(limit ** 0.5)
    for prime in range(3, root + 1, 2):
        if odd_factors[prime >> 1] == 0:
            for multiple in range(
                    prime * prime, limit + 1, 2 * prime):
                index = multiple >> 1
                if odd_factors[index] == 0:
                    odd_factors[index] = prime

    attributes = np.zeros(limit + 1, dtype=np.uint16)
    attributes[1] = 1
    for number in range(2, limit + 1):
        if number % 2 == 0:
            quotient = number >> 1
            packed = int(attributes[quotient])
            old_tau = packed & TAU_MASK
            if quotient % 2 == 0:
                exponent = (packed >> 11) + 1
                tau = old_tau // exponent * (exponent + 1)
            else:
                exponent = 1
                tau = old_tau * 2
        else:
            prime = int(odd_factors[number >> 1])
            if prime == 0:
                exponent = 1
                tau = 2
            else:
                quotient = number // prime
                packed = int(attributes[quotient])
                old_tau = packed & TAU_MASK
                if quotient % prime == 0:
                    exponent = (packed >> 11) + 1
                    tau = old_tau // exponent * (exponent + 1)
                else:
                    exponent = 1
                    tau = old_tau * 2
        attributes[number] = (exponent << 11) | tau
    return attributes


@njit(cache=True)
def triangle_triples(limit: int) -> int:
    attributes = divisor_attributes(limit + 1)
    tree_size = 1 << 16
    singles = np.zeros(tree_size + 1, dtype=np.int64)
    pairs = np.zeros(tree_size + 1, dtype=np.int64)
    seen = 0
    pair_total = 0
    result = 0

    for index in range(1, limit + 1):
        if index % 2 == 0:
            divisor_count = (
                int(attributes[index >> 1]) & TAU_MASK
            ) * (
                int(attributes[index + 1]) & TAU_MASK
            )
        else:
            divisor_count = (
                int(attributes[index]) & TAU_MASK
            ) * (
                int(attributes[(index + 1) >> 1]) & TAU_MASK
            )

        prefix_singles = 0
        position = divisor_count
        while position:
            prefix_singles += singles[position]
            position &= position - 1
        new_pairs = seen - prefix_singles

        prefix_pairs = 0
        position = divisor_count
        while position:
            prefix_pairs += pairs[position]
            position &= position - 1
        result = (
            result + pair_total - prefix_pairs
        ) % MODULUS

        pair_total += new_pairs
        position = divisor_count
        while position <= tree_size:
            pairs[position] += new_pairs
            singles[position] += 1
            position += position & -position
        seen += 1
    return result


if __name__ == "__main__":
    print(f"{triangle_triples(60_000_000):018d}")
