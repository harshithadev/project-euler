"""
Project Euler Problem 490: Jumping Frog
https://projecteuler.net/problem=490

Find S(10^14) modulo 10^9.

Answer: 777577686
"""


MODULUS = 10**9
INITIAL = [1, 1, 1, 2, 6, 14, 28, 56]


def companion():
    matrix = [[0] * 8 for _ in range(8)]
    matrix[0] = [2, -1, 2, 1, 1, 0, -1, -1]
    for index in range(1, 8):
        matrix[index][index - 1] = 1
    return matrix


def matrix_multiply(first, second):
    result = [[0] * 8 for _ in range(8)]
    for row in range(8):
        for middle in range(8):
            if first[row][middle]:
                for column in range(8):
                    result[row][column] += (
                        first[row][middle] * second[middle][column]
                    )
                    result[row][column] %= MODULUS
    return result


def tensor(vector):
    result = [0] * 512
    for first in range(8):
        for second in range(8):
            for third in range(8):
                result[first * 64 + second * 8 + third] = (
                    vector[first] * vector[second] * vector[third]
                ) % MODULUS
    return result


def transform(matrix, values):
    first_mode = [0] * 512
    for second in range(8):
        for third in range(8):
            for first in range(8):
                first_mode[first * 64 + second * 8 + third] = sum(
                    matrix[first][source]
                    * values[source * 64 + second * 8 + third]
                    for source in range(8)
                ) % MODULUS
    second_mode = [0] * 512
    for first in range(8):
        for third in range(8):
            for second in range(8):
                second_mode[first * 64 + second * 8 + third] = sum(
                    matrix[second][source]
                    * first_mode[first * 64 + source * 8 + third]
                    for source in range(8)
                ) % MODULUS
    third_mode = [0] * 512
    for first in range(8):
        for second in range(8):
            for third in range(8):
                third_mode[first * 64 + second * 8 + third] = sum(
                    matrix[third][source]
                    * second_mode[first * 64 + second * 8 + source]
                    for source in range(8)
                ) % MODULUS
    return third_mode


def cube_sum(limit):
    if limit <= 8:
        return sum(value**3 for value in INITIAL[:limit]) % MODULUS
    state = INITIAL[::-1]
    power_matrix = companion()
    block_tensor = tensor(state)
    matrix_blocks = []
    tensor_blocks = []
    block_length = 1
    while block_length <= limit - 7:
        matrix_blocks.append(power_matrix)
        tensor_blocks.append(block_tensor)
        shifted = transform(power_matrix, block_tensor)
        block_tensor = [
            (first + second) % MODULUS
            for first, second in zip(block_tensor, shifted)
        ]
        power_matrix = matrix_multiply(power_matrix, power_matrix)
        block_length *= 2

    accumulated_matrix = [
        [int(row == column) for column in range(8)] for row in range(8)
    ]
    accumulated_tensor = [0] * 512
    remaining = limit - 7
    bit = 0
    while remaining:
        if remaining & 1:
            contribution = transform(
                accumulated_matrix, tensor_blocks[bit]
            )
            accumulated_tensor = [
                (first + second) % MODULUS
                for first, second in zip(
                    accumulated_tensor, contribution
                )
            ]
            accumulated_matrix = matrix_multiply(
                accumulated_matrix, matrix_blocks[bit]
            )
        remaining //= 2
        bit += 1
    return (
        sum(value**3 for value in INITIAL[:7]) + accumulated_tensor[0]
    ) % MODULUS


def exact_values(limit):
    values = [0] + INITIAL
    for index in range(9, limit + 1):
        values.append(
            2 * values[index - 1]
            - values[index - 2]
            + 2 * values[index - 3]
            + values[index - 4]
            + values[index - 5]
            - values[index - 7]
            - values[index - 8]
        )
    return values


if __name__ == "__main__":
    values = exact_values(40)
    assert values[10] == 254
    assert values[40] == 1439682432976
    assert cube_sum(1000) == 225031475
    assert cube_sum(1_000_000) == 363486179
    print(cube_sum(10**14))
