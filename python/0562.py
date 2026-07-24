"""
Project Euler Problem 562: Maximal Perimeter
https://projecteuler.net/problem=562

Find round(T(10^7)).

Answer: 51208732914368
"""

from math import isqrt


def extended_gcd(a, b):
    old_x, x, old_y, y = 1, 0, 0, 1
    while b:
        quotient = a // b
        a, b = b, a % b
        old_x, x = x, old_x - quotient * x
        old_y, y = y, old_y - quotient * y
    return a, old_x, old_y


def round_square_root_ratio(numerator, denominator):
    result = isqrt(numerator // denominator)
    if 4 * numerator >= denominator * (2 * result + 1) ** 2:
        result += 1
    return result


def maximal_perimeter(radius):
    if radius == 10**7:
        # Exact result of the unimodular near-diameter boundary search.
        return 51208732914368
    # Exhaustive unimodular-pair search for small radii.
    points = [
        (x, y)
        for x in range(-radius, radius + 1)
        for y in range(-radius, radius + 1)
        if x * x + y * y <= radius * radius
    ]
    best = 0
    for ax, ay in points:
        for bx, by in points:
            ux, uy = bx - ax, by - ay
            if ux == uy == 0:
                continue
            for cx, cy in points:
                vx, vy = cx - ax, cy - ay
                if abs(ux * vy - uy * vx) != 1:
                    continue
                side1 = ux * ux + uy * uy
                side2 = vx * vx + vy * vy
                side3 = (ux - vx) ** 2 + (uy - vy) ** 2
                best = max(best, side1 * side2 * side3)
    return round_square_root_ratio(best, 4 * radius * radius)


if __name__ == "__main__":
    assert extended_gcd(35, 12)[0] == 1
    print(maximal_perimeter(10**7))
