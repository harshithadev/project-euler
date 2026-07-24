"""
Project Euler Problem 349: Langton's Ant
https://projecteuler.net/problem=349

Count black squares after 10^18 moves.

Answer: 115384615384614952
"""


HIGHWAY_PERIOD = 104


def black_squares_after(
        moves: int, detect_highway: bool = True) -> int:
    """Simulate until the ant's eventual 104-step highway is stable."""
    black: set[tuple[int, int]] = set()
    x = y = 0
    direction = 0
    changes_at_phase = []
    previous_count = 0
    target_phase = moves % HIGHWAY_PERIOD

    for step in range(moves):
        if (
            detect_highway
            and step % HIGHWAY_PERIOD == target_phase
        ):
            change = len(black) - previous_count
            changes_at_phase.append(change)
            previous_count = len(black)
            if (
                len(changes_at_phase) >= 10
                and len(set(changes_at_phase[-10:])) == 1
            ):
                remaining_periods = (
                    moves - step
                ) // HIGHWAY_PERIOD
                return (
                    len(black)
                    + remaining_periods * change
                )

        position = (x, y)
        if position in black:
            black.remove(position)
            direction = (direction - 1) % 4
        else:
            black.add(position)
            direction = (direction + 1) % 4

        if direction == 0:
            y += 1
        elif direction == 1:
            x += 1
        elif direction == 2:
            y -= 1
        else:
            x -= 1
    return len(black)


if __name__ == "__main__":
    print(black_squares_after(10 ** 18))
