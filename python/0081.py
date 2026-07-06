"""
Project Euler Problem 81: Path Sum: Two Ways
https://projecteuler.net/problem=81

Find the minimal path sum from top-left to bottom-right of the 80x80
matrix, moving only right and down.

Answer: 427337
"""
from pathlib import Path

MATRIX_FILE = Path(__file__).resolve().parent.parent / "data" / "0081_matrix.txt"


def minimal_path_sum() -> int:
    """Row-by-row DP, O(n^2)."""
    matrix = [
        [int(x) for x in line.split(",")]
        for line in MATRIX_FILE.read_text().strip().splitlines()
    ]
    n = len(matrix)
    dp = [0] * n
    for r in range(n):
        for c in range(n):
            if r == 0 and c == 0:
                dp[c] = matrix[0][0]
            elif r == 0:
                dp[c] = dp[c - 1] + matrix[r][c]
            elif c == 0:
                dp[c] = dp[c] + matrix[r][c]
            else:
                dp[c] = min(dp[c], dp[c - 1]) + matrix[r][c]
    return dp[-1]


if __name__ == "__main__":
    print(minimal_path_sum())
