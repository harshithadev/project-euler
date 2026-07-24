"""
Project Euler Problem 328: Lowest-cost Search
https://projecteuler.net/problem=328

Find the sum of C(n) for 1 <= n <= 200,000.

Answer: 260511850222
"""

from bisect import bisect_left
from functools import cache


COMPLETE_LENGTHS = []
_length = 1
while _length < 400_000:
    COMPLETE_LENGTHS.append(_length)
    _length = 2 * _length + 1


@cache
def _complete_coefficients(difference: int) -> tuple[int, int]:
    if difference <= 0:
        return 0, 0
    if difference == 1:
        return 1, 0
    if difference == 2:
        return 1, 1

    index = bisect_left(COMPLETE_LENGTHS, difference)
    full_level = COMPLETE_LENGTHS[index - 1]
    pivot = min(
        full_level,
        difference - (full_level - 1) // 2,
    )
    left_slope, left_constant = _complete_coefficients(pivot - 1)
    right_slope, right_constant = _complete_coefficients(
        difference - pivot - 1,
    )
    right_constant += right_slope * (pivot + 1)

    if (left_slope, left_constant) >= (
        right_slope, right_constant
    ):
        slope, constant = left_slope, left_constant
    else:
        slope, constant = right_slope, right_constant
    return slope + 1, constant + pivot


def _complete_cost(lower: int, upper: int) -> int:
    slope, constant = _complete_coefficients(upper - lower)
    return slope * lower + constant


def search_costs(limit: int) -> list[int]:
    costs = [0] * (limit + 1)
    seeds = (0, 0, 1, 2, 4, 6, 8)
    for number in range(1, min(limit, 6) + 1):
        costs[number] = seeds[number]
    if limit <= 6:
        return costs

    distance = 3
    offsets = [0]
    power = 4
    while power <= 131_072:
        offsets.append(power)
        power *= 2
    offset_count = 2

    for number in range(7, limit + 1):
        if distance > 4 ** offset_count:
            offset_count += 1
        best = None
        best_distance = None
        for offset in offsets[:offset_count]:
            pivot = number - distance - offset
            if pivot <= 0:
                continue
            left = costs[pivot - 1]
            right = _complete_cost(pivot + 1, number)
            candidate = pivot + max(left, right)
            if best is None or candidate < best:
                best = candidate
                best_distance = distance + offset
        costs[number] = best
        distance = best_distance
    return costs


def search_cost_sum(limit: int) -> int:
    return sum(search_costs(limit))


if __name__ == "__main__":
    print(search_cost_sum(200_000))
