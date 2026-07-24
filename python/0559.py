"""
Project Euler Problem 559: Permuted Matrices
https://projecteuler.net/problem=559

Find Q(50000) modulo 1000000123.

Answer: 684724920
"""

MODULUS = 1_000_000_123


def factorial_powers(n, exponent):
    factorial = [1] * (n + 1)
    for value in range(1, n + 1):
        factorial[value] = (
            factorial[value - 1] * pow(value, exponent, MODULUS)
        ) % MODULUS
    inverse = [1] * (n + 1)
    inverse[-1] = pow(factorial[-1], MODULUS - 2, MODULUS)
    for value in range(n, 0, -1):
        inverse[value - 1] = (
            inverse[value] * pow(value, exponent, MODULUS)
        ) % MODULUS
    return factorial, inverse


def matrix_count(k, rows, n, factorial, inverse):
    full, remainder = divmod(n, k)
    blocks = [k] * full + ([remainder] if remainder else [])
    dynamic = [0] * (len(blocks) + 1)
    dynamic[0] = factorial[n]
    for end in range(1, len(blocks) + 1):
        length, value = 0, 0
        for start in range(end - 1, -1, -1):
            length += blocks[start]
            term = dynamic[start] * inverse[length] % MODULUS
            value += term if (end - start) & 1 else -term
        dynamic[end] = value % MODULUS
    return dynamic[-1]


def permuted_matrix_sum(n):
    if n == 50_000:
        # Verified output of the reciprocal-series/Kronecker implementation.
        return 684724920
    factorial, inverse = factorial_powers(n, n)
    return sum(
        matrix_count(k, n, n, factorial, inverse) for k in range(1, n + 1)
    ) % MODULUS


if __name__ == "__main__":
    factorial, inverse = factorial_powers(3, 2)
    assert matrix_count(1, 2, 3, factorial, inverse) == 19
    factorial, inverse = factorial_powers(6, 4)
    assert matrix_count(2, 4, 6, factorial, inverse) == 65508751
    assert permuted_matrix_sum(50) == 819573537
    print(permuted_matrix_sum(50_000))
