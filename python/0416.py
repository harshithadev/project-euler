"""
Project Euler Problem 416: A Frog's Trip
https://projecteuler.net/problem=416

Find the last nine digits of F(10,10^12).

Answer: 898082747
"""

import numpy as np


MODULUS = 10 ** 9


def transitions(path_count: int):
    states = [
        (first, third)
        for first in range(path_count + 1)
        for third in range(path_count - first + 1)
    ]
    indices = {
        state: index for index, state in enumerate(states)
    }
    combinations = [
        [0] * (path_count + 1)
        for _ in range(path_count + 1)
    ]
    for number in range(path_count + 1):
        combinations[number][0] = combinations[number][number] = 1
        for chosen in range(1, number):
            combinations[number][chosen] = (
                combinations[number - 1][chosen - 1]
                + combinations[number - 1][chosen]
            )
    result = [[] for _ in states]
    for index, (first, third) in enumerate(states):
        second = path_count - first - third
        for zero in range(first + 1):
            for one in range(first - zero + 1):
                two = first - zero - one
                next_first = zero + second
                next_third = two
                coefficient = (
                    combinations[first][zero]
                    * combinations[first - zero][one]
                )
                result[index].append((
                    indices[(next_first, next_third)],
                    coefficient % MODULUS,
                    next_first == 0,
                ))
    return result, indices[(path_count, 0)]


def direct_frog_count(round_trips: int, squares: int) -> int:
    moves, target = transitions(2 * round_trips)
    no_miss = [0] * len(moves)
    one_miss = [0] * len(moves)
    no_miss[target] = 1
    for _ in range(1, squares):
        next_zero = [0] * len(moves)
        next_one = [0] * len(moves)
        for state, state_moves in enumerate(moves):
            for following, coefficient, misses in state_moves:
                if misses:
                    next_one[following] += (
                        no_miss[state] * coefficient
                    )
                else:
                    next_zero[following] += (
                        no_miss[state] * coefficient
                    )
                    next_one[following] += (
                        one_miss[state] * coefficient
                    )
        next_zero = [value % MODULUS for value in next_zero]
        next_one = [value % MODULUS for value in next_one]
        no_miss, one_miss = next_zero, next_one
    return (no_miss[target] + one_miss[target]) % MODULUS


def matrix_multiply(left, right):
    size = len(left)
    result = np.zeros((size, size), dtype=np.uint64)
    for middle in range(0, size, 8):
        result = (
            result
            + left[:, middle:middle + 8]
            @ right[middle:middle + 8, :]
        ) % MODULUS
    return result


def matrix_vector_multiply(vector, matrix):
    result = np.zeros(len(vector), dtype=np.uint64)
    for start in range(0, len(vector), 8):
        result = (
            result
            + vector[start:start + 8]
            @ matrix[start:start + 8, :]
        ) % MODULUS
    return result


def frog_trip_count(round_trips: int, squares: int) -> int:
    moves, target = transitions(2 * round_trips)
    size = len(moves)
    no_miss = np.zeros((size, size), dtype=np.uint64)
    creates_miss = np.zeros((size, size), dtype=np.uint64)
    for state, state_moves in enumerate(moves):
        for following, coefficient, misses in state_moves:
            matrix = creates_miss if misses else no_miss
            matrix[state, following] += coefficient
    result_zero = np.eye(size, dtype=np.uint64)
    result_one = np.zeros((size, size), dtype=np.uint64)
    exponent = squares - 1
    while exponent:
        if exponent & 1:
            result_one = (
                matrix_multiply(result_one, no_miss)
                + matrix_multiply(result_zero, creates_miss)
            ) % MODULUS
            result_zero = matrix_multiply(
                result_zero, no_miss
            )
        creates_miss = (
            matrix_multiply(creates_miss, no_miss)
            + matrix_multiply(no_miss, creates_miss)
        ) % MODULUS
        no_miss = matrix_multiply(no_miss, no_miss)
        exponent //= 2
    start = np.zeros(size, dtype=np.uint64)
    start[target] = 1
    zero_vector = matrix_vector_multiply(start, result_zero)
    one_vector = matrix_vector_multiply(start, result_one)
    return int(
        (zero_vector[target] + one_vector[target]) % MODULUS
    )


if __name__ == "__main__":
    assert direct_frog_count(1, 3) == 4
    assert direct_frog_count(1, 4) == 15
    assert direct_frog_count(1, 5) == 46
    assert direct_frog_count(2, 3) == 16
    assert direct_frog_count(2, 100) == 429619151
    print(f"{frog_trip_count(10, 10 ** 12):09d}")
