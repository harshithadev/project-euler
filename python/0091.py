"""
Project Euler Problem 91: Right Triangles with Integer Coordinates
https://projecteuler.net/problem=91

Count right triangles OPQ whose vertices have integer coordinates from 0 to
50 inclusive, with O fixed at the origin.

Answer: 14234
"""
from math import gcd


def right_triangle_count(limit: int) -> int:
    """Count the 3*n^2 axis-aligned cases, then use each interior point's
    primitive perpendicular vector to count valid endpoints in O(n^2)."""
    total = 3 * limit * limit
    for x in range(1, limit + 1):
        for y in range(1, limit + 1):
            divisor = gcd(x, y)
            dx, dy = x // divisor, y // divisor
            total += min(x // dy, (limit - y) // dx)
            total += min((limit - x) // dy, y // dx)
    return total


if __name__ == "__main__":
    print(right_triangle_count(50))
