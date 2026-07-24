"""
Project Euler Problem 314: The Mouse on the Moon
https://projecteuler.net/problem=314

Maximize enclosed area divided by wall length on the 500 by 500 post grid.

Answer: 132.52756426
"""
from math import hypot, sqrt

import numpy as np
from numba import njit


SIZE = 250
DISTANCES = np.empty((SIZE + 1, SIZE + 1), dtype=np.float64)
for _dx in range(SIZE + 1):
    for _dy in range(SIZE + 1):
        DISTANCES[_dx, _dy] = hypot(_dx, _dy)


@njit
def _intersection(a, score_a, b, score_b, dx, ratio):
    difference = score_b - score_a
    gap = b - a
    if difference >= 0.0:
        return b
    if difference + ratio * gap <= 0.0:
        return SIZE + 1
    scaled = (score_a - score_b) / ratio
    denominator = gap * gap - scaled * scaled
    offset = (
        -gap + scaled * sqrt(1.0 + 4.0 * dx * dx / denominator)
    ) * 0.5
    position = max(b, int(b + offset))
    while position <= SIZE:
        right = score_b - ratio * DISTANCES[dx, position - b]
        left = score_a - ratio * DISTANCES[dx, position - a]
        if right >= left - 1e-13:
            return position
        position += 1
    return SIZE + 1


@njit
def _best_shape(ratio: float):
    negative = -1e300
    scores = np.full((SIZE + 1, SIZE + 1), negative)
    parent_x = np.full((SIZE + 1, SIZE + 1), -1, dtype=np.int16)
    parent_y = np.full((SIZE + 1, SIZE + 1), -1, dtype=np.int16)
    for y in range(SIZE + 1):
        scores[0, y] = -ratio * y

    sites = np.empty(SIZE + 1, dtype=np.int16)
    starts = np.empty(SIZE + 1, dtype=np.int16)
    values = np.empty(SIZE + 1)
    best = np.empty(SIZE + 1)
    best_x = np.empty(SIZE + 1, dtype=np.int16)
    best_y = np.empty(SIZE + 1, dtype=np.int16)

    for x_destination in range(1, SIZE + 1):
        best[:] = negative
        best_x[:] = -1
        best_y[:] = -1
        for x_source in range(x_destination):
            dx = x_destination - x_source
            half_dx = 0.5 * dx
            envelope_size = 0
            for y in range(SIZE + 1):
                score = scores[x_source, y]
                if score < negative / 2:
                    continue
                adjusted = score + half_dx * y
                if envelope_size == 0:
                    sites[0], starts[0], values[0] = y, y, adjusted
                    envelope_size = 1
                    continue
                while envelope_size:
                    crossing = _intersection(
                        sites[envelope_size - 1],
                        values[envelope_size - 1],
                        y, adjusted, dx, ratio,
                    )
                    if crossing <= starts[envelope_size - 1]:
                        envelope_size -= 1
                    else:
                        break
                if envelope_size == 0:
                    sites[0], starts[0], values[0] = y, y, adjusted
                    envelope_size = 1
                else:
                    sites[envelope_size] = y
                    starts[envelope_size] = crossing
                    values[envelope_size] = adjusted
                    envelope_size += 1

            envelope_index = 0
            for y in range(SIZE + 1):
                while (envelope_index + 1 < envelope_size
                       and y >= starts[envelope_index + 1]):
                    envelope_index += 1
                source_y = sites[envelope_index]
                if source_y > y:
                    continue
                candidate = (
                    values[envelope_index]
                    - ratio * DISTANCES[dx, y - source_y]
                    + half_dx * y
                )
                if candidate > best[y]:
                    best[y] = candidate
                    best_x[y] = x_source
                    best_y[y] = source_y
        scores[x_destination] = best
        parent_x[x_destination] = best_x
        parent_y[x_destination] = best_y

    path_x = np.empty(SIZE + 2, dtype=np.int16)
    path_y = np.empty(SIZE + 2, dtype=np.int16)
    count = 0
    x = y = SIZE
    while x:
        path_x[count], path_y[count] = x, y
        x, y = parent_x[x, y], parent_y[x, y]
        count += 1
    path_x[count], path_y[count] = 0, y
    count += 1

    area = 0.0
    perimeter = float(path_y[count - 1])
    for index in range(count - 1, 0, -1):
        x1, y1 = path_x[index], path_y[index]
        x2, y2 = path_x[index - 1], path_y[index - 1]
        dx, dy = x2 - x1, y2 - y1
        area += (y1 + y2) * dx * 0.5
        perimeter += DISTANCES[dx, abs(dy)]
    return area, perimeter


def maximum_area_perimeter_ratio() -> float:
    ratio = (
        (250_000 - 4 * 75 * 75 / 2)
        / (1400 + 300 * sqrt(2))
    )
    for _ in range(12):
        area, perimeter = _best_shape(ratio)
        following = area / perimeter
        if abs(following - ratio) < 5e-13:
            return following
        ratio = following
    return ratio


if __name__ == "__main__":
    print(f"{maximum_area_perimeter_ratio():.8f}")
