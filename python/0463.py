"""
Project Euler Problem 463: A Weird Recurrence Relation
https://projecteuler.net/problem=463

Find S(3^37) modulo 10^9.

Answer: 808981553
"""


MODULUS = 10**9
ZERO_TRANSITION = ((1, 0), (-1, 2))
ONE_TRANSITION = ((0, 1), (-2, 3))
SUM_TRANSITION = ((1, 1), (-3, 5))


def multiply(first, second):
    return tuple(
        tuple(
            sum(first[row][middle] * second[middle][column] for middle in range(2))
            % MODULUS
            for column in range(2)
        )
        for row in range(2)
    )


def matrix_power(matrix, exponent):
    result = ((1, 0), (0, 1))
    while exponent:
        if exponent & 1:
            result = multiply(result, matrix)
        matrix = multiply(matrix, matrix)
        exponent //= 2
    return result


def state(number):
    first, odd = 1, 3
    for bit in bin(number)[3:]:
        if bit == "0":
            first, odd = first, (-first + 2 * odd) % MODULUS
        else:
            first, odd = odd, (-2 * first + 3 * odd) % MODULUS
    return first, odd


def block_sum(prefix, power):
    first, odd = state(prefix)
    matrix = matrix_power(SUM_TRANSITION, power)
    return (matrix[0][0] * first + matrix[0][1] * odd) % MODULUS


def sequence_sum(limit):
    total = 0
    position = 1
    while position <= limit:
        remaining = limit - position + 1
        trailing_zeroes = (position & -position).bit_length() - 1
        power = min(trailing_zeroes, remaining.bit_length() - 1)
        total += block_sum(position >> power, power)
        total %= MODULUS
        position += 1 << power
    return total


if __name__ == "__main__":
    assert state(1)[0] == 1
    assert state(3)[0] == 3
    assert sequence_sum(8) == 22
    assert sequence_sum(100) == 3604
    print(f"{sequence_sum(3**37):09d}")
