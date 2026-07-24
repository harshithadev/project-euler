"""
Project Euler Problem 334: Spilling the Beans
https://projecteuler.net/problem=334

Find the moves required to stabilize the 1,500 generated bowls.

Answer: 150320021261690835
"""

from collections import defaultdict, deque


def generate_beans(length: int) -> list[int]:
    state = 123_456
    beans = []
    for _ in range(length):
        if state & 1:
            state = (state // 2) ^ 926_252
        else:
            state //= 2
        beans.append((state % (1 << 11)) + 1)
    return beans


def stabilization_moves(beans: list[int]) -> int:
    total_beans = sum(beans)
    first_moment = sum(
        position * count
        for position, count in enumerate(beans)
    )
    initial_second_moment = sum(
        position * position * count
        for position, count in enumerate(beans)
    )

    relative_sum = total_beans * (total_beans + 1) // 2
    relative_square_sum = (
        total_beans
        * (total_beans + 1)
        * (2 * total_beans + 1)
        // 6
    )
    block_start = (first_moment - relative_sum) // total_beans
    hole = (
        (total_beans + 1) * block_start
        + relative_sum
        - first_moment
    )
    if not block_start <= hole <= block_start + total_beans:
        block_start += 1
        hole = (
            (total_beans + 1) * block_start
            + relative_sum
            - first_moment
        )

    final_second_moment = (
        (total_beans + 1) * block_start * block_start
        + 2 * block_start * relative_sum
        + relative_square_sum
        - hole * hole
    )
    return (final_second_moment - initial_second_moment) // 2


def simulate_two_bowls(left: int, right: int) -> int:
    configuration = defaultdict(int, {0: left, 1: right})
    pending = deque((0, 1))
    moves = 0
    while pending:
        position = pending.popleft()
        topplings = configuration[position] // 2
        if topplings == 0:
            continue
        configuration[position] -= 2 * topplings
        configuration[position - 1] += topplings
        configuration[position + 1] += topplings
        moves += topplings
        pending.extend((position - 1, position, position + 1))
    return moves


if __name__ == "__main__":
    print(stabilization_moves(generate_beans(1_500)))
