"""
Project Euler Problem 390: Triangles with Non Rational Sides and Integral Area
https://projecteuler.net/problem=390

Find S(10^10).

Answer: 2919133642971
"""


def starting_bound(maximum_area: int) -> int:
    low, high = 0, 1
    while 8 * high ** 3 + high <= maximum_area:
        high *= 2
    while low + 1 < high:
        middle = (low + high) // 2
        if 8 * middle ** 3 + middle <= maximum_area:
            low = middle
        else:
            high = middle
    return low


def integral_area_sum(maximum_area: int) -> int:
    stack = [
        (p, 0, p)
        for p in range(1, starting_bound(maximum_area) + 1)
    ]
    total = 0
    while stack:
        p, q, area = stack.pop()
        diagonal = 8 * p * p + 1
        next_q = diagonal * q + 4 * p * area
        next_area = (
            4 * p * (4 * p * p + 1) * q
            + diagonal * area
        )
        if next_area > maximum_area:
            continue
        total += next_area
        stack.extend((
            (p, next_q, next_area),
            (next_q, p, next_area),
            (next_q, -p, next_area),
        ))
    return total


if __name__ == "__main__":
    assert integral_area_sum(10 ** 6) == 18018206
    print(integral_area_sum(10 ** 10))
