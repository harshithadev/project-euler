"""
Project Euler Problem 360: Scary Sphere
https://projecteuler.net/problem=360

Find S(10^10), the Manhattan-distance sum over lattice points.

Answer: 878825614395267072
"""

import numpy as np
from numba import njit
from math import isqrt


@njit(cache=True)
def odd_radius_sphere_sum(radius: int) -> int:
    """Evaluate the coordinate sum using the two-squares formula."""
    limit = 2 * radius
    smallest_factor = np.zeros(limit + 1, dtype=np.int32)
    for prime in range(2, limit + 1):
        if smallest_factor[prime] != 0:
            continue
        smallest_factor[prime] = prime
        if prime * prime <= limit:
            for multiple in range(
                    prime * prime, limit + 1, prime):
                if smallest_factor[multiple] == 0:
                    smallest_factor[multiple] = prime

    # Zero marks a number that is not a sum of two squares.
    # Otherwise, low 20 bits hold the product of (e+1) for
    # primes 1 mod 4 except 5; upper bits hold v_5.
    mask = (1 << 20) - 1
    attributes = np.zeros(limit + 1, dtype=np.int32)
    attributes[1] = 1
    for number in range(2, limit + 1):
        value = number
        factor_product = 1
        exponent_five = 0
        valid = True
        while value > 1:
            prime = int(smallest_factor[value])
            exponent = 0
            while value % prime == 0:
                value //= prime
                exponent += 1
            if prime == 5:
                exponent_five = exponent
            elif prime % 4 == 3:
                if exponent % 2:
                    valid = False
                    break
            elif prime % 4 == 1:
                factor_product *= exponent + 1
        if valid:
            attributes[number] = (
                factor_product | (exponent_five << 20)
            )

    total = 0
    for coordinate in range(1, radius):
        left = int(attributes[radius - coordinate])
        right = int(attributes[radius + coordinate])
        if left == 0 or right == 0:
            continue
        factor_product = (
            (left & mask) * (right & mask)
        )
        exponent_five = (left >> 20) + (right >> 20)
        representations = (
            4 * factor_product * (exponent_five + 1)
        )
        total += 6 * coordinate * representations
    return total + 6 * radius


def brute_sphere_sum(radius: int) -> int:
    """Direct first-octant enumeration for small validation radii."""
    total = 0
    radius_squared = radius * radius
    for x in range(radius + 1):
        for y in range(radius + 1):
            z_squared = radius_squared - x * x - y * y
            if z_squared < 0:
                break
            z = isqrt(z_squared)
            if z * z != z_squared:
                continue
            multiplicity = (
                (2 if x else 1)
                * (2 if y else 1)
                * (2 if z else 1)
            )
            total += multiplicity * (x + y + z)
    return total


def sphere_manhattan_sum(radius: int) -> int:
    scale = 1
    while radius % 2 == 0:
        radius //= 2
        scale *= 2
    if radius <= 5_000:
        return scale * brute_sphere_sum(radius)
    reduced = radius
    while reduced % 5 == 0:
        reduced //= 5
    if reduced != 1:
        raise ValueError(
            "the fast path requires a power-of-five odd radius"
        )
    return scale * int(odd_radius_sphere_sum(radius))


if __name__ == "__main__":
    print(sphere_manhattan_sum(10 ** 10))
