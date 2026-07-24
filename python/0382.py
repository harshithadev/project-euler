"""
Project Euler Problem 382: Generating Polygons
https://projecteuler.net/problem=382

Find the last nine digits of f(10^18).

Answer: 697003956
"""


MODULUS = 10 ** 9
SIZE = 12
INITIAL_BAD = (1, 2, 4, 6, 11, 20)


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
    matrix[0][2] = 2
    matrix[0][3] = 1
    matrix[0][5] = MODULUS - 1
    matrix[0][9] = 5
    matrix[0][11] = 1
    for row in range(1, 6):
        matrix[row][row - 1] = 1
    matrix[6][6] = 2
    for row in range(7, 10):
        matrix[row][row - 1] = 1
    matrix[10][10] = 1
    for column in range(SIZE):
        matrix[10][column] = (
            matrix[10][column] + matrix[0][column]
        ) % MODULUS
    matrix[11][11] = 1
    return matrix


def polygon_count(index: int) -> int:
    if index - 1 <= 5:
        bad = sum(INITIAL_BAD[:index])
    else:
        state = [
            20, 11, 6, 4, 2, 1,
            32, 16, 8, 4,
            sum(INITIAL_BAD), 1,
        ]
        matrix = transition_matrix()
        exponent = index - 6
        while exponent:
            if exponent & 1:
                state = [
                    sum(
                        matrix[row][column] * state[column]
                        for column in range(SIZE)
                    ) % MODULUS
                    for row in range(SIZE)
                ]
            matrix = matrix_multiply(matrix, matrix)
            exponent //= 2
        bad = state[10]
    return (pow(2, index, MODULUS) - 1 - bad) % MODULUS


if __name__ == "__main__":
    print(f"{polygon_count(10 ** 18):09d}")
