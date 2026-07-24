"""
Project Euler Problem 509: Divisor Nim
https://projecteuler.net/problem=509

Find S(123456787654321) modulo 1234567890.

Answer: 151725678
"""


def winning_positions(limit, modulus=None):
    size = 1 << ((limit.bit_length() - 1).bit_length())
    counts = [0] * size
    for exponent in range(limit.bit_length()):
        counts[exponent] = (
            (limit >> exponent) - (limit >> (exponent + 1))
        )
    losing = sum(
        counts[first] * counts[second] * counts[first ^ second]
        for first in range(size)
        for second in range(size)
    )
    result = limit**3 - losing
    return result if modulus is None else result % modulus


if __name__ == "__main__":
    assert winning_positions(10) == 692
    assert winning_positions(100) == 735494
    print(winning_positions(123456787654321, 1234567890))
