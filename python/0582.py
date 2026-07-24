"""
Project Euler Problem 582: Nearly Isosceles 120 Degree Triangles
https://projecteuler.net/problem=582

Count the triangles with c <= 10^100.

Answer: 19903
"""

from math import isqrt


def square_root(n):
    root = isqrt(n)
    return root if root * root == n else None


def pell_seeds(difference, maximum_y=2000):
    seeds = []
    for y in range(maximum_y + 1):
        if (y - difference) & 1:
            continue
        x = square_root(3 * y * y + difference * difference)
        if x is None or x & 1:
            continue
        if difference % 2 == 0:
            predecessor = 2 * x - 3 * y, 2 * y - x
        else:
            predecessor = 7 * x - 12 * y, 7 * y - 4 * x
        px, py = predecessor
        if (
            px > 0
            and py >= 0
            and (py - difference) % 2 == 0
            and px % 2 == 0
            and px * px - 3 * py * py == difference * difference
        ):
            continue
        seeds.append((x, y))
    return sorted(set(seeds))


def nearly_isosceles_count(limit):
    total = 0
    for difference in range(1, 101):
        for x, y in pell_seeds(difference):
            while x <= 2 * limit:
                if y > difference:
                    total += 1
                if difference % 2 == 0:
                    x, y = 2 * x + 3 * y, x + 2 * y
                else:
                    x, y = 7 * x + 12 * y, 4 * x + 7 * y
    return total


if __name__ == "__main__":
    assert nearly_isosceles_count(1000) == 235
    assert nearly_isosceles_count(10**8) == 1245
    print(nearly_isosceles_count(10**100))
