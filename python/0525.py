"""
Project Euler Problem 525: Rolling Ellipse
https://projecteuler.net/problem=525

Find C(1,4)+C(3,4), rounded to eight decimal places.

Answer: 44.69921807
"""

from math import atan2, cos, hypot, pi, sin, sqrt


def integrate(function, left, right, tolerance=1e-12):
    def simpson(a, b, fa, fm, fb):
        return (b - a) * (fa + 4 * fm + fb) / 6

    middle = (left + right) / 2
    stack = [
        (
            left,
            right,
            function(left),
            function(middle),
            function(right),
            None,
            tolerance,
        )
    ]
    stack[0] = stack[0][:-2] + (
        simpson(*stack[0][:2], *stack[0][2:5]),
        tolerance,
    )
    total = 0.0
    while stack:
        a, b, fa, fm, fb, whole, error = stack.pop()
        middle = (a + b) / 2
        left_middle = (a + middle) / 2
        right_middle = (middle + b) / 2
        flm, frm = function(left_middle), function(right_middle)
        left_value = simpson(a, middle, fa, flm, fm)
        right_value = simpson(middle, b, fm, frm, fb)
        difference = left_value + right_value - whole
        if abs(difference) <= 15 * error:
            total += left_value + right_value + difference / 15
        else:
            stack.append(
                (middle, b, fm, frm, fb, right_value, error / 2)
            )
            stack.append(
                (a, middle, fa, flm, fm, left_value, error / 2)
            )
    return total


def center_curve(first_radius, second_radius):
    a, b = float(first_radius), float(second_radius)

    def speed(parameter):
        sine, cosine = sin(parameter), cos(parameter)
        denominator = a * a * sine * sine + b * b * cosine * cosine
        boundary_speed = sqrt(denominator)
        angle = atan2(b * cosine, a * sine) - pi
        angle_derivative = -a * b / denominator
        x, y = a * cosine, b * sine
        dx, dy = -a * sine, b * cosine
        wx = angle_derivative * -y + dx
        wy = angle_derivative * x + dy
        rotated_x = wx * cos(angle) - wy * sin(angle)
        rotated_y = wx * sin(angle) + wy * cos(angle)
        return hypot(boundary_speed - rotated_x, rotated_y)

    return integrate(speed, -pi / 2, 3 * pi / 2)


if __name__ == "__main__":
    assert abs(center_curve(2, 4) - 21.38816906) < 1e-8
    print(f"{center_curve(1, 4) + center_curve(3, 4):.8f}")
