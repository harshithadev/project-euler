"""
Project Euler Problem 161: Triominoes
https://projecteuler.net/problem=161

Count tilings of a 9 by 12 grid with the six oriented triominoes.

Answer: 20574308184277971
"""
from functools import lru_cache


SHAPES = (
    ((0, 0), (0, 1), (0, 2)),
    ((0, 0), (1, 0), (2, 0)),
    ((0, 0), (0, 1), (1, 0)),
    ((0, 0), (0, 1), (1, 1)),
    ((0, 0), (1, 0), (1, 1)),
    ((0, 0), (1, -1), (1, 0)),
)


def triomino_tilings(height: int, width: int) -> int:
    """Fill the first empty cell using a memoized rolling occupancy mask."""
    height, width = max(height, width), min(height, width)
    cell_count = height * width

    @lru_cache(maxsize=None)
    def fill(position: int, occupied: int) -> int:
        if position == cell_count:
            return int(occupied == 0)
        if occupied & 1:
            return fill(position + 1, occupied >> 1)

        row, column = divmod(position, width)
        total = 0
        for shape in SHAPES:
            shape_bits = 0
            for row_delta, column_delta in shape:
                next_row = row + row_delta
                next_column = column + column_delta
                offset = row_delta * width + column_delta
                if (
                    next_row >= height
                    or not 0 <= next_column < width
                    or occupied >> offset & 1
                ):
                    break
                shape_bits |= 1 << offset
            else:
                total += fill(position + 1, (occupied | shape_bits) >> 1)
        return total

    return fill(0, 0)


if __name__ == "__main__":
    print(triomino_tilings(9, 12))
