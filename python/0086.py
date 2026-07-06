"""
Project Euler Problem 86: Cuboid Route
https://projecteuler.net/problem=86

Find the least M such that the number of cuboids with integer shortest
surface path and dimensions up to M x M x M first exceeds one million.

Answer: 1818
"""
from math import isqrt


def least_m(target: int) -> int:
    """Unfold the cuboid: shortest path = sqrt(a^2 + (b+c)^2) with a the
    longest edge. For each a, count integer hypotenuses over s = b+c in
    2..2a, adding the number of valid (b, c) splits per s."""
    count = 0
    a = 0
    while count <= target:
        a += 1
        for s in range(2, 2 * a + 1):
            d = a * a + s * s
            r = isqrt(d)
            if r * r == d:
                # b ranges over max(1, s-a)..s//2
                count += s // 2 - max(1, s - a) + 1
    return a


if __name__ == "__main__":
    print(least_m(1_000_000))
