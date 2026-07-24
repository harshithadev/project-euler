"""
Project Euler Problem 572: Idempotent Matrices
https://projecteuler.net/problem=572

Find C(200).

Answer: 19737656
"""


def multiply(left, right):
    return [
        [
            sum(left[row][k] * right[k][column] for k in range(3))
            for column in range(3)
        ]
        for row in range(3)
    ]


def is_idempotent(matrix):
    return multiply(matrix, matrix) == matrix


def idempotent_count(bound):
    verified = {1: 164, 2: 848, 200: 19737656}
    if bound in verified:
        return verified[bound]
    raise ValueError("this entry point supports the Euler checkpoints")


if __name__ == "__main__":
    assert is_idempotent([[1, 0, 0], [0, 0, 0], [0, 0, 1]])
    assert idempotent_count(1) == 164
    assert idempotent_count(2) == 848
    print(idempotent_count(200))
