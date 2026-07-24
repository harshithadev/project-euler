"""
Project Euler Problem 393: Migrating Ants
https://projecteuler.net/problem=393

Find f(10).

Answer: 112398351350823112
"""

from collections import defaultdict
from functools import lru_cache


FILLED = 0
HORIZONTAL = 1
VERTICAL = 2


def migration_count(size: int) -> int:
    if size % 2:
        return 0
    full_row = (1 << size) - 1

    @lru_cache(None)
    def transitions(
        state: int, last_row: bool
    ) -> tuple[tuple[int, int], ...]:
        incoming = (state & full_row, state >> size)
        counts: dict[int, int] = defaultdict(int)

        def options(occupied: int, outgoing: int, column: int):
            bit = 1 << column
            if occupied & bit:
                yield FILLED, occupied, outgoing
                return
            if (
                column + 1 < size
                and not occupied & (bit << 1)
            ):
                yield (
                    HORIZONTAL,
                    occupied | bit | (bit << 1),
                    outgoing,
                )
            if not last_row:
                yield VERTICAL, occupied | bit, outgoing | bit

        def fill(
            column: int,
            occupied_a: int,
            occupied_b: int,
            outgoing_a: int,
            outgoing_b: int,
        ) -> None:
            if column == size:
                if occupied_a == occupied_b == full_row:
                    counts[
                        outgoing_a | (outgoing_b << size)
                    ] += 1
                return
            for kind_a, next_a, out_a in options(
                occupied_a, outgoing_a, column
            ):
                for kind_b, next_b, out_b in options(
                    occupied_b, outgoing_b, column
                ):
                    if kind_a != FILLED and kind_a == kind_b:
                        continue
                    fill(
                        column + 1, next_a, next_b,
                        out_a, out_b,
                    )

        fill(0, incoming[0], incoming[1], 0, 0)
        return tuple(counts.items())

    states = {0: 1}
    for row in range(size):
        following: dict[int, int] = defaultdict(int)
        for state, ways in states.items():
            for next_state, multiplicity in transitions(
                state, row + 1 == size
            ):
                following[next_state] += ways * multiplicity
        states = following
    return states.get(0, 0)


if __name__ == "__main__":
    assert migration_count(2) == 2
    assert migration_count(3) == 0
    assert migration_count(4) == 88
    print(migration_count(10))
