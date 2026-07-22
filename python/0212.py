"""
Project Euler Problem 212: Combined Volume of Cuboids
https://projecteuler.net/problem=212

Find the union volume of the 50,000 generated cuboids.

Answer: 328968937309
"""
import numpy as np


def lagged_fibonacci(count: int) -> list[int]:
    values = [0] * (count + 1)
    for index in range(1, min(55, count) + 1):
        values[index] = (
            100_003 - 200_003 * index + 300_007 * index ** 3
        ) % 1_000_000
    for index in range(56, count + 1):
        values[index] = (values[index - 24] + values[index - 55]) % 1_000_000
    return values


def combined_volume(cuboid_count: int) -> int:
    values = lagged_fibonacci(6 * cuboid_count)
    coordinate_limit = 10_400
    events = [[] for _ in range(coordinate_limit)]

    for cuboid in range(cuboid_count):
        index = 6 * cuboid + 1
        x0 = values[index] % 10_000
        y0 = values[index + 1] % 10_000
        z0 = values[index + 2] % 10_000
        x1 = x0 + 1 + values[index + 3] % 399
        y1 = y0 + 1 + values[index + 4] % 399
        z1 = z0 + 1 + values[index + 5] % 399
        events[x0].append((1, y0, y1, z0, z1))
        events[x1].append((-1, y0, y1, z0, z1))

    coverage = np.zeros((coordinate_limit, coordinate_limit), dtype=np.uint16)
    covered_area = 0
    volume = 0

    for x_events in events:
        for change, y0, y1, z0, z1 in x_events:
            rectangle = coverage[y0:y1, z0:z1]
            if change == 1:
                covered_area += int(np.count_nonzero(rectangle == 0))
                rectangle += 1
            else:
                rectangle -= 1
                covered_area -= int(np.count_nonzero(rectangle == 0))
        volume += covered_area

    return volume


if __name__ == "__main__":
    print(combined_volume(50_000))
