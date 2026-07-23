"""
Project Euler Problem 276: Primitive Triangles
https://projecteuler.net/problem=276

Count primitive integer-sided triangles with perimeter at most 10,000,000.

Answer: 5777137137739632912
"""
from array import array


REMAINDER_PREFIX = (0, 7, 17, 20, 30, 37, 43)


def _quadratic_sum(length: int) -> int:
    if length <= 0:
        return 0
    square_sum = length * (length + 1) * (2 * length + 1) // 6
    cycles, remainder = divmod(length, 6)
    remainder_sum = cycles * 43 + REMAINDER_PREFIX[remainder]
    return (square_sum + 6 * length - remainder_sum) // 12


def triangle_count(limit: int) -> int:
    """Return the number of integer triangles with perimeter at most limit."""
    return _quadratic_sum(limit // 2) + _quadratic_sum((limit + 1) // 2 + 1)


def mobius_prefix(limit: int) -> array:
    mobius = array("b", [0]) * (limit + 1)
    mobius[1] = 1
    composite = bytearray(limit + 1)
    primes = []
    for value in range(2, limit + 1):
        if not composite[value]:
            primes.append(value)
            mobius[value] = -1
        for prime in primes:
            product = value * prime
            if product > limit:
                break
            composite[product] = 1
            if value % prime == 0:
                mobius[product] = 0
                break
            mobius[product] = -mobius[value]

    prefix = array("i", [0]) * (limit + 1)
    running = 0
    for value in range(1, limit + 1):
        running += mobius[value]
        prefix[value] = running
    return prefix


def primitive_triangle_count(limit: int) -> int:
    # Every triangle is a unique integer scaling of a primitive triangle, so
    # Mobius inversion extracts the primitive count from triangle_count.
    prefix = mobius_prefix(limit)
    total = 0
    left = 1
    while left <= limit:
        quotient = limit // left
        right = limit // quotient
        total += (prefix[right] - prefix[left - 1]) * triangle_count(quotient)
        left = right + 1
    return total


if __name__ == "__main__":
    print(primitive_triangle_count(10_000_000))
