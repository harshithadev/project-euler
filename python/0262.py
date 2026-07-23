"""
Project Euler Problem 262: Mountain Range
https://projecteuler.net/problem=262

Find the shortest constant-elevation path over the given terrain from
(200,200) to (1400,1400), at the minimum feasible elevation.

Answer: 2531.205
"""
from math import exp, hypot, sqrt


START = (200.0, 200.0)
END = (1400.0, 1400.0)


def height_and_gradient(x: float, y: float) -> tuple[float, float, float]:
    polynomial = (
        5000 - 0.005 * (x * x + y * y + x * y) + 12.5 * (x + y)
    )
    exponent_term = 0.000001 * (x * x + y * y) - 0.0015 * (x + y) + 0.7
    exponential = exp(-abs(exponent_term))
    sign = 1.0 if exponent_term >= 0 else -1.0
    gradient_x = exponential * (
        12.5
        - 0.01 * x
        - 0.005 * y
        - polynomial * sign * (0.000002 * x - 0.0015)
    )
    gradient_y = exponential * (
        12.5
        - 0.01 * y
        - 0.005 * x
        - polynomial * sign * (0.000002 * y - 0.0015)
    )
    return polynomial * exponential, gradient_x, gradient_y


def minimum_elevation() -> tuple[float, float]:
    # By symmetry the minimax pass is the maximum of h(0,y) on the boundary.
    lower, upper = 890.0, 900.0
    ratio = (sqrt(5) - 1) / 2
    left = upper - ratio * (upper - lower)
    right = lower + ratio * (upper - lower)
    for _ in range(160):
        if height_and_gradient(0.0, left)[0] < height_and_gradient(0.0, right)[0]:
            lower, left = left, right
            right = lower + ratio * (upper - lower)
        else:
            upper, right = right, left
            left = upper - ratio * (upper - lower)
    coordinate = (lower + upper) / 2
    return coordinate, height_and_gradient(0.0, coordinate)[0]


def tangent_point(
    origin: tuple[float, float], elevation: float, seed: tuple[float, float]
) -> tuple[float, float]:
    x, y = seed

    def equations(px: float, py: float) -> tuple[float, float]:
        height, gradient_x, gradient_y = height_and_gradient(px, py)
        tangency = gradient_x * (origin[0] - px) + gradient_y * (origin[1] - py)
        return height - elevation, tangency

    for _ in range(50):
        first, second = equations(x, y)
        if abs(first) < 1e-11 and abs(second) < 1e-9:
            break
        epsilon_x = 1e-6 * max(1.0, abs(x))
        epsilon_y = 1e-6 * max(1.0, abs(y))
        plus_x = equations(x + epsilon_x, y)
        minus_x = equations(x - epsilon_x, y)
        plus_y = equations(x, y + epsilon_y)
        minus_y = equations(x, y - epsilon_y)
        j00 = (plus_x[0] - minus_x[0]) / (2 * epsilon_x)
        j10 = (plus_x[1] - minus_x[1]) / (2 * epsilon_x)
        j01 = (plus_y[0] - minus_y[0]) / (2 * epsilon_y)
        j11 = (plus_y[1] - minus_y[1]) / (2 * epsilon_y)
        determinant = j00 * j11 - j01 * j10
        dx = (-first * j11 + second * j01) / determinant
        dy = (-j00 * second + j10 * first) / determinant
        x += dx
        y += dy
    return x, y


def project_to_contour(x: float, y: float, elevation: float) -> tuple[float, float]:
    for _ in range(3):
        height, gradient_x, gradient_y = height_and_gradient(x, y)
        error = height - elevation
        norm_squared = gradient_x * gradient_x + gradient_y * gradient_y
        x -= error * gradient_x / norm_squared
        y -= error * gradient_y / norm_squared
    return x, y


def contour_direction(x: float, y: float, direction: float) -> tuple[float, float]:
    _, gradient_x, gradient_y = height_and_gradient(x, y)
    norm = hypot(gradient_x, gradient_y)
    return -direction * gradient_y / norm, direction * gradient_x / norm


def contour_step(
    x: float, y: float, elevation: float, step: float, direction: float
) -> tuple[float, float]:
    k1x, k1y = contour_direction(x, y, direction)
    k2x, k2y = contour_direction(
        x + step * k1x / 2, y + step * k1y / 2, direction
    )
    k3x, k3y = contour_direction(
        x + step * k2x / 2, y + step * k2y / 2, direction
    )
    k4x, k4y = contour_direction(x + step * k3x, y + step * k3y, direction)
    next_x = x + step * (k1x + 2 * k2x + 2 * k3x + k4x) / 6
    next_y = y + step * (k1y + 2 * k2y + 2 * k3y + k4y) / 6
    return project_to_contour(next_x, next_y, elevation)


def contour_arc_length(
    start: tuple[float, float], target: tuple[float, float], elevation: float
) -> float:
    x, y = project_to_contour(*start, elevation)
    length = 0.0
    step = 0.1
    for _ in range(100_000):
        distance = hypot(x - target[0], y - target[1])
        if distance < 1e-10:
            return length
        step = min(step, max(1e-10, distance / 2))
        next_x, next_y = contour_step(x, y, elevation, step, 1.0)
        if distance < 1 and hypot(next_x - target[0], next_y - target[1]) > distance:
            step /= 2
            continue
        x, y = next_x, next_y
        length += step
    raise RuntimeError("contour integration did not reach its target")


def shortest_mountain_path() -> float:
    _, elevation = minimum_elevation()
    first_tangent = tangent_point(START, elevation, (50.0, 625.0))
    second_tangent = tangent_point(END, elevation, (875.0, 1535.0))
    return (
        hypot(first_tangent[0] - START[0], first_tangent[1] - START[1])
        + contour_arc_length(first_tangent, second_tangent, elevation)
        + hypot(second_tangent[0] - END[0], second_tangent[1] - END[1])
    )


if __name__ == "__main__":
    print(f"{shortest_mountain_path():.3f}")
