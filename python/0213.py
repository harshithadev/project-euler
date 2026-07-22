"""
Project Euler Problem 213: Flea Circus
https://projecteuler.net/problem=213

Find the expected number of unoccupied squares after 50 jumps on a 30x30 grid.

Answer: 330.721154
"""
import numpy as np


def expected_empty_squares(size: int, jumps: int) -> float:
    flea_count = size * size
    probabilities = np.eye(flea_count, dtype=np.float64).reshape(
        flea_count, size, size
    )
    degrees = np.full((size, size), 4, dtype=np.float64)
    degrees[0, :] -= 1
    degrees[-1, :] -= 1
    degrees[:, 0] -= 1
    degrees[:, -1] -= 1

    for _ in range(jumps):
        next_probabilities = np.zeros_like(probabilities)
        weighted = probabilities / degrees
        next_probabilities[:, 1:, :] += weighted[:, :-1, :]
        next_probabilities[:, :-1, :] += weighted[:, 1:, :]
        next_probabilities[:, :, 1:] += weighted[:, :, :-1]
        next_probabilities[:, :, :-1] += weighted[:, :, 1:]
        probabilities = next_probabilities

    return float(np.prod(1 - probabilities, axis=0).sum())


if __name__ == "__main__":
    print(f"{expected_empty_squares(30, 50):.6f}")
