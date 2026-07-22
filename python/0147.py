"""
Project Euler Problem 147: Rectangles in Cross-hatched Grids
https://projecteuler.net/problem=147

Count all axis-aligned and diagonal rectangles in every cross-hatched grid up
to 47 by 43.

Answer: 846910284
"""


def rectangle_count(width: int, height: int) -> int:
    axis_aligned = width * (width + 1) * height * (height + 1) // 4

    # Transform to u=x+y, v=x-y.  Diagonal rectangles become axis-aligned
    # integer-coordinate rectangles contained in the transformed diamond.
    diagonal = 0
    for u1 in range(width + height):
        for u2 in range(u1 + 1, width + height + 1):
            low_v = max(-height, -u1, u2 - 2 * height)
            high_v = min(width, 2 * width - u2, u1)
            choices = high_v - low_v + 1
            if choices >= 2:
                diagonal += choices * (choices - 1) // 2
    return axis_aligned + diagonal


def smaller_grid_rectangle_total(width: int, height: int) -> int:
    return sum(
        rectangle_count(columns, rows)
        for columns in range(1, width + 1)
        for rows in range(1, height + 1)
    )


if __name__ == "__main__":
    print(smaller_grid_rectangle_total(47, 43))
