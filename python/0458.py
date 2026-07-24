"""
Project Euler Problem 458: Permutations of Project
https://projecteuler.net/problem=458

Find T(10^12) modulo 10^9.

Answer: 423341841
"""


MODULUS = 10**9


def multiply(first, second):
    size = len(first)
    return [
        [
            sum(
                first[row][middle] * second[middle][column]
                for middle in range(size)
            ) % MODULUS
            for column in range(size)
        ]
        for row in range(size)
    ]


def matrix_power(matrix, exponent):
    result = [
        [int(row == column) for column in range(len(matrix))]
        for row in range(len(matrix))
    ]
    while exponent:
        if exponent & 1:
            result = multiply(result, matrix)
        matrix = multiply(matrix, matrix)
        exponent //= 2
    return result


def allowed_strings(length):
    # State k records a suffix containing k distinct letters. State 7 is
    # absorbing and counts strings that have already contained a permutation.
    transition = [[0] * 8 for _ in range(8)]
    for state in range(7):
        transition[state][state + 1] = 7 - state
        for next_state in range(1, state + 1):
            transition[state][next_state] = 1
    transition[7][7] = 7
    powered = matrix_power(transition, length)
    all_strings = pow(7, length, MODULUS)
    containing = powered[0][7]
    return (all_strings - containing) % MODULUS


if __name__ == "__main__":
    assert allowed_strings(7) == 818503
    print(allowed_strings(10**12))
