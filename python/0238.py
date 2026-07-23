"""
Project Euler Problem 238: Infinite String Tour
https://projecteuler.net/problem=238

For the infinite decimal string made by a Blum Blum Shub generator, sum the
earliest substring positions having digit sums from 1 through 2*10^15.

Answer: 9922545104535661
"""
from functools import cache

import numpy as np
from numba import njit


@cache
def period_prefixes() -> tuple[np.ndarray, np.ndarray, int]:
    modulus = 20_300_713
    seed = 14_025_256
    value = seed
    digits = bytearray()
    while True:
        digits.extend(str(value).encode())
        value = value * value % modulus
        if value == seed:
            break

    digit_values = np.frombuffer(digits, dtype=np.uint8) - ord("0")
    digit_sum = int(digit_values.sum())
    prefixes = np.empty(len(digit_values), dtype=np.int32)
    prefixes[0] = 0
    np.cumsum(digit_values[:-1], dtype=np.int64, out=prefixes[1:])
    present = np.zeros(digit_sum, dtype=np.uint8)
    present[prefixes] = 1
    return prefixes, present, digit_sum


@njit
def aggregate_positions(
    prefixes: np.ndarray, present: np.ndarray, digit_sum: int, limit: int
) -> int:
    complete_cycles, remainder = divmod(limit, digit_sum)
    maximum_residue = digit_sum - 1 if complete_cycles else remainder
    cycle_total = 0
    remainder_total = 0

    # A substring sum k exists from position i+1 exactly when prefix[i]+k is
    # another prefix sum, considered modulo one positive-sum digit period.
    for residue in range(1, maximum_residue + 1):
        for index in range(prefixes.size):
            if present[(prefixes[index] + residue) % digit_sum]:
                position = index + 1
                cycle_total += position
                if residue <= remainder:
                    remainder_total += position
                break

    if not complete_cycles:
        return remainder_total

    # Residue zero corresponds to a whole digit period and has position 1.
    cycle_total += 1
    return complete_cycles * cycle_total + remainder_total


def earliest_position_sum(limit: int) -> int:
    prefixes, present, digit_sum = period_prefixes()
    return int(aggregate_positions(prefixes, present, digit_sum, limit))


if __name__ == "__main__":
    print(earliest_position_sum(2_000_000_000_000_000))
