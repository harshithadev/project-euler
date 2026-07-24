"""
Project Euler Problem 550: Divisor Game
https://projecteuler.net/problem=550

Find f(10000000, 10^12) modulo 987654321.

Answer: 328104836
"""

import numpy as np
from numba import njit

MODULUS = 987654321


@njit
def omega_counts(limit):
    smallest = np.zeros(limit + 1, dtype=np.int32)
    omega = np.zeros(limit + 1, dtype=np.uint8)
    primes = np.empty(limit // 2 + 1, dtype=np.int32)
    prime_count = 0
    counts = np.zeros(32, dtype=np.int64)
    maximum = 0
    for value in range(2, limit + 1):
        if smallest[value] == 0:
            smallest[value] = value
            primes[prime_count] = value
            prime_count += 1
            omega[value] = 1
        degree = omega[value]
        counts[degree] += 1
        maximum = max(maximum, degree)
        for index in range(prime_count):
            prime = primes[index]
            multiple = value * prime
            if multiple > limit:
                break
            smallest[multiple] = prime
            omega[multiple] = degree + 1
            if prime == smallest[value]:
                break
    return counts, maximum


def nimbers(maximum):
    result = [0] * (maximum + 1)
    previous = [0]
    for degree in range(2, maximum + 1):
        reachable = {left ^ right for left in previous for right in previous}
        value = 0
        while value in reachable:
            value += 1
        result[degree] = value
        previous.append(value)
    return result


def xor_transform(values):
    width = 1
    while width < len(values):
        for start in range(0, len(values), 2 * width):
            for offset in range(width):
                left = values[start + offset]
                right = values[start + offset + width]
                values[start + offset] = (left + right) % MODULUS
                values[start + offset + width] = (left - right) % MODULUS
        width *= 2


def winning_positions(n, piles):
    counts, maximum = omega_counts(n)
    pile_nimbers = nimbers(maximum)
    largest = max(pile_nimbers)
    size = 1 << largest.bit_length()
    distribution = [0] * size
    for degree in range(1, maximum + 1):
        distribution[pile_nimbers[degree]] += int(counts[degree])
    xor_transform(distribution)
    losing = (
        sum(pow(value, piles, MODULUS) for value in distribution)
        * pow(size, -1, MODULUS)
        % MODULUS
    )
    return (pow(n - 1, piles, MODULUS) - losing) % MODULUS


if __name__ == "__main__":
    assert winning_positions(10, 5) == 40085
    print(winning_positions(10_000_000, 10**12))
