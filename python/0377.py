"""
Project Euler Problem 377: Sum of Digits - Experience #13
https://projecteuler.net/problem=377

Find the last nine digits of sum f(13^i), 1 <= i <= 17.

Answer: 732385277
"""


MODULUS = 10 ** 9
SIZE = 18


def matrix_multiply(first, second):
    result = [[0] * SIZE for _ in range(SIZE)]
    for row in range(SIZE):
        for middle in range(SIZE):
            if first[row][middle]:
                for column in range(SIZE):
                    result[row][column] += (
                        first[row][middle] * second[middle][column]
                    )
                    result[row][column] %= MODULUS
    return result


def transition_matrix():
    matrix = [[0] * SIZE for _ in range(SIZE)]
    for offset in range(9):
        matrix[0][offset] = 10
        matrix[9][offset] = offset + 1
        matrix[9][9 + offset] = 1
    for row in range(1, 9):
        matrix[row][row - 1] = 1
    for row in range(10, 18):
        matrix[row][row - 1] = 1
    return matrix


MATRIX_POWERS = [transition_matrix()]
for _ in range(63):
    MATRIX_POWERS.append(matrix_multiply(
        MATRIX_POWERS[-1], MATRIX_POWERS[-1]
    ))


def digit_sum_number_sum(digit_sum: int) -> int:
    state = [1] + [0] * 17
    bit = 0
    while digit_sum:
        if digit_sum & 1:
            state = [
                sum(
                    MATRIX_POWERS[bit][row][column]
                    * state[column]
                    for column in range(SIZE)
                ) % MODULUS
                for row in range(SIZE)
            ]
        digit_sum //= 2
        bit += 1
    return state[9]


if __name__ == "__main__":
    print(sum(
        digit_sum_number_sum(13 ** exponent)
        for exponent in range(1, 18)
    ) % MODULUS)
