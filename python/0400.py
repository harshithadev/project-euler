"""
Project Euler Problem 400: Fibonacci Tree Game
https://projecteuler.net/problem=400

Find the last eighteen digits of f(10000).

Answer: 438505383468410633
"""

import numpy as np
from numba import njit


MODULUS = 10 ** 18


@njit(cache=True)
def winning_move_count(maximum_index: int) -> int:
    grundy = np.zeros(maximum_index + 1, dtype=np.int64)
    grundy[1] = 1
    grundy[2] = 2
    maximum = 2
    for index in range(3, maximum_index + 1):
        grundy[index] = (
            grundy[index - 1] ^ grundy[index - 2]
        ) + 1
        maximum = max(maximum, grundy[index])
    value_limit = 1
    while value_limit <= maximum:
        value_limit *= 2

    two_back = np.zeros(value_limit, dtype=np.int64)
    one_back = np.zeros(value_limit, dtype=np.int64)
    one_back[0] = 1
    result = 0
    for index in range(2, maximum_index + 1):
        result = (
            one_back[grundy[index - 2]]
            + two_back[grundy[index - 1]]
        ) % MODULUS
        current = np.zeros(value_limit, dtype=np.int64)
        current[0] = 1
        left_grundy = grundy[index - 2]
        right_grundy = grundy[index - 1]
        for value in range(1, value_limit):
            current[value] = (
                one_back[(value - 1) ^ left_grundy]
                + two_back[(value - 1) ^ right_grundy]
            ) % MODULUS
        two_back, one_back = one_back, current
    return result


if __name__ == "__main__":
    assert winning_move_count(5) == 1
    assert winning_move_count(10) == 17
    print(f"{winning_move_count(10000):018d}")
