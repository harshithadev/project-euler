"""
Project Euler Problem 456: Triangles Containing the Origin II
https://projecteuler.net/problem=456

Find C(2,000,000).

Answer: 333333208685971546
"""

from math import atan2, gcd


SHIFT = 21
MASK = (1 << SHIFT) - 1


def choose_three(number):
    return (
        number * (number - 1) * (number - 2) // 6
        if number >= 3 else 0
    )


def pack(x, y):
    return ((x & 0xFFFFFFFF) << 32) | (y & 0xFFFFFFFF)


def unpack(value):
    x = (value >> 32) & 0xFFFFFFFF
    y = value & 0xFFFFFFFF
    return (
        x - 0x100000000 if x >= 0x80000000 else x,
        y - 0x100000000 if y >= 0x80000000 else y,
    )


def containing_triangles(count: int) -> int:
    x_residue = y_residue = 1
    points = []
    line_counts = {}
    for _ in range(count):
        x_residue = x_residue * 1248 % 32323
        y_residue = y_residue * 8421 % 30103
        x = x_residue - 16161
        y = y_residue - 15051
        if x == 0 and y == 0:
            continue
        points.append(pack(x, y))
        common = gcd(abs(x), abs(y))
        direction_x = x // common
        direction_y = y // common
        canonical = (
            direction_x > 0
            or (direction_x == 0 and direction_y > 0)
        )
        if not canonical:
            direction_x = -direction_x
            direction_y = -direction_y
        key = (
            direction_x << 16
            | ((direction_y + 32768) & 0xFFFF)
        )
        line_counts[key] = line_counts.get(key, 0) + (
            1 if canonical else 1 << SHIFT
        )

    size = len(points)
    points.sort(key=lambda value: atan2(*unpack(value)[::-1]))
    open_semicircle = 0
    end = 1
    for start in range(size):
        end = max(end, start + 1)
        x_start, y_start = unpack(points[start])
        while end < start + size:
            x_end, y_end = unpack(points[end % size])
            cross = x_start * y_end - y_start * x_end
            dot = x_start * x_end + y_start * y_end
            if cross > 0 or (cross == 0 and dot > 0):
                end += 1
            else:
                break
        inside_window = end - start - 1
        open_semicircle += (
            inside_window * (inside_window - 1) // 2
        )

    boundary = 0
    for packed_counts in line_counts.values():
        first = packed_counts & MASK
        second = packed_counts >> SHIFT
        if not first or not second:
            continue
        line_total = first + second
        boundary += (
            first * second * (size - line_total)
            + choose_three(line_total)
            - choose_three(first) - choose_three(second)
        )
    return choose_three(size) - open_semicircle - boundary


if __name__ == "__main__":
    assert containing_triangles(8) == 20
    assert containing_triangles(600) == 8950634
    assert containing_triangles(40_000) == 2666610948988
    print(containing_triangles(2_000_000))
