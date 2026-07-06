"""
Project Euler Problem 82: Path Sum: Three Ways
https://projecteuler.net/problem=82

Find the minimal path sum from any cell in the left column to any cell in
the right column, moving up, down, and right.

Answer: 260324
"""
from pathlib import Path

MATRIX_FILE = Path(__file__).resolve().parent.parent / "data" / "0082_matrix.txt"


def minimal_path_sum() -> int:
    """Column-by-column DP: entering column c, each row's best is the min of
    (left neighbour) and running up/down accumulations within the column."""
    matrix = [
        [int(x) for x in line.split(",")]
        for line in MATRIX_FILE.read_text().strip().splitlines()
    ]
    n = len(matrix)
    dp = [matrix[r][0] for r in range(n)]
    for c in range(1, n):
        new = [0] * n
        new[0] = dp[0] + matrix[0][c]
        for r in range(1, n):  # coming from left or from above
            new[r] = min(dp[r], new[r - 1]) + matrix[r][c]
        for r in range(n - 2, -1, -1):  # allow coming from below
            new[r] = min(new[r], new[r + 1] + matrix[r][c])
        dp = new
    return min(dp)


if __name__ == "__main__":
    print(minimal_path_sum())
