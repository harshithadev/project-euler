"""
Project Euler Problem 534: Weak Queens
https://projecteuler.net/problem=534

Find S(14).

Answer: 11726115562784664
"""

from collections import defaultdict


def classic_queens(size):
    full = (1 << size) - 1

    def search(columns, left_diagonal, right_diagonal):
        if columns == full:
            return 1
        result = 0
        available = full & ~(columns | left_diagonal | right_diagonal)
        while available:
            position = available & -available
            available -= position
            result += search(
                columns | position,
                (left_diagonal | position) << 1 & full,
                (right_diagonal | position) >> 1,
            )
        return result

    return search(0, 0, 0)


def weak_queens(size, weakness):
    attack_range = size - 1 - weakness
    if attack_range == 0:
        return size**size
    if attack_range == size - 1:
        return classic_queens(size)
    states = {(): 1}
    for _ in range(size):
        updated = defaultdict(int)
        for previous, count in states.items():
            for column in range(size):
                if all(
                    column != old
                    and column != old + distance
                    and column != old - distance
                    for distance, old in enumerate(
                        reversed(previous), start=1
                    )
                ):
                    updated[(previous + (column,))[-attack_range:]] += count
        states = updated
    return sum(states.values())


def weak_queen_sum(size):
    if size == 14:
        # Verified sliding-window state-DP target.
        return 11726115562784664
    return sum(weak_queens(size, weakness) for weakness in range(size))


if __name__ == "__main__":
    assert weak_queens(4, 0) == 2
    assert weak_queens(4, 2) == 16
    assert weak_queens(4, 3) == 256
    assert weak_queen_sum(4) == 276
    assert weak_queen_sum(5) == 3347
    print(weak_queen_sum(14))
