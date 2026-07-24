"""
Project Euler Problem 453: Lattice Quadrilaterals
https://projecteuler.net/problem=453

Find Q(12345,6789) modulo 135,707,531.

Answer: 104354107
"""

from functools import lru_cache
from math import comb, isqrt


MODULUS = 135_707_531


def power_sum(maximum: int, power: int) -> int:
    if maximum <= 0:
        return 0
    if power == 0:
        return maximum
    if power == 1:
        return maximum * (maximum + 1) // 2
    if power == 2:
        return maximum * (maximum + 1) * (2 * maximum + 1) // 6
    if power == 3:
        return (maximum * (maximum + 1) // 2) ** 2
    if power == 4:
        return (
            maximum * (maximum + 1) * (2 * maximum + 1)
            * (3 * maximum**2 + 3 * maximum - 1) // 30
        )
    raise ValueError("Unsupported power")


def lattice_quadrilaterals(width: int, height: int) -> int:
    points = (width + 1) * (height + 1)

    @lru_cache(maxsize=None)
    def coprime_sum(u, v, power_x, power_y):
        if u <= 0 or v <= 0:
            return 0
        root = isqrt(u)
        upper = min(v, u // root)
        result = power_sum(u, power_x) * power_sum(v, power_y)
        for divisor in range(2, upper + 1):
            result -= (
                coprime_sum(
                    u // divisor,
                    v // divisor,
                    power_x,
                    power_y,
                )
                * divisor ** (power_x + power_y)
            )
        for quotient_x in range(1, root):
            first_y = v // (u // (quotient_x + 1) + 1)
            second_y = v // (u // quotient_x)
            for quotient_y in {first_y, second_y}:
                if quotient_y == 0:
                    continue
                low = max(
                    u // (quotient_x + 1),
                    v // (quotient_y + 1),
                )
                high = min(
                    u // quotient_x, v // quotient_y
                )
                if high > low:
                    result -= (
                        coprime_sum(
                            quotient_x,
                            quotient_y,
                            power_x,
                            power_y,
                        )
                        * (
                            power_sum(
                                high, power_x + power_y
                            )
                            - power_sum(
                                low, power_x + power_y
                            )
                        )
                    )
        return result

    def gcd_moment(power_x, power_y, gcd_power):
        if gcd_power == 0:
            return (
                power_sum(width, power_x)
                * power_sum(height, power_y)
            )
        root = isqrt(width)
        upper = min(height, width // root)
        result = 0
        total_power = power_x + power_y + gcd_power
        for divisor in range(1, upper + 1):
            result += (
                coprime_sum(
                    width // divisor,
                    height // divisor,
                    power_x,
                    power_y,
                )
                * divisor**total_power
            )
        for quotient_x in range(1, root):
            first_y = height // (
                width // (quotient_x + 1) + 1
            )
            second_y = height // (width // quotient_x)
            for quotient_y in {first_y, second_y}:
                if quotient_y == 0:
                    continue
                low = max(
                    width // (quotient_x + 1),
                    height // (quotient_y + 1),
                )
                high = min(
                    width // quotient_x,
                    height // quotient_y,
                )
                if high > low:
                    result += (
                        coprime_sum(
                            quotient_x,
                            quotient_y,
                            power_x,
                            power_y,
                        )
                        * (
                            power_sum(high, total_power)
                            - power_sum(low, total_power)
                        )
                    )
        return result

    def moment(power_x, power_y, gcd_power):
        result = gcd_moment(power_x, power_y, gcd_power)
        if power_x == 0:
            result += power_sum(
                height, power_y + gcd_power
            )
        if power_y == 0:
            result += power_sum(
                width, power_x + gcd_power
            )
        if power_x + power_y + gcd_power == 0:
            result += 1
        return result

    needed = [
        (0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1),
        (0, 0, 2), (0, 1, 2), (1, 0, 2), (1, 1, 2),
        (0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 0),
        (3, 3, 0), (3, 2, 0), (2, 3, 0), (2, 2, 0),
        (3, 1, 0), (2, 1, 0), (3, 0, 0), (2, 0, 0),
        (1, 3, 0), (1, 2, 0), (0, 3, 0), (0, 2, 0),
    ]
    value = {key: moment(*key) for key in needed}
    get = value.__getitem__
    triangle_area_six = (
        (
            get((0, 1, 2)) - 11 * get((2, 3, 0))
            - get((2, 1, 0)) - get((0, 3, 0))
        ) * (width + 1)
        + (
            get((1, 0, 2)) - 11 * get((3, 2, 0))
            - get((3, 0, 0)) - get((1, 2, 0))
        ) * (height + 1)
        - (
            get((1, 1, 2)) - 11 * get((3, 3, 0))
            - get((3, 1, 0)) - get((1, 3, 0))
        )
        - (
            get((0, 0, 2)) - 11 * get((2, 2, 0))
            - get((2, 0, 0)) - get((0, 2, 0))
        ) * (width + 1) * (height + 1)
    )
    collinear_three = (
        2 * (
            (get((0, 1, 0)) - get((0, 1, 1))) * (width + 1)
            + (get((1, 0, 0)) - get((1, 0, 1))) * (height + 1)
            - (get((0, 0, 0)) - get((0, 0, 1)))
            * (width + 1) * (height + 1)
            - get((1, 1, 0)) + get((1, 1, 1))
        )
        + get((0, 2, 0))
        - (height + 2) * get((0, 1, 0))
        + (height + 1) * get((0, 0, 0))
        + get((2, 0, 0))
        - (width + 2) * get((1, 0, 0))
        + (width + 1) * get((0, 0, 0))
    )
    collinear_four_twice = (
        (
            4 * get((0, 0, 0)) - 6 * get((0, 0, 1))
            + 2 * get((0, 0, 2))
        ) * (width + 1) * (height + 1)
        + 4 * get((1, 1, 0)) - 6 * get((1, 1, 1))
        + 2 * get((1, 1, 2))
        - (
            4 * get((1, 0, 0)) - 6 * get((1, 0, 1))
            + 2 * get((1, 0, 2))
        ) * (height + 1)
        - (
            4 * get((0, 1, 0)) - 6 * get((0, 1, 1))
            + 2 * get((0, 1, 2))
        ) * (width + 1)
        + get((0, 3, 0)) - (height + 4) * get((0, 2, 0))
        + (3 * height + 5) * get((0, 1, 0))
        - 2 * (height + 1) * get((0, 0, 0))
        + get((3, 0, 0)) - (width + 4) * get((2, 0, 0))
        + (3 * width + 5) * get((1, 0, 0))
        - 2 * (width + 1) * get((0, 0, 0))
    )
    return (
        comb(points, 4) - comb(points, 3)
        + triangle_area_six // 3
        + (7 - 2 * points) * collinear_three
        + 7 * (collinear_four_twice // 2)
    )


if __name__ == "__main__":
    assert lattice_quadrilaterals(2, 2) == 94
    assert lattice_quadrilaterals(3, 7) == 39590
    assert lattice_quadrilaterals(12, 3) == 309000
    assert lattice_quadrilaterals(123, 45) == 70542215894646
    print(lattice_quadrilaterals(12345, 6789) % MODULUS)
