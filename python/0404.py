"""
Project Euler Problem 404: Crisscross Ellipses
https://projecteuler.net/problem=404

Find C(10^17).

Answer: 1199215615081353
"""

from numba import njit


@njit
def greatest_common_divisor(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


@njit(cache=True)
def canonical_triplet_count(limit: int) -> int:
    maximum_m = int((2 * limit) ** 0.25) + 1
    while (maximum_m + 1) ** 4 <= 2 * limit:
        maximum_m += 1
    while maximum_m ** 4 > 2 * limit:
        maximum_m -= 1
    maximum_m += 1
    total = 0
    for m in range(1, maximum_m + 1):
        square_m = m * m
        start = -(m // 3)
        if m % 3 == 0:
            start += 1
        for n in range(start, 0):
            if m & 1 and n & 1:
                continue
            if (m - 2 * n) % 5 == 0:
                continue
            if greatest_common_divisor(m, -n) != 1:
                continue
            square_n = n * n
            product = m * n
            first = square_m - square_n - 4 * product
            second = square_m - square_n + product
            primitive_a = first * second
            if primitive_a <= limit:
                total += limit // primitive_a
        for n in range(m // 2 + 1, m):
            if m & 1 and n & 1:
                continue
            if (m - 2 * n) % 5 == 0:
                continue
            if greatest_common_divisor(m, n) != 1:
                continue
            square_n = n * n
            product = m * n
            first = square_n + 4 * product - square_m
            second = square_m - square_n + product
            primitive_a = first * second
            if primitive_a <= limit:
                total += limit // primitive_a
    return total


if __name__ == "__main__":
    assert canonical_triplet_count(10 ** 3) == 7
    assert canonical_triplet_count(10 ** 4) == 106
    assert canonical_triplet_count(10 ** 6) == 11845
    print(canonical_triplet_count(10 ** 17))
