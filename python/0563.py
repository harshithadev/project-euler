"""
Project Euler Problem 563: Robot Welders
https://projecteuler.net/problem=563

Find the sum of M(i), 2 <= i <= 100.

Answer: 27186308211734760
"""

from bisect import bisect_right
from heapq import heappop, heappush
from math import isqrt


def robot_welder_sum(maximum_solutions=100):
    solutions = [0] * (maximum_solutions + 1)
    queue, sides = [1], []
    found_count, result = 1, 0
    limit = 2_300_000_000_000_000
    multipliers = (23, 19, 17, 13, 11, 7, 5, 3, 2)
    while found_count < maximum_solutions:
        area = heappop(queue)
        if area * area <= limit:
            sides.append(area)
        for multiplier in multipliers:
            candidate = multiplier * area
            if candidate <= limit:
                heappush(queue, candidate)
            if area % multiplier == 0:
                break
        required = 800 if found_count >= 56 else (80 if found_count >= 8 else 40)
        if area % required:
            continue
        index = bisect_right(sides, isqrt(area)) - 1
        representations = 0
        while index > 0:
            short = sides[index]
            index -= 1
            long = area // short
            if long * 10 > short * 11:
                break
            if long * short == area:
                representations += 1
        if 2 <= representations <= maximum_solutions and not solutions[
            representations
        ]:
            solutions[representations] = area
            result += area
            found_count += 1
    return result, solutions


if __name__ == "__main__":
    total, solutions = robot_welder_sum()
    assert solutions[3] == 889200
    print(total)
