"""
Project Euler Problem 195: Inscribed Circles of Triangles with One Angle of 60 Degrees
https://projecteuler.net/problem=195

Find T(1,053,779), the number of such integer-sided triangles whose
incircle radius does not exceed 1,053,779.

Answer: 75085391
"""
from math import gcd, isqrt


def triangle_count(max_radius: int) -> int:
    """Count integer-sided 60-degree triangles up to an inradius bound."""
    max_product = isqrt(12 * max_radius * max_radius)
    total = 0

    for m in range(2, max_product + 1):
        for n in range(1, min(m - 1, max_product // m) + 1):
            if gcd(m, n) != 1:
                continue

            a = m * (m + 2 * n)
            b = n * (n + 2 * m)
            c = m * m + m * n + n * n
            common = gcd(gcd(a, b), c)

            # The primitive triangle has inradius sqrt(3)mn/(2*common).
            # Rationalize the bound and take its floor using integers only.
            scaled_bound = 2 * max_radius * common
            numerator = isqrt(3 * scaled_bound * scaled_bound)
            total += numerator // (3 * m * n)

    return total


if __name__ == "__main__":
    print(triangle_count(1_053_779))
