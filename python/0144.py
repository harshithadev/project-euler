"""
Project Euler Problem 144: Laser Beam Reflections
https://projecteuler.net/problem=144

Count internal reflections of a beam in 4x^2+y^2=100 before it exits through
the narrow opening at the top.

Answer: 354
"""


def laser_reflection_count() -> int:
    """Reflect each direction vector across the ellipse's gradient normal,
    then solve the resulting line/ellipse quadratic for its other root."""
    previous = (0.0, 10.1)
    current = (1.4, -9.6)
    reflections = 0
    while not (abs(current[0]) <= 0.01 and current[1] > 0):
        reflections += 1
        vx, vy = current[0] - previous[0], current[1] - previous[1]
        nx, ny = 4 * current[0], current[1]
        projection = 2 * (vx * nx + vy * ny) / (nx * nx + ny * ny)
        rx, ry = vx - projection * nx, vy - projection * ny
        parameter = -(8 * current[0] * rx + 2 * current[1] * ry) / (4 * rx * rx + ry * ry)
        previous, current = current, (
            current[0] + parameter * rx,
            current[1] + parameter * ry,
        )
    return reflections


if __name__ == "__main__":
    print(laser_reflection_count())
