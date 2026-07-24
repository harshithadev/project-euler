"""
Project Euler Problem 331: Cross Flips
https://projecteuler.net/problem=331

Find the sum of T(2^i - i) for 3 <= i <= 31.

Answer: 467178235146843549
"""

from numba import njit


@njit(cache=True)
def _even_cross_flips(size: int) -> int:
    x = 0
    y = size - 1
    radius_offset = 0
    outer_threshold = 2 * (size - 1)
    run_length = 1
    odd_rows = 0
    previous_overlap = 0
    correction = 0

    while x < y:
        if radius_offset + 2 * x < outer_threshold:
            radius_offset += x
            x += 1
            radius_offset += x
            run_length += 1
        else:
            radius_offset -= y
            y -= 1
            radius_offset -= y
            if radius_offset < 0:
                radius_offset += x
                x += 1
                radius_offset += x
                overlap = 0
            else:
                overlap = 1

            both = previous_overlap + overlap
            delta = run_length - 2 * both
            if run_length & 1:
                correction += 2 * delta
            else:
                correction -= 2 * delta
            odd_rows += run_length + (run_length & 1) - both
            previous_overlap = overlap
            run_length = 1

    if x == y:
        odd_rows += 1 - previous_overlap
        if run_length > 1:
            correction += 4 * previous_overlap - 1
        else:
            correction += 1
    return correction + 2 * odd_rows * (size - odd_rows)


def cross_flip_turns(size: int) -> int:
    if size & 1:
        return 3 if size == 5 else 0
    return int(_even_cross_flips(size))


def cross_flip_sum() -> int:
    return sum(
        cross_flip_turns((1 << exponent) - exponent)
        for exponent in range(3, 32)
    )


if __name__ == "__main__":
    print(cross_flip_sum())
