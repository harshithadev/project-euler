"""
Project Euler Problem 332: Spherical Triangles
https://projecteuler.net/problem=332

Find the sum of A(r) for 1 <= r <= 50.

Answer: 2717.751525
"""

from array import array
from math import atan2, floor, gcd, isqrt, pi, tan


def lattice_points(radius: int) -> list[tuple[int, int, int]]:
    squared_radius = radius * radius
    points = set()
    for x in range(-radius, radius + 1):
        for y in range(-radius, radius + 1):
            z_squared = squared_radius - x * x - y * y
            if z_squared < 0:
                continue
            z = isqrt(z_squared)
            if z * z == z_squared:
                points.add((x, y, z))
                points.add((x, y, -z))
    return list(points)


def smallest_spherical_triangle(radius: int) -> float:
    points = lattice_points(radius)
    count = len(points)
    xs = array("h", (point[0] for point in points))
    ys = array("h", (point[1] for point in points))
    zs = array("h", (point[2] for point in points))

    dots = array("h", [0]) * (count * count)
    for first in range(count):
        row = first * count
        for second in range(first, count):
            dot = (
                xs[first] * xs[second]
                + ys[first] * ys[second]
                + zs[first] * zs[second]
            )
            dots[row + second] = dot
            dots[second * count + first] = dot

    radius_squared = radius * radius
    radius_cubed = radius_squared * radius
    inverse_squared = 1.0 / radius_squared
    inverse_cubed = 1.0 / radius_cubed
    best = pi * radius_squared / 2
    determinant_limit = floor(
        4 * radius_cubed
        * tan(best / (2 * radius_squared))
        + 1e-12
    )

    for first in range(count - 2):
        first_row = first * count
        for second in range(first + 1, count - 1):
            cross_x = (
                ys[first] * zs[second]
                - zs[first] * ys[second]
            )
            cross_y = (
                zs[first] * xs[second]
                - xs[first] * zs[second]
            )
            cross_z = (
                xs[first] * ys[second]
                - ys[first] * xs[second]
            )
            divisor = gcd(
                abs(cross_x),
                gcd(abs(cross_y), abs(cross_z)),
            )
            if divisor == 0 or divisor > determinant_limit:
                continue

            second_row = second * count
            dot_pair = dots[first_row + second]
            for third in range(second + 1, count):
                determinant = abs(
                    cross_x * xs[third]
                    + cross_y * ys[third]
                    + cross_z * zs[third]
                )
                if determinant == 0 or determinant > determinant_limit:
                    continue
                denominator = 1.0 + (
                    dot_pair
                    + dots[second_row + third]
                    + dots[first_row + third]
                ) * inverse_squared
                area = (
                    2
                    * atan2(determinant * inverse_cubed, denominator)
                    * radius_squared
                )
                if area < best:
                    best = area
                    determinant_limit = max(
                        1,
                        floor(
                            4 * radius_cubed
                            * tan(best / (2 * radius_squared))
                            + 1e-12
                        ),
                    )
    return best


def spherical_triangle_sum(limit: int) -> float:
    return sum(
        smallest_spherical_triangle(radius)
        for radius in range(1, limit + 1)
    )


if __name__ == "__main__":
    print(f"{spherical_triangle_sum(50):.6f}")
