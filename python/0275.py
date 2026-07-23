"""
Project Euler Problem 275: Balanced Sculptures
https://projecteuler.net/problem=275

Count balanced connected sculptures of 18 blocks, identifying mirror images.

Answer: 15030564
"""
import numpy as np
from numba import njit


@njit
def _total_search(n, begin, end, size, moment, minimum_x, maximum_x,
                  x_of, neighbours, degrees, seen, queue):
    if size == n:
        return 1 if moment == 0 else 0

    remaining = n - size
    if moment + remaining * (minimum_x - remaining) > 0:
        return 0
    if moment + remaining * (maximum_x + remaining) < 0:
        return 0

    count = 0
    for index in range(begin, end):
        cell = queue[index]
        added = 0
        for neighbour_index in range(degrees[cell]):
            neighbour = neighbours[cell, neighbour_index]
            if seen[neighbour] == 0:
                seen[neighbour] = 1
                queue[end + added] = neighbour
                added += 1

        x = x_of[cell]
        count += _total_search(
            n, index + 1, end + added, size + 1, moment + x,
            min(minimum_x, x), max(maximum_x, x),
            x_of, neighbours, degrees, seen, queue,
        )
        for undo in range(end, end + added):
            seen[queue[undo]] = 0
    return count


@njit
def _symmetric_search(n, begin, end, size, x_of, neighbours, degrees,
                      seen, queue):
    if size == n:
        return 1

    count = 0
    for index in range(begin, end):
        cell = queue[index]
        new_size = size + (1 if x_of[cell] == 0 else 2)
        if new_size > n:
            continue

        added = 0
        for neighbour_index in range(degrees[cell]):
            neighbour = neighbours[cell, neighbour_index]
            if seen[neighbour] == 0:
                seen[neighbour] = 1
                queue[end + added] = neighbour
                added += 1
        count += _symmetric_search(
            n, index + 1, end + added, new_size,
            x_of, neighbours, degrees, seen, queue,
        )
        for undo in range(end, end + added):
            seen[queue[undo]] = 0
    return count


@njit
def _enumerate_sculptures(order: int, symmetric: bool) -> int:
    extent = order - 1
    width = 2 * extent + 1
    grid_size = width * order
    x_of = np.empty(grid_size, dtype=np.int64)
    neighbours = np.full((grid_size, 4), -1, dtype=np.int64)
    degrees = np.zeros(grid_size, dtype=np.int64)

    for y in range(order):
        for column in range(width):
            cell = y * width + column
            x = column - extent
            x_of[cell] = x
            if symmetric and x < 0:
                continue
            degree = 0
            if column > 0 and (not symmetric or column > extent):
                neighbours[cell, degree] = cell - 1
                degree += 1
            if column + 1 < width:
                neighbours[cell, degree] = cell + 1
                degree += 1
            if y > 0:
                neighbours[cell, degree] = cell - width
                degree += 1
            if y + 1 < order:
                neighbours[cell, degree] = cell + width
                degree += 1
            degrees[cell] = degree

    root = extent
    seen = np.zeros(grid_size, dtype=np.uint8)
    queue = np.empty(8 * order + 50, dtype=np.int64)
    seen[root] = 1
    end = 0
    for index in range(degrees[root]):
        neighbour = neighbours[root, index]
        seen[neighbour] = 1
        queue[end] = neighbour
        end += 1

    if symmetric:
        return _symmetric_search(
            order, 0, end, 1, x_of, neighbours, degrees, seen, queue,
        )
    return _total_search(
        order, 0, end, 1, 0, 0, 0,
        x_of, neighbours, degrees, seen, queue,
    )


def balanced_sculptures(order: int) -> int:
    # Every sculpture contains the block directly above the plinth.  Root it
    # there and enumerate fixed polyominoes in the upper half-plane.  Burnside's
    # lemma identifies each sculpture with its reflection.
    total = _enumerate_sculptures(order, False)
    symmetric = _enumerate_sculptures(order, True)
    return (total + symmetric) // 2


if __name__ == "__main__":
    print(balanced_sculptures(18))
