"""
Project Euler Problem 375: Minimum of Subsequences
https://projecteuler.net/problem=375

Find M(2,000,000,000).

Answer: 7435327983715286168
"""

import numpy as np
from numba import njit


GENERATOR_MODULUS = 50_515_093
CYCLE_LENGTH = 6_308_948


@njit
def direct_minimum_sum(length: int) -> int:
    values = np.empty(length, dtype=np.int32)
    counts = np.empty(length, dtype=np.int32)
    stack_size = 0
    state = 290_797
    ending_sum = 0
    total = 0
    for _ in range(length):
        state = state * state % GENERATOR_MODULUS
        count = 1
        while stack_size and values[stack_size - 1] >= state:
            stack_size -= 1
            ending_sum -= (
                int(values[stack_size])
                * int(counts[stack_size])
            )
            count += int(counts[stack_size])
        values[stack_size] = state
        counts[stack_size] = count
        stack_size += 1
        ending_sum += state * count
        total += ending_sum
    return total


@njit(cache=True)
def subsequence_minimum_sum(length: int) -> int:
    if length < CYCLE_LENGTH:
        return direct_minimum_sum(length)
    cycle = np.empty(CYCLE_LENGTH, dtype=np.int32)
    state = 290_797
    for index in range(CYCLE_LENGTH):
        state = state * state % GENERATOR_MODULUS
        cycle[index] = state

    cycles, remainder = divmod(length, CYCLE_LENGTH)
    sample_cycles = 3
    sample_end = 3 * CYCLE_LENGTH + remainder

    values = np.empty(sample_end + 1, dtype=np.int32)
    counts = np.empty(sample_end + 1, dtype=np.int32)
    stack_size = 0
    ending_sum = 0
    total = 0
    samples = np.zeros(3, dtype=np.int64)
    first_sample = CYCLE_LENGTH + remainder

    for position in range(1, sample_end + 1):
        value = int(cycle[(position - 1) % CYCLE_LENGTH])
        count = 1
        while stack_size and values[stack_size - 1] >= value:
            stack_size -= 1
            ending_sum -= (
                int(values[stack_size])
                * int(counts[stack_size])
            )
            count += int(counts[stack_size])
        values[stack_size] = value
        counts[stack_size] = count
        stack_size += 1
        ending_sum += value * count
        total += ending_sum

        if sample_cycles and position >= first_sample:
            offset = position - first_sample
            if offset % CYCLE_LENGTH == 0:
                sample_index = offset // CYCLE_LENGTH
                if sample_index < 3:
                    samples[sample_index] = total

    second_difference = (
        samples[2] - 2 * samples[1] + samples[0]
    )
    quadratic = second_difference // 2
    linear = samples[1] - samples[0] - 3 * quadratic
    constant = samples[0] - quadratic - linear
    return (
        quadratic * cycles * cycles
        + linear * cycles + constant
    )


if __name__ == "__main__":
    print(subsequence_minimum_sum(2_000_000_000))
