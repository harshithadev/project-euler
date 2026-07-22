"""
Project Euler Problem 165: Intersections
https://projecteuler.net/problem=165

Count distinct true intersections among 5,000 pseudo-random line segments.

Answer: 2868868
"""
from math import gcd


DENOMINATOR_BITS = 20
COORDINATE_BITS = 28


def generated_segments(count: int) -> list[tuple[int, int, int, int]]:
    state = 290797
    coordinates = []
    for _ in range(4 * count):
        state = state * state % 50515093
        coordinates.append(state % 500)
    return [tuple(coordinates[index:index + 4])
            for index in range(0, len(coordinates), 4)]


def distinct_true_intersections(segments: list[tuple[int, int, int, int]]) -> int:
    """Use strict cross-product tests and packed canonical rational points."""
    points = set()
    add_point = points.add
    for index, (x1, y1, x2, y2) in enumerate(segments):
        first_dx, first_dy = x2 - x1, y2 - y1
        for x3, y3, x4, y4 in segments[index + 1:]:
            second_dx, second_dy = x4 - x3, y4 - y3
            denominator = first_dx * second_dy - first_dy * second_dx
            if denominator == 0:
                continue
            offset_x, offset_y = x3 - x1, y3 - y1
            first_parameter = offset_x * second_dy - offset_y * second_dx
            second_parameter = offset_x * first_dy - offset_y * first_dx
            if denominator < 0:
                denominator = -denominator
                first_parameter = -first_parameter
                second_parameter = -second_parameter
            if not (
                0 < first_parameter < denominator
                and 0 < second_parameter < denominator
            ):
                continue

            x_numerator = x1 * denominator + first_dx * first_parameter
            y_numerator = y1 * denominator + first_dy * first_parameter
            common = gcd(gcd(x_numerator, y_numerator), denominator)
            x_numerator //= common
            y_numerator //= common
            denominator //= common
            if not (
                x_numerator < 1 << COORDINATE_BITS
                and y_numerator < 1 << COORDINATE_BITS
                and denominator < 1 << DENOMINATOR_BITS
            ):
                raise OverflowError("increase the packed intersection widths")
            add_point(
                x_numerator << (COORDINATE_BITS + DENOMINATOR_BITS)
                | y_numerator << DENOMINATOR_BITS
                | denominator
            )
    return len(points)


if __name__ == "__main__":
    print(distinct_true_intersections(generated_segments(5_000)))
