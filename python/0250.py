"""
Project Euler Problem 250: 250250
https://projecteuler.net/problem=250

Count non-empty subsets of {1^1, ..., 250250^250250} whose sum is divisible
by 250, modulo 10^16.

Answer: 1425480602091519
"""
import numpy as np


def divisible_subset_count(
    maximum_base: int, divisor: int, modulus: int
) -> int:
    counts = np.zeros(divisor, dtype=np.int64)
    counts[0] = 1
    for base in range(1, maximum_base + 1):
        residue = pow(base, base, divisor)
        counts = (counts + np.roll(counts, residue)) % modulus
    return (int(counts[0]) - 1) % modulus


if __name__ == "__main__":
    print(divisible_subset_count(250250, 250, 10 ** 16))
