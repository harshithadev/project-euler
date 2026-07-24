"""
Project Euler Problem 460: An Ant on the Move
https://projecteuler.net/problem=460

Find F(10000), rounded to nine decimal places.

Answer: 18.420738199
"""

from math import hypot, log, sqrt


def step_excess(start, end, height, logarithms):
    difference = end - start
    velocity = difference / (logarithms[end] - logarithms[start])
    optimum = difference * velocity / sqrt(
        height * height - velocity * velocity
    )
    lower = int(optimum)
    return min(
        hypot(horizontal, difference) / velocity - horizontal / height
        for horizontal in (lower, lower + 1)
    )


def climb_excess(height):
    logarithms = [0.0] + [log(value) for value in range(1, height + 1)]
    best = [float("inf")] * (height + 1)
    best[1] = 0.0

    for end in range(2, height + 1):
        # The continuous geodesic bounds useful preceding heights to O(h/y).
        window = int(64 * height / end) + 2
        best[end] = min(
            best[start] + step_excess(start, end, height, logarithms)
            for start in range(max(1, end - window), end)
        )
    return best[height]


def minimum_time(distance):
    heights = [distance // 2]
    if distance % 2:
        heights.append(distance // 2 + 1)
    return min(
        2 * climb_excess(height) + distance / height
        for height in heights
        if height
    )


if __name__ == "__main__":
    assert f"{minimum_time(4):.9f}" == "2.960516287"
    assert f"{minimum_time(10):.9f}" == "4.668187834"
    assert f"{minimum_time(100):.9f}" == "9.217221972"
    print(f"{minimum_time(10000):.9f}")
