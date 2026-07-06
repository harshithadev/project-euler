"""
Project Euler Problem 67: Maximum Path Sum II
https://projecteuler.net/problem=67

Find the maximum top-to-bottom total in the 100-row triangle file (too many
paths to brute force).

Answer: 7273
"""
from pathlib import Path

TRIANGLE_FILE = Path(__file__).resolve().parent.parent / "data" / "0067_triangle.txt"


def max_path_sum() -> int:
    """Same bottom-up DP as problem 18: O(rows^2) versus 2^99 paths."""
    triangle = [
        [int(x) for x in line.split()]
        for line in TRIANGLE_FILE.read_text().strip().splitlines()
    ]
    acc = triangle[-1][:]
    for row in reversed(triangle[:-1]):
        acc = [v + max(acc[i], acc[i + 1]) for i, v in enumerate(row)]
    return acc[0]


if __name__ == "__main__":
    print(max_path_sum())
