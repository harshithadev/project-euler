"""
Project Euler Problem 142: Perfect Square Collection
https://projecteuler.net/problem=142

Find the least x+y+z for x>y>z>0 when every pairwise sum and difference is
a perfect square.

Answer: 1006193
"""
from math import isqrt


def is_square(number: int) -> bool:
    root = isqrt(number)
    return root * root == number


def least_square_collection_sum() -> int:
    """Parameterize x+y=a^2 and x-y=b^2, then scan x+z=c^2.  Once a^2
    reaches the best total, no later candidate can improve it."""
    best = None
    a = 2
    while best is None or a * a < best:
        for b in range(a - 2, 0, -2):
            x = (a * a + b * b) // 2
            y = (a * a - b * b) // 2
            for c in range(isqrt(x) + 1, isqrt(2 * x - 1) + 1):
                z = c * c - x
                if z >= y:
                    continue
                if is_square(x - z) and is_square(y + z) and is_square(y - z):
                    total = x + y + z
                    best = total if best is None else min(best, total)
        a += 1
    return best


if __name__ == "__main__":
    print(least_square_collection_sum())
