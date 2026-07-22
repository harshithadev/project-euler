"""
Project Euler Problem 227: The Chase
https://projecteuler.net/problem=227

Find the expected duration of the game with 100 players.

Answer: 3780.618622
"""
import numpy as np


def expected_turns(players: int) -> float:
    if players % 2:
        raise ValueError("the number of players must be even")

    maximum_distance = players // 2
    coefficients = np.eye(maximum_distance, dtype=np.float64)
    constants = np.ones(maximum_distance, dtype=np.float64)
    changes = ((-2, 1), (-1, 8), (0, 18), (1, 8), (2, 1))

    for distance in range(1, maximum_distance + 1):
        row = distance - 1
        for change, numerator in changes:
            moved = (distance + change) % players
            next_distance = min(moved, players - moved)
            if next_distance:
                coefficients[row, next_distance - 1] -= numerator / 36

    expectations = np.linalg.solve(coefficients, constants)
    return float(expectations[-1])


if __name__ == "__main__":
    print(f"{expected_turns(100):.6f}")
