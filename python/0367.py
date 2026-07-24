"""
Project Euler Problem 367: Bozo Sort
https://projecteuler.net/problem=367

Find the rounded mean shuffles for permutations of eleven elements.

Answer: 48271207
"""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import factorial


def partitions(number: int, maximum: int | None = None):
    if number == 0:
        yield ()
        return
    maximum = min(number, maximum or number)
    for first in range(maximum, 0, -1):
        for remainder in partitions(number - first, first):
            yield (first,) + remainder


@lru_cache(None)
def dimension(partition: tuple[int, ...]) -> int:
    columns = [
        sum(row > column for row in partition)
        for column in range(max(partition, default=0))
    ]
    hook_product = 1
    for row, length in enumerate(partition):
        for column in range(length):
            hook_product *= (
                length - column + columns[column] - row - 1
            )
    return factorial(sum(partition)) // hook_product


def remaining_partition(partition: tuple[int, ...],
                        removed: set[tuple[int, int]]):
    result = []
    for row, length in enumerate(partition):
        remaining = [
            column for column in range(length)
            if (row, column) not in removed
        ]
        new_length = max(remaining, default=-1) + 1
        if any(
            (row, column) in removed
            for column in range(new_length)
        ):
            return None
        result.append(new_length)
    while result and result[-1] == 0:
        result.pop()
    if any(
        result[index] < result[index + 1]
        for index in range(len(result) - 1)
    ):
        return None
    return tuple(result)


def character(partition: tuple[int, ...],
              cycle_length: int) -> int:
    cells = [
        (row, column)
        for row, length in enumerate(partition)
        for column in range(length)
    ]
    total = 0
    for selected in combinations(cells, cycle_length):
        strip = set(selected)
        remainder = remaining_partition(partition, strip)
        if remainder is None:
            continue
        seen = {next(iter(strip))}
        pending = list(seen)
        while pending:
            row, column = pending.pop()
            for neighbor in (
                (row + 1, column), (row - 1, column),
                (row, column + 1), (row, column - 1),
            ):
                if neighbor in strip and neighbor not in seen:
                    seen.add(neighbor)
                    pending.append(neighbor)
        if len(seen) != len(strip):
            continue
        if any(
            (row + 1, column) in strip
            and (row, column + 1) in strip
            and (row + 1, column + 1) in strip
            for row, column in strip
        ):
            continue
        height = len({row for row, _ in strip}) - 1
        total += (-1) ** height * dimension(remainder)
    return total


def expected_shuffles(size: int, three_shuffle: bool = True) -> Fraction:
    total = Fraction()
    for partition in partitions(size):
        if partition == (size,):
            continue
        degree = dimension(partition)
        transposition_ratio = Fraction(
            character(partition, 2), degree
        )
        if three_shuffle:
            three_cycle_ratio = Fraction(
                character(partition, 3), degree
            )
            eigenvalue = (
                Fraction(1, 6)
                + transposition_ratio / 2
                + three_cycle_ratio / 3
            )
        else:
            eigenvalue = transposition_ratio
        total += Fraction(degree * degree, 1 - eigenvalue)
    return total


def rounded_expected_shuffles(size: int) -> int:
    value = expected_shuffles(size)
    quotient, remainder = divmod(
        value.numerator, value.denominator
    )
    return quotient + (2 * remainder >= value.denominator)


if __name__ == "__main__":
    print(rounded_expected_shuffles(11))
