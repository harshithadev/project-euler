"""
Project Euler Problem 310: Nim Square
https://projecteuler.net/problem=310

Count losing ordered heap sizes 0<=a<=b<=c<=100,000.

Answer: 2586528661783
"""
from math import isqrt


def _grundy_values(limit: int):
    squares = [value * value for value in range(1, isqrt(limit) + 1)]
    grundy = [0] * (limit + 1)
    seen = [0] * 128
    for heap in range(1, limit + 1):
        for square in squares:
            if square > heap:
                break
            value = grundy[heap - square]
            if value >= len(seen):
                seen.extend([0] * len(seen))
            seen[value] = heap
        mex = 0
        while seen[mex] == heap:
            mex += 1
        grundy[heap] = mex
    return grundy


def losing_nim_square_count(limit: int) -> int:
    grundy = _grundy_values(limit)
    state_count = 1
    while state_count <= max(grundy):
        state_count *= 2
    prefix = [0] * state_count
    suffix = [0] * state_count
    for value in grundy:
        suffix[value] += 1

    total = 0
    for middle in grundy:
        prefix[middle] += 1
        for left, count in enumerate(prefix):
            total += count * suffix[left ^ middle]
        suffix[middle] -= 1
    return total


if __name__ == "__main__":
    print(losing_nim_square_count(100_000))
