"""
Project Euler Problem 210: Obtuse Angled Triangles
https://projecteuler.net/problem=210

Find N(1,000,000,000).

Answer: 1598174770174689458
"""
from math import isqrt

import numpy as np


def interior_circle_points(radius_parameter: int) -> int:
    """Count the parity-restricted lattice points inside the diameter circle."""
    if radius_parameter % 2:
        # This branch is only needed for small odd parameters such as N(4).
        squared_limit = radius_parameter * radius_parameter - 1
        total = 0
        for horizontal in range(-radius_parameter + 1, radius_parameter):
            vertical_limit = isqrt(squared_limit - horizontal * horizontal)
            parity = (horizontal - radius_parameter) & 1
            if parity == 0:
                total += 2 * (vertical_limit // 2) + 1
            else:
                total += 2 * ((vertical_limit + 1) // 2)
        return total

    # With an even parameter, a parity-preserving rotation maps the points
    # to all integer points p^2+q^2 <= (a^2-1)/2.
    squared_limit = (radius_parameter * radius_parameter - 1) // 2
    coordinate_limit = isqrt(squared_limit)
    ordinate_sum = 0
    chunk_size = 2_000_000
    for start in range(0, coordinate_limit + 1, chunk_size):
        coordinates = np.arange(
            start, min(start + chunk_size, coordinate_limit + 1), dtype=np.int64
        )
        remainders = squared_limit - coordinates * coordinates
        ordinates = np.sqrt(remainders).astype(np.int64)
        ordinates += (ordinates + 1) * (ordinates + 1) <= remainders
        ordinates -= ordinates * ordinates > remainders
        ordinate_sum += int(ordinates.sum())
    return 1 + 4 * ordinate_sum


def obtuse_triangle_count(radius: int) -> int:
    if radius % 4:
        raise ValueError("radius must be divisible by four")

    parameter = radius // 4
    half_plane_points = 3 * radius * radius // 2 + 3 * radius // 4
    circle_points = interior_circle_points(parameter)
    collinear_points = radius - 1
    return half_plane_points + circle_points - collinear_points


if __name__ == "__main__":
    print(obtuse_triangle_count(1_000_000_000))
