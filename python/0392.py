"""
Project Euler Problem 392: Enmeshed Unit Circle
https://projecteuler.net/problem=392

Find the minimum red area for N = 400, rounded to ten decimal places.

Answer: 3.1486734435
"""

from math import sqrt


def circle_height(x_coordinate: float) -> float:
    return sqrt(max(0.0, 1.0 - x_coordinate * x_coordinate))


def final_coordinate(intervals: int, first: float) -> float:
    current = first
    previous_height = 1.0
    for _ in range(1, intervals):
        if current >= 1.0:
            return current
        height = circle_height(current)
        following = (
            current + (previous_height - height) * height / current
        )
        if following <= current:
            return float("inf")
        current = following
        previous_height = height
    return current


def quadrant_area(intervals: int) -> float:
    low = 1e-6
    while final_coordinate(intervals, low) >= 1.0:
        low /= 2
    high = 0.9
    while final_coordinate(intervals, high) <= 1.0:
        high = (high + 1.0) / 2
    for _ in range(200):
        middle = (low + high) / 2
        if final_coordinate(intervals, middle) > 1.0:
            high = middle
        else:
            low = middle

    coordinates = [0.0, (low + high) / 2]
    previous_height = 1.0
    for index in range(1, intervals):
        current = coordinates[index]
        height = circle_height(current)
        coordinates.append(
            current
            + (previous_height - height) * height / current
        )
        previous_height = height
    return sum(
        (coordinates[index + 1] - coordinates[index])
        * circle_height(coordinates[index])
        for index in range(intervals)
    )


def minimum_red_area(inner_lines: int) -> float:
    intervals_per_quadrant = inner_lines // 2 + 1
    return 4 * quadrant_area(intervals_per_quadrant)


if __name__ == "__main__":
    assert f"{minimum_red_area(10):.10f}" == "3.3469640797"
    print(f"{minimum_red_area(400):.10f}")
