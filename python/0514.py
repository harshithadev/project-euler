"""
Project Euler Problem 514: Geoboard Shapes
https://projecteuler.net/problem=514

Find E(100), rounded to five decimal places.

Answer: 8986.86698
"""

from math import gcd


def expected_area(order):
    points_per_side = order + 1
    probability = 1 / points_per_side
    absent_probability = 1 - probability
    point_count = points_per_side**2
    absent_powers = [1.0]
    for _ in range(point_count):
        absent_powers.append(absent_powers[-1] * absent_probability)
    line_contribution = [0.0] * (points_per_side + 1)
    for length in range(2, points_per_side + 1):
        line_contribution[length] = probability**2 * sum(
            distance
            * (length - distance)
            * absent_probability ** (distance - 1)
            for distance in range(1, length)
        )

    cross_sum = 0.0
    for horizontal in range(1, order + 1):
        for vertical in range(horizontal + 1):
            if gcd(horizontal, vertical) != 1:
                continue
            symmetry = 4 if vertical in (0, horizontal) else 8
            lines = {}
            for x in range(points_per_side):
                for y in range(points_per_side):
                    intercept = vertical * x - horizontal * y
                    lines[intercept] = lines.get(intercept, 0) + 1
            above = 0
            direction_sum = 0.0
            for intercept in sorted(lines, reverse=True):
                length = lines[intercept]
                below = point_count - above - length
                centered_cross = (
                    4 * intercept
                    - 2 * order * (vertical - horizontal)
                )
                direction_sum += (
                    absent_powers[above]
                    * (1 - absent_powers[below])
                    * centered_cross
                    * line_contribution[length]
                )
                above += length
            cross_sum += symmetry * direction_sum
    return cross_sum / 8


if __name__ == "__main__":
    assert f"{expected_area(1):.5f}" == "0.18750"
    assert f"{expected_area(2):.5f}" == "0.94335"
    assert f"{expected_area(10):.5f}" == "55.03013"
    print(f"{expected_area(100):.5f}")
