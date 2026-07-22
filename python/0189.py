"""
Project Euler Problem 189: Tri-colouring a Triangular Grid
https://projecteuler.net/problem=189

Count proper three-colourings of the triangular grid with side length 8.

Answer: 10834893628237824
"""
import numpy as np


def colour_profiles(length: int) -> np.ndarray:
    """Return every ternary colour profile of the upward triangles in a row."""
    values = np.arange(3 ** length, dtype=np.int32)
    profiles = np.empty((len(values), length), dtype=np.int8)
    for position in range(length - 1, -1, -1):
        profiles[:, position] = values % 3
        values //= 3
    return profiles


def triangular_grid_colourings(side_length: int) -> int:
    """Transfer between upward-triangle profiles, summing intervening colours."""
    previous_profiles = colour_profiles(1)
    counts = np.ones(3, dtype=np.int64)
    for row in range(2, side_length + 1):
        current_profiles = colour_profiles(row)
        transition = np.ones(
            (len(current_profiles), len(previous_profiles)),
            dtype=np.uint8,
        )
        for position in range(row - 1):
            left = current_profiles[:, position, None]
            right = current_profiles[:, position + 1, None]
            above = previous_profiles[None, :, position]
            all_same = (left == right) & (left == above)
            all_different = (left != right) & (left != above) & (right != above)
            # The downward triangle can use any colour absent from these three.
            transition *= (1 + all_same - all_different).astype(np.uint8)
        counts = transition @ counts
        previous_profiles = current_profiles
    return int(counts.sum())


if __name__ == "__main__":
    print(triangular_grid_colourings(8))
