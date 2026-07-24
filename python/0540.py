"""
Project Euler Problem 540: Counting Primitive Pythagorean Triples
https://projecteuler.net/problem=540

Find P(3141592653589793).

Answer: 500000000002845
"""

from numba import njit


@njit
def integer_square_root(n):
    root = int(n**0.5)
    while (root + 1) * (root + 1) <= n:
        root += 1
    while root * root > n:
        root -= 1
    return root


@njit
def integer_cube_root(n):
    root = int(n ** (1 / 3))
    while (root + 1) ** 3 <= n:
        root += 1
    while root**3 > n:
        root -= 1
    return root


@njit
def odd_divisors_through(n):
    return (n - 1) // 2 if n >= 3 else 0


@njit
def opposite_parity_pairs(limit):
    if limit < 5:
        return 0
    full = (1 + integer_square_root(2 * limit - 1)) // 2
    while (full + 1) ** 2 + full**2 <= limit:
        full += 1
    while full**2 + (full - 1) ** 2 > limit:
        full -= 1
    half = full // 2
    total = half * half
    m = 2 * half + 1
    if m * m > limit:
        return total
    height = integer_square_root(limit - m * m)
    while m * m + 1 <= limit:
        remainder = limit - m * m
        while height * height > remainder:
            height -= 1
        maximum = min(height, m - 1)
        total += maximum // 2 if m & 1 else (maximum + 1) // 2
        m += 1
    return total


@njit
def small_primitive_counts(limit):
    counts = [0] * (limit + 1)
    for value in range(1, limit + 1):
        total = opposite_parity_pairs(value)
        maximum = integer_square_root(value)
        split = integer_cube_root(value)
        divisor = 3
        while divisor <= min(maximum, split):
            total -= counts[value // (divisor * divisor)]
            divisor += 2
        if divisor <= maximum:
            for quotient in range(1, value // (divisor * divisor) + 1):
                high = odd_divisors_through(integer_square_root(value // quotient))
                low = odd_divisors_through(
                    integer_square_root(value // (quotient + 1))
                )
                total -= (high - low) * counts[quotient]
        counts[value] = total
    return counts


@njit
def primitive_triples(limit):
    if limit < 5:
        return 0
    cube = integer_cube_root(limit)
    small = small_primitive_counts(cube)
    tail = [0] * (cube + 1)
    maximum = integer_square_root(limit // 5)
    for divisor in range(1, cube + 1, 2):
        multiple = (cube // divisor + 1) * divisor
        if multiple % 2 == 0:
            multiple += divisor
        while multiple <= maximum:
            tail[divisor] += small[limit // (multiple * multiple)]
            multiple += 2 * divisor
    transformed = [0] * (cube + 1)
    for divisor in range(cube if cube & 1 else cube - 1, 0, -2):
        total = opposite_parity_pairs(limit // (divisor * divisor))
        multiple = 3 * divisor
        while multiple <= cube:
            total -= transformed[multiple]
            multiple += 2 * divisor
        transformed[divisor] = total - tail[divisor]
    return transformed[1]


if __name__ == "__main__":
    assert primitive_triples(20) == 3
    assert primitive_triples(50) == 7
    assert primitive_triples(10**6) == 159139
    print(primitive_triples(3141592653589793))
