"""
Project Euler Problem 356: Largest Roots of Cubic Polynomials
https://projecteuler.net/problem=356

Find the last eight digits of sum floor(a_i^987654321).

Answer: 28010159
"""


MODULUS = 10 ** 8
EXPONENT = 987_654_321


def matrix_multiply(first: list[list[int]],
                    second: list[list[int]]) -> list[list[int]]:
    return [[
        sum(first[row][k] * second[k][column] for k in range(3))
        % MODULUS
        for column in range(3)
    ] for row in range(3)]


def matrix_power(matrix: list[list[int]],
                 exponent: int) -> list[list[int]]:
    result = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    while exponent:
        if exponent & 1:
            result = matrix_multiply(result, matrix)
        matrix = matrix_multiply(matrix, matrix)
        exponent //= 2
    return result


def root_power_sum(index: int, exponent: int) -> int:
    coefficient = pow(2, index, MODULUS)
    if exponent == 0:
        return 3
    if exponent == 1:
        return coefficient
    if exponent == 2:
        return coefficient * coefficient % MODULUS

    transition = [
        [coefficient, 0, -index % MODULUS],
        [1, 0, 0],
        [0, 1, 0],
    ]
    powered = matrix_power(transition, exponent - 2)
    initial = [
        coefficient * coefficient % MODULUS,
        coefficient,
        3,
    ]
    return sum(
        powered[0][position] * initial[position]
        for position in range(3)
    ) % MODULUS


def largest_root_floor_sum() -> int:
    return sum(
        root_power_sum(index, EXPONENT) - 1
        for index in range(1, 31)
    ) % MODULUS


if __name__ == "__main__":
    print(f"{largest_root_floor_sum():08d}")
