"""
Project Euler Problem 247: Squares Under a Hyperbola
https://projecteuler.net/problem=247

Find the last square whose index under y=1/x is (3, 3).

Answer: 782252
"""
from heapq import heappop, heappush
from math import comb, sqrt


def square_side(left_x: float, bottom_y: float) -> float:
    return (
        sqrt((left_x - bottom_y) ** 2 + 4) - left_x - bottom_y
    ) / 2


def last_square_with_index(target_left: int, target_below: int) -> int:
    first_side = square_side(1.0, 0.0)
    queue = [(-first_side, 1.0, 0.0, 0, 0)]
    occurrences_left = comb(target_left + target_below, target_left)
    sequence_number = 0

    while queue:
        negative_side, left_x, bottom_y, left, below = heappop(queue)
        side = -negative_side
        sequence_number += 1
        if (left, below) == (target_left, target_below):
            occurrences_left -= 1
            if occurrences_left == 0:
                return sequence_number

        right_x = left_x + side
        upper_y = bottom_y + side
        right_side = square_side(right_x, bottom_y)
        upper_side = square_side(left_x, upper_y)
        heappush(queue, (-right_side, right_x, bottom_y, left + 1, below))
        heappush(queue, (-upper_side, left_x, upper_y, left, below + 1))
    raise AssertionError("unreachable")


if __name__ == "__main__":
    print(last_square_with_index(3, 3))
