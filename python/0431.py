"""
Project Euler Problem 431: Square Space Silo
https://projecteuler.net/problem=431

Sum the offsets producing square wasted volumes, to nine decimals.

Answer: 23.386029052
"""

from math import cos, floor, isqrt, pi, radians, sin, sqrt, tan


def gauss_legendre(order: int):
    nodes = [0.0] * order
    weights = [0.0] * order
    for index in range((order + 1) // 2):
        root = cos(pi * (index + 0.75) / (order + 0.5))
        while True:
            polynomial, previous = 1.0, 0.0
            for degree in range(1, order + 1):
                old_previous = previous
                previous = polynomial
                polynomial = (
                    (2 * degree - 1) * root * previous
                    - (degree - 1) * old_previous
                ) / degree
            derivative = order * (
                root * polynomial - previous
            ) / (root * root - 1)
            next_root = root - polynomial / derivative
            if abs(next_root - root) < 1e-15:
                root = next_root
                break
            root = next_root
        weight = 2 / ((1 - root * root) * derivative * derivative)
        nodes[index], nodes[-index - 1] = -root, root
        weights[index] = weights[-index - 1] = weight
    return nodes, weights


NODES, WEIGHTS = gauss_legendre(64)


def wasted_volume(offset: float, radius: float, angle: float) -> float:
    integral = 0.0
    for node, weight in zip(NODES, WEIGHTS):
        theta = pi * (node + 1) / 2
        radial = (
            -offset * cos(theta)
            + sqrt(max(
                0.0,
                radius**2 - (offset * sin(theta)) ** 2,
            ))
        )
        integral += weight * radial**3
    return tan(angle) * pi / 3 * integral


def square_offset_sum(radius: float, angle: float) -> float:
    minimum = wasted_volume(0, radius, angle)
    maximum = wasted_volume(radius, radius, angle)
    first = isqrt(floor(minimum))
    while first * first < minimum:
        first += 1
    total = 0.0
    for root in range(first, isqrt(floor(maximum)) + 1):
        target = root * root
        low, high = 0.0, radius
        for _ in range(70):
            middle = (low + high) / 2
            if wasted_volume(middle, radius, angle) < target:
                low = middle
            else:
                high = middle
        total += (low + high) / 2
    return total


if __name__ == "__main__":
    example_angle = radians(30)
    assert abs(wasted_volume(0, 3, example_angle) - 32.648388556) < 1e-6
    assert abs(wasted_volume(1.114785284, 3, example_angle) - 36) < 1e-6
    assert abs(wasted_volume(2.511167869, 3, example_angle) - 49) < 1e-6
    print(f"{square_offset_sum(6, radians(40)):.9f}")
