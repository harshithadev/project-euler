"""
Project Euler Problem 379: Least Common Multiple Count
https://projecteuler.net/problem=379

Find g(10^12).

Answer: 132314136838185
"""

import numpy as np
from numba import njit


@njit
def lower_bound(values, length: int, target: int) -> int:
    low = 0
    high = length
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


@njit
def key_index(value: int, number: int,
              root: int, length: int) -> int:
    if value <= root:
        return value - 1
    return length - number // value


@njit(cache=True)
def ordered_lcm_count(number: int) -> int:
    root = int(number ** 0.5)
    while (root + 1) * (root + 1) <= number:
        root += 1
    while root * root > number:
        root -= 1

    descending = np.empty(2 * root + 2, dtype=np.int64)
    length = 0
    index = 1
    while index <= number:
        quotient = number // index
        descending[length] = quotient
        length += 1
        index = number // quotient + 1
    values = np.empty(length, dtype=np.int64)
    for index in range(length):
        values[index] = descending[length - index - 1]

    prime_flags = np.ones(root + 1, dtype=np.uint8)
    prime_flags[0] = 0
    if root:
        prime_flags[1] = 0
    primes = np.empty(root, dtype=np.int32)
    prime_count = 0
    for prime in range(2, root + 1):
        if prime_flags[prime]:
            primes[prime_count] = prime
            prime_count += 1
            if prime * prime <= root:
                for multiple in range(
                        prime * prime, root + 1, prime):
                    prime_flags[multiple] = 0

    summatory = np.empty(length, dtype=np.int64)
    for index in range(length):
        summatory[index] = values[index] - 1

    for prime_index in range(prime_count):
        prime = int(primes[prime_index])
        square = prime * prime
        previous_prime_count = summatory[prime - 2]
        start = lower_bound(values, length, square)
        for value_index in range(length - 1, start - 1, -1):
            quotient = values[value_index] // prime
            quotient_index = key_index(
                quotient, number, root, length
            )
            summatory[value_index] -= (
                summatory[quotient_index]
                - previous_prime_count
            )

    for index in range(length):
        summatory[index] *= 3

    for prime_index in range(prime_count - 1, -1, -1):
        prime = int(primes[prime_index])
        square = prime * prime
        if square > number:
            continue
        prime_sum = summatory[prime - 1]
        start = lower_bound(values, length, square)
        for value_index in range(length - 1, start - 1, -1):
            quotient = values[value_index] // prime
            exponent = 1
            while quotient >= prime:
                quotient_index = key_index(
                    quotient, number, root, length
                )
                summatory[value_index] += (
                    (2 * exponent + 1)
                    * (summatory[quotient_index] - prime_sum)
                    + 2 * (exponent + 1) + 1
                )
                exponent += 1
                quotient //= prime
    return summatory[length - 1] + 1


def lcm_pair_count(number: int) -> int:
    return (int(ordered_lcm_count(number)) + number) // 2


if __name__ == "__main__":
    print(lcm_pair_count(10 ** 12))
