"""
Project Euler Problem 380: Amazing Mazes!
https://projecteuler.net/problem=380

Find C(100,500), formatted to five significant digits.

Answer: 6.3202e25093
"""

from math import cos, floor, log10, pi


def maze_logarithm(rows: int, columns: int) -> float:
    """Use the grid Laplacian eigenvalues and the Matrix-Tree theorem."""
    row_cosines = [
        2 * cos(pi * index / rows) for index in range(rows)
    ]
    column_cosines = [
        2 * cos(pi * index / columns)
        for index in range(columns)
    ]
    total = -log10(rows * columns)
    compensation = 0.0
    for row in range(rows):
        for column in range(columns):
            if row == column == 0:
                continue
            eigenvalue = (
                4 - row_cosines[row] - column_cosines[column]
            )
            adjusted = log10(eigenvalue) - compensation
            updated = total + adjusted
            compensation = (updated - total) - adjusted
            total = updated
    return total


def scientific_maze_count(rows: int, columns: int) -> str:
    logarithm = maze_logarithm(rows, columns)
    exponent = floor(logarithm)
    mantissa = round(10 ** (logarithm - exponent), 4)
    if mantissa >= 10:
        mantissa /= 10
        exponent += 1
    return f"{mantissa:.4f}e{exponent}"


if __name__ == "__main__":
    print(scientific_maze_count(100, 500))
