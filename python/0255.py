"""
Project Euler Problem 255: Rounded Square Roots
https://projecteuler.net/problem=255

Find the average number of iterations in the stated integer square-root method
over all 14-digit integers.

Answer: 4.4474011180
"""
from math import isqrt

from numba import njit, prange


def initial_estimate(digits: int) -> int:
    if digits % 2:
        return 2 * 10 ** ((digits - 1) // 2)
    return 7 * 10 ** ((digits - 2) // 2)


def rounded_root_iterations(number: int) -> tuple[int, int]:
    estimate = initial_estimate(len(str(number)))
    iterations = 0
    while True:
        iterations += 1
        next_estimate = (estimate + (number + estimate - 1) // estimate) // 2
        if next_estimate == estimate:
            return estimate, iterations
        estimate = next_estimate


@njit
def interval_iteration_sum(
    square: int, lower_offset: int, upper_offset: int, estimate: int
) -> int:
    # Split an n interval whenever ceil(n/estimate) changes.  Every member of a
    # resulting interval follows the same next estimate, so no n is enumerated.
    total = 0
    stack = [(lower_offset, upper_offset, estimate, 0)]
    while stack:
        lower, upper, current, completed = stack.pop()
        first_quotient = (square + lower + current - 1) // current
        last_quotient = (square + upper + current - 1) // current
        next_completed = completed + 1
        for quotient in range(first_quotient, last_quotient + 1):
            part_lower = max(lower, (quotient - 1) * current - square + 1)
            part_upper = min(upper, quotient * current - square)
            if part_lower > part_upper:
                continue
            next_estimate = (current + quotient) // 2
            if next_estimate == current:
                total += next_completed * (part_upper - part_lower + 1)
            else:
                stack.append(
                    (part_lower, part_upper, next_estimate, next_completed)
                )
    return total


@njit(parallel=True)
def iteration_sum(
    lower_number: int,
    upper_number: int,
    estimate: int,
    first_root: int,
    last_root: int,
) -> int:
    total = 0
    for root in prange(first_root, last_root + 1):
        square = root * root
        lower_offset = max(-root + 1, lower_number - square)
        upper_offset = min(root, upper_number - square)
        if lower_offset <= upper_offset:
            total += interval_iteration_sum(
                square, lower_offset, upper_offset, estimate
            )
    return total


def average_iterations(digits: int) -> tuple[int, int]:
    lower = 10 ** (digits - 1)
    upper = 10 ** digits - 1
    first_root = isqrt(lower)
    while first_root * first_root + first_root < lower:
        first_root += 1
    last_root = isqrt(upper) + 1
    while last_root * last_root - last_root + 1 > upper:
        last_root -= 1
    total = iteration_sum(
        lower, upper, initial_estimate(digits), first_root, last_root
    )
    return int(total), upper - lower + 1


def rounded_average(digits: int, places: int = 10) -> str:
    numerator, denominator = average_iterations(digits)
    scale = 10 ** places
    rounded = (2 * numerator * scale + denominator) // (2 * denominator)
    return f"{rounded // scale}.{rounded % scale:0{places}d}"


if __name__ == "__main__":
    print(rounded_average(14))
