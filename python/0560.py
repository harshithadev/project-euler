"""
Project Euler Problem 560: Coprime Nim
https://projecteuler.net/problem=560

Find L(10^7, 10^7) modulo 1000000007.

Answer: 994345168
"""

import numpy as np
from numba import njit

MODULUS = 1_000_000_007


@njit
def modular_power(base, exponent):
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % MODULUS
        base = base * base % MODULUS
        exponent //= 2
    return result


@njit
def losing_positions(n, piles):
    maximum = n - 1
    odd_length = (maximum + 1) // 2
    smallest = np.zeros(odd_length, dtype=np.int32)
    counts = np.zeros(odd_length, dtype=np.int32)
    count_length = 1
    root = int(maximum**0.5)
    while (root + 1) ** 2 <= maximum:
        root += 1
    for index in range(1, (root - 1) // 2 + 1):
        if smallest[index] == 0:
            prime = 2 * index + 1
            smallest[index] = prime
            counts[count_length] = 1
            count_length += 1
            for multiple in range((prime * prime - 1) // 2, odd_length, prime):
                if smallest[multiple] == 0:
                    smallest[multiple] = prime
                    counts[count_length - 1] += 1
    for index in range(1, odd_length):
        if smallest[index] == 0:
            counts[count_length] = 1
            count_length += 1
    transform_size = 1
    while transform_size < count_length + 1:
        transform_size *= 2
    values = np.zeros(transform_size, dtype=np.int64)
    values[0] = maximum // 2
    values[1] = 1
    for index in range(2, count_length + 1):
        values[index] = counts[index - 1]
    width = 1
    while width < transform_size:
        for start in range(0, transform_size, 2 * width):
            for offset in range(width):
                left = values[start + offset]
                right = values[start + offset + width]
                values[start + offset] = (left + right) % MODULUS
                values[start + offset + width] = (left - right) % MODULUS
        width *= 2
    total = 0
    for value in values:
        total = (total + modular_power(value, piles)) % MODULUS
    return total * modular_power(transform_size, MODULUS - 2) % MODULUS


if __name__ == "__main__":
    assert losing_positions(5, 2) == 6
    assert losing_positions(10, 5) == 9964
    assert losing_positions(10, 10) == 472400303
    assert losing_positions(1000, 1000) == 954021836
    print(losing_positions(10**7, 10**7))
