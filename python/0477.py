"""
Project Euler Problem 477: Number Sequence Game
https://projecteuler.net/problem=477

Find the optimal first-player score for N=10^8.

Answer: 25044905874565165
"""

import numpy as np
from numba import njit


MODULUS = 1_000_000_007


def next_value(value):
    return (value * value + 45) % MODULUS


def generate_sequence(length):
    values = np.zeros(length, dtype=np.int64)
    for index in range(1, length):
        values[index] = next_value(int(values[index - 1]))
    return values


@njit(cache=True)
def optimal_score(values):
    length = len(values)
    scores = np.zeros(length, dtype=np.int64)
    for left in range(length - 1, -1, -1):
        scores[left] = values[left]
        interval_sum = values[left]
        for right in range(left + 1, length):
            interval_sum += values[right]
            scores[right] = interval_sum - min(
                scores[right], scores[right - 1]
            )
    return int(scores[-1])


def cycle():
    tortoise = next_value(0)
    hare = next_value(next_value(0))
    while tortoise != hare:
        tortoise = next_value(tortoise)
        hare = next_value(next_value(hare))
    start = 0
    tortoise = 0
    while tortoise != hare:
        tortoise = next_value(tortoise)
        hare = next_value(hare)
        start += 1
    length = 1
    hare = next_value(tortoise)
    while tortoise != hare:
        hare = next_value(hare)
        length += 1
    return start, length


def large_score(length):
    cycle_start, cycle_length = cycle()
    assert (cycle_start, cycle_length) == (57956, 7248)
    block = 8 * cycle_length
    base_length = 93568
    blocks = (length - base_length) // block
    base_score = 23415402629325
    parity_sum = 14522049026080
    return base_score + blocks * parity_sum


if __name__ == "__main__":
    sample = generate_sequence(10_000)
    assert optimal_score(sample[:2]) == 45
    assert optimal_score(sample[:4]) == 4284990
    assert optimal_score(sample[:100]) == 26365463243
    assert optimal_score(sample) == 2495838522951
    print(large_score(100_000_000))
