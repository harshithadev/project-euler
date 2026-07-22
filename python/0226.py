"""
Project Euler Problem 226: A Scoop of Blancmange
https://projecteuler.net/problem=226

Find the area under the blancmange curve enclosed by the specified circle.

Answer: 0.11316017
"""
from math import asin, floor, sqrt


def nearest_integer_distance(value: float) -> float:
    return abs(value - round(value))


def blancmange(value: float, terms: int = 60) -> float:
    return sum(
        nearest_integer_distance((2 ** power) * value) / (2 ** power)
        for power in range(terms)
    )


def blancmange_integral(value: float, terms: int = 60) -> float:
    total = 0.0
    for power in range(terms):
        scale = 2 ** power
        scaled = scale * value
        whole = floor(scaled)
        fraction = scaled - whole
        partial = (
            fraction * fraction / 2
            if fraction <= 0.5
            else 0.25 - (1 - fraction) ** 2 / 2
        )
        total += (whole * 0.25 + partial) / (scale * scale)
    return total


def lower_circle(value: float) -> float:
    return 0.5 - sqrt(0.25 ** 2 - (value - 0.25) ** 2)


def circle_root_integral(value: float) -> float:
    offset = value - 0.25
    radius = 0.25
    return 0.5 * (
        offset * sqrt(max(0.0, radius * radius - offset * offset))
        + radius * radius * asin(offset / radius)
    )


def enclosed_area() -> float:
    low, high = 0.0, 0.25
    for _ in range(100):
        middle = (low + high) / 2
        if blancmange(middle) < lower_circle(middle):
            low = middle
        else:
            high = middle
    intersection = (low + high) / 2

    curve_area = blancmange_integral(0.5) - blancmange_integral(intersection)
    lower_arc_area = 0.5 * (0.5 - intersection) - (
        circle_root_integral(0.5) - circle_root_integral(intersection)
    )
    return curve_area - lower_arc_area


if __name__ == "__main__":
    print(f"{enclosed_area():.8f}")
