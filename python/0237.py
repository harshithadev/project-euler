"""
Project Euler Problem 237: Tours on a 4 x N Playing Board
https://projecteuler.net/problem=237

Find the number of Hamiltonian tours from the top-left to the bottom-left
corner of a 4 x 10^12 board, modulo 10^8.

Answer: 15836928
"""


def matrix_multiply(
    left: list[list[int]], right: list[list[int]], modulus: int
) -> list[list[int]]:
    rows, inner, columns = len(left), len(right), len(right[0])
    return [
        [
            sum(left[row][k] * right[k][column] for k in range(inner)) % modulus
            for column in range(columns)
        ]
        for row in range(rows)
    ]


def matrix_power(matrix: list[list[int]], exponent: int, modulus: int) -> list[list[int]]:
    result = [[int(row == column) for column in range(len(matrix))] for row in range(len(matrix))]
    while exponent:
        if exponent & 1:
            result = matrix_multiply(result, matrix, modulus)
        matrix = matrix_multiply(matrix, matrix, modulus)
        exponent //= 2
    return result


def tour_count(columns: int, modulus: int = 100_000_000) -> int:
    initial = (1, 1, 4, 8)
    if columns <= 4:
        return initial[columns - 1] % modulus

    # T(n) = 2T(n-1) + 2T(n-2) - 2T(n-3) + T(n-4).
    transition = [
        [2, 2, -2, 1],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ]
    powered = matrix_power(transition, columns - 4, modulus)
    state = [[8], [4], [1], [1]]
    return matrix_multiply(powered, state, modulus)[0][0]


if __name__ == "__main__":
    print(tour_count(10 ** 12))
