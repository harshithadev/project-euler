"""
Project Euler Problem 363: Bézier Curves
https://projecteuler.net/problem=363

Find the percentage length error of the equal-area quarter-circle curve.

Answer: 0.0000372091
"""

from math import hypot, pi, sqrt


def bezier_speed(parameter: float, control: float) -> float:
    t = parameter
    v = control
    dx = (
        -3 * (1 - t) ** 2
        + 3 * ((1 - t) ** 2 - 2 * t * (1 - t))
        + 3 * v * (2 * t * (1 - t) - t * t)
    )
    dy = (
        3 * v * ((1 - t) ** 2 - 2 * t * (1 - t))
        + 3 * (2 * t * (1 - t) - t * t)
        + 3 * t * t
    )
    return hypot(dx, dy)


def adaptive_simpson(function, left: float, right: float,
                     tolerance: float = 1e-14) -> float:
    middle = (left + right) / 2
    left_value = function(left)
    middle_value = function(middle)
    right_value = function(right)
    whole = (
        right - left
    ) * (left_value + 4 * middle_value + right_value) / 6

    def refine(a, b, fa, fm, fb, estimate, error):
        midpoint = (a + b) / 2
        left_midpoint = (a + midpoint) / 2
        right_midpoint = (midpoint + b) / 2
        fl = function(left_midpoint)
        fr = function(right_midpoint)
        left_estimate = (
            midpoint - a
        ) * (fa + 4 * fl + fm) / 6
        right_estimate = (
            b - midpoint
        ) * (fm + 4 * fr + fb) / 6
        combined = left_estimate + right_estimate
        if abs(combined - estimate) <= 15 * error:
            return combined + (combined - estimate) / 15
        return (
            refine(
                a, midpoint, fa, fl, fm,
                left_estimate, error / 2,
            )
            + refine(
                midpoint, b, fm, fr, fb,
                right_estimate, error / 2,
            )
        )

    return refine(
        left, right, left_value, middle_value,
        right_value, whole, tolerance,
    )


def bezier_length_error() -> float:
    # Integral x dy = (-3v^2+12v+10)/20 = pi/4.
    control = 2 - sqrt(264 - 60 * pi) / 6
    length = adaptive_simpson(
        lambda t: bezier_speed(t, control), 0.0, 1.0
    )
    return 100 * (length - pi / 2) / (pi / 2)


if __name__ == "__main__":
    print(f"{bezier_length_error():.10f}")
