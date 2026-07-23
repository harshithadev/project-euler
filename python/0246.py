"""
Project Euler Problem 246: Tangents to an Ellipse
https://projecteuler.net/problem=246

Count lattice points outside the given ellipse from which its two tangents
make an angle greater than 45 degrees.

Answer: 810834388
"""
from math import isqrt


def tangent_angle_lattice_points(semi_major: int, semi_minor_squared: int) -> int:
    major_squared = semi_major * semi_major
    minor_squared = semi_minor_squared
    search_bound = 2 * (semi_major + isqrt(minor_squared) + 1)

    def is_valid(x: int, y: int) -> bool:
        x_squared, y_squared = x * x, y * y
        tangent_discriminant = (
            minor_squared * x_squared
            + major_squared * y_squared
            - major_squared * minor_squared
        )
        if tangent_discriminant <= 0:
            return False
        dot_term = (
            x_squared + y_squared - major_squared - minor_squared
        )
        return dot_term <= 0 or dot_term * dot_term < 4 * tangent_discriminant

    total = 0
    for x in range(search_bound + 1):
        lower, upper = 0, search_bound
        while lower < upper:
            middle = (lower + upper) // 2
            if (
                minor_squared * x * x + major_squared * middle * middle
                > major_squared * minor_squared
            ):
                upper = middle
            else:
                lower = middle + 1
        first_y = lower
        if not is_valid(x, first_y):
            continue

        lower, upper = first_y, search_bound
        while lower < upper:
            middle = (lower + upper + 1) // 2
            if is_valid(x, middle):
                lower = middle
            else:
                upper = middle - 1
        last_y = lower

        y_count = 2 * (last_y - first_y + 1) if first_y else 2 * last_y + 1
        total += y_count if x == 0 else 2 * y_count
    return total


if __name__ == "__main__":
    # The foci are 10,000 apart and their distance sum is 15,000, so
    # a=7,500 and b^2=a^2-5,000^2=31,250,000.
    print(tangent_angle_lattice_points(7500, 31_250_000))
