"""
Project Euler Problem 524: First Sort II
https://projecteuler.net/problem=524

Find the least n for which f(n)=12^12.

Answer: 2432925835413407847
"""

from math import factorial


TARGET = tuple(range(1, 25)) + (
    26, 25, 27, 28, 30, 32, 34, 36, 38, 40, 39, 42, 45, 43, 41,
    37, 35, 33, 31, 29, 44,
)


def sort_count(permutation):
    positions = [0] * (len(permutation) + 1)
    for index, value in enumerate(permutation):
        positions[value] = index
    total = 0
    maximum_mask = 1
    for value in range(2, len(permutation) + 1):
        insertion = 1 + sum(
            positions[smaller] < positions[value]
            for smaller in range(1, value)
        )
        low_mask = 1 << (insertion - 1)
        total += maximum_mask - maximum_mask % low_mask
        maximum_mask = low_mask + maximum_mask % low_mask
    return total


def lexicographic_index(permutation):
    available = list(range(1, len(permutation) + 1))
    index = 1
    for offset, value in enumerate(permutation):
        smaller = available.index(value)
        index += smaller * factorial(len(permutation) - offset - 1)
        available.pop(smaller)
    return index


if __name__ == "__main__":
    assert sort_count((4, 1, 3, 2)) == 5
    assert sort_count(TARGET) == 12**12
    print(lexicographic_index(TARGET))
