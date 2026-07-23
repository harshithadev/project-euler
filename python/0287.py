"""
Project Euler Problem 287: Quadtree Encoding
https://projecteuler.net/problem=287

Find the minimal quadtree encoding length of the disk image D_24.

Answer: 313135496
"""
from numba import njit


@njit
def _encoding_length(x: int, y: int, side: int, centre: int) -> int:
    right = x + side - 1
    top = y + side - 1

    # The farthest point of an axis-aligned pixel square is a corner.
    far_x = max(abs(x - centre), abs(right - centre))
    far_y = max(abs(y - centre), abs(top - centre))
    radius_squared = centre * centre
    if far_x * far_x + far_y * far_y <= radius_squared:
        return 2

    # The nearest point clamps the circle centre to the pixel rectangle.
    near_x = 0 if x <= centre <= right else min(abs(x - centre),
                                                abs(right - centre))
    near_y = 0 if y <= centre <= top else min(abs(y - centre),
                                               abs(top - centre))
    if near_x * near_x + near_y * near_y > radius_squared:
        return 2
    if side == 1:
        return 2

    half = side // 2
    return 1 + (
        _encoding_length(x, y, half, centre)
        + _encoding_length(x + half, y, half, centre)
        + _encoding_length(x, y + half, half, centre)
        + _encoding_length(x + half, y + half, half, centre)
    )


def quadtree_encoding_length(exponent: int) -> int:
    side = 1 << exponent
    return _encoding_length(0, 0, side, side // 2)


if __name__ == "__main__":
    print(quadtree_encoding_length(24))
