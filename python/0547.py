"""
Project Euler Problem 547: Distance of Random Points Within Hollow Square Laminae
https://projecteuler.net/problem=547

Find S(40), rounded to four decimal places.

Answer: 11730879.0023
"""

from math import asinh, hypot


def overlap_segments(outer, inner, left):
    right = outer - left - inner
    return [
        segment
        for segment in (
            (-(left + inner), -left, 1.0, float(left + inner)),
            (-left, right, 0.0, float(inner)),
            (right, outer - left, -1.0, float(outer - left)),
        )
        if segment[0] != segment[1]
    ]


def distance_sum(size):
    width = 2 * size + 1
    offset = size
    area_integral = [[0.0] * width for _ in range(width)]
    for x in range(-size, size + 1):
        for y in range(-size, size + 1):
            if x and y:
                a, b = abs(x), abs(y)
                value = (
                    2 * a * b * hypot(a, b)
                    + a**3 * asinh(b / a)
                    + b**3 * asinh(a / b)
                ) / 6
                area_integral[x + offset][y + offset] = (
                    value if (x > 0) == (y > 0) else -value
                )
    cubic = [[0.0] * width for _ in range(size + 1)]
    fifth = [[0.0] * (size + 1) for _ in range(size + 1)]
    for a in range(size + 1):
        for y in range(-size, size + 1):
            if a == 0:
                cubic[a][y + offset] = y * abs(y) ** 3 / 4
            else:
                cubic[a][y + offset] = (
                    y * hypot(a, y) * (2 * y * y + 5 * a * a)
                    + 3 * a**4 * asinh(y / a)
                ) / 8
        for b in range(size + 1):
            fifth[a][b] = (a * a + b * b) ** 2.5

    def base(x, y):
        x0, x1, y0, y1 = x[0], x[1], y[0], y[1]
        basic = (
            area_integral[x1 + offset][y1 + offset]
            - area_integral[x0 + offset][y1 + offset]
            - area_integral[x1 + offset][y0 + offset]
            + area_integral[x0 + offset][y0 + offset]
        )
        x_weight = (
            cubic[abs(x1)][y1 + offset]
            - cubic[abs(x1)][y0 + offset]
            - cubic[abs(x0)][y1 + offset]
            + cubic[abs(x0)][y0 + offset]
        ) / 3
        y_weight = (
            cubic[abs(y1)][x1 + offset]
            - cubic[abs(y1)][x0 + offset]
            - cubic[abs(y0)][x1 + offset]
            + cubic[abs(y0)][x0 + offset]
        ) / 3
        xy_weight = (
            fifth[abs(x1)][abs(y1)]
            - fifth[abs(x0)][abs(y1)]
            - fifth[abs(x1)][abs(y0)]
            + fifth[abs(x0)][abs(y0)]
        ) / 15
        return (
            x[3] * y[3] * basic
            + x[2] * y[3] * x_weight
            + x[3] * y[2] * y_weight
            + x[2] * y[2] * xy_weight
        )

    def cross(outer_w, outer_h, inner_w, inner_h, left, bottom):
        return sum(
            base(x_segment, y_segment)
            for x_segment in overlap_segments(outer_w, inner_w, left)
            for y_segment in overlap_segments(outer_h, inner_h, bottom)
        )

    outer = cross(size, size, size, size, 0, 0)
    total = 0.0
    for inner_w in range(1, size - 1):
        for inner_h in range(1, size - 1):
            hole = cross(inner_w, inner_h, inner_w, inner_h, 0, 0)
            denominator = (size * size - inner_w * inner_h) ** 2
            for left in range(1, size - inner_w):
                for bottom in range(1, size - inner_h):
                    outer_hole = cross(
                        size, size, inner_w, inner_h, left, bottom
                    )
                    total += (outer - 2 * outer_hole + hole) / denominator
    return total


if __name__ == "__main__":
    assert f"{distance_sum(3):.4f}" == "1.6514"
    assert f"{distance_sum(4):.4f}" == "19.6564"
    print(f"{distance_sum(40):.4f}")
