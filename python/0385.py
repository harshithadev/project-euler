"""
Project Euler Problem 385: Ellipses Inside Triangles
https://projecteuler.net/problem=385

Find A(10^9), the sum of the areas of the qualifying triangles.

Answer: 3776957309612153700
"""

from math import gcd


PELL_SEEDS = {
    468: ((24, 6), (30, 12)),
    117: ((12, 3), (15, 6)),
    36: ((6, 0),),
    9: ((3, 0),),
}


def directions() -> list[tuple[int, int, int, int]]:
    result = []
    for m in range(-12, 13):
        for n in range(-21, 22):
            divisor = n * n + 3 * m * m
            if (
                divisor
                and gcd(abs(m), abs(n)) == 1
                and 468 % divisor == 0
                and 468 // divisor in PELL_SEEDS
            ):
                result.append((m, n, divisor, 468 // divisor))
    return result


DIRECTIONS = directions()


def triangle_area_sum(bound: int) -> int:
    triangles: set[tuple[tuple[int, int], ...]] = set()
    area_numerator = 0
    for m, n, divisor, pell_constant in DIRECTIONS:
        for start_s, start_t in PELL_SEEDS[pell_constant]:
            s, t = start_s, start_t
            while max(s, t) <= 6 * bound + 10:
                if s and t:
                    for signed_s in (s, -s):
                        for signed_t in (t, -t):
                            if signed_s * n % 3:
                                continue
                            a = signed_s * m
                            b = -signed_t * n
                            c = signed_s * n // 3
                            d = signed_t * m
                            if (a + c) & 1 or (b + d) & 1:
                                continue
                            triangle = tuple(sorted((
                                ((a + c) // 2, (b + d) // 2),
                                ((c - a) // 2, (d - b) // 2),
                                (-c, -d),
                            )))
                            if (
                                max(abs(coordinate)
                                    for point in triangle
                                    for coordinate in point) > bound
                                or triangle in triangles
                            ):
                                continue
                            triangles.add(triangle)
                            area_numerator += divisor * abs(s * t)
                s, t = 2 * s + 3 * t, s + 2 * t
    assert area_numerator % 4 == 0
    return area_numerator // 4


if __name__ == "__main__":
    assert triangle_area_sum(8) == 72
    assert triangle_area_sum(10) == 252
    assert triangle_area_sum(100) == 34632
    assert triangle_area_sum(1000) == 3529008
    print(triangle_area_sum(10 ** 9))
