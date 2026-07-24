"""
Project Euler Problem 464: Möbius Function and Intervals
https://projecteuler.net/problem=464

Find C(20000000).

Answer: 198775297232878
"""

import numpy as np
from numba import njit


@njit(cache=True)
def mobius_values(limit):
    least_prime = np.zeros(limit + 1, dtype=np.int32)
    primes = np.empty(limit, dtype=np.int32)
    mobius = np.zeros(limit + 1, dtype=np.int8)
    mobius[1] = 1
    prime_count = 0
    for number in range(2, limit + 1):
        if least_prime[number] == 0:
            least_prime[number] = number
            primes[prime_count] = number
            prime_count += 1
            mobius[number] = -1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > limit:
                break
            least_prime[product] = prime
            if prime == least_prime[number]:
                break
            mobius[product] = -mobius[number]
    return mobius


@njit(cache=True)
def interval_count(limit):
    mobius = mobius_values(limit)
    prefix_positive = 0
    prefix_negative = 0
    min_positive = max_positive = 0
    min_negative = max_negative = 0

    for number in range(1, limit + 1):
        if mobius[number] == 1:
            prefix_positive += 99
            prefix_negative -= 100
        elif mobius[number] == -1:
            prefix_positive -= 100
            prefix_negative += 99
        min_positive = min(min_positive, prefix_positive)
        max_positive = max(max_positive, prefix_positive)
        min_negative = min(min_negative, prefix_negative)
        max_negative = max(max_negative, prefix_negative)

    positive_tree = np.zeros(
        max_positive - min_positive + 3, dtype=np.int32
    )
    negative_tree = np.zeros(
        max_negative - min_negative + 3, dtype=np.int32
    )
    positive_offset = 1 - min_positive
    negative_offset = 1 - min_negative

    def add(tree, index):
        while index < len(tree):
            tree[index] += 1
            index += index & -index

    def below(tree, index):
        total = 0
        index -= 1
        while index:
            total += tree[index]
            index -= index & -index
        return total

    add(positive_tree, positive_offset)
    add(negative_tree, negative_offset)
    prefix_positive = prefix_negative = 0
    invalid_positive = invalid_negative = 0
    for number in range(1, limit + 1):
        if mobius[number] == 1:
            prefix_positive += 99
            prefix_negative -= 100
        elif mobius[number] == -1:
            prefix_positive -= 100
            prefix_negative += 99

        positive_index = prefix_positive + positive_offset
        negative_index = prefix_negative + negative_offset
        invalid_positive += below(positive_tree, positive_index)
        invalid_negative += below(negative_tree, negative_index)
        add(positive_tree, positive_index)
        add(negative_tree, negative_index)

    return (
        limit * (limit + 1) // 2
        - invalid_positive
        - invalid_negative
    )


if __name__ == "__main__":
    assert interval_count(10) == 13
    assert interval_count(500) == 16676
    assert interval_count(10000) == 20155319
    print(interval_count(20000000))
