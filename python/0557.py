"""
Project Euler Problem 557: Cutting Triangles
https://projecteuler.net/problem=557

Find S(10000).

Answer: 2699929328
"""

from numba import njit


@njit
def gcd(left, right):
    while right:
        left, right = right, left % right
    return left


@njit
def integer_square_root(n):
    root = int(n**0.5)
    while (root + 1) ** 2 <= n:
        root += 1
    while root * root > n:
        root -= 1
    return root


@njit
def cutting_triangle_sum(limit):
    total = 0
    for combined in range(3, 2 * limit + 1):
        minimum_a = max(1, combined - limit)
        maximum_a = (combined - 3) // 2
        for a in range(minimum_a, maximum_a + 1):
            common = gcd(combined, a * a)
            if common == 1:
                continue
            step = combined // common
            maximum_k = (combined - 2 * a - 2) // step
            base_product = a * a // common
            for multiplier in range(1, maximum_k + 1):
                side_sum = combined - 2 * a - step * multiplier
                discriminant = (
                    side_sum * side_sum - 4 * base_product * multiplier
                )
                if discriminant < 0:
                    continue
                root = integer_square_root(discriminant)
                if root * root == discriminant and (side_sum - root) % 2 == 0:
                    if side_sum > root:
                        total += combined - a
    return total


if __name__ == "__main__":
    assert cutting_triangle_sum(20) == 259
    print(cutting_triangle_sum(10_000))
