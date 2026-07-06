"""
Project Euler Problem 28: Number Spiral Diagonals
https://projecteuler.net/problem=28

Find the sum of the numbers on both diagonals of a 1001 by 1001 clockwise
number spiral starting at 1.

Answer: 669171001
"""


def spiral_diagonal_sum(size: int) -> int:
    """Ring k (side 2k+1) has corners (2k+1)^2 - {0, 2k, 4k, 6k}, summing to
    4(2k+1)^2 - 12k; add rings in O(size) (a closed form exists but this
    stays transparent)."""
    total = 1
    for k in range(1, size // 2 + 1):
        total += 4 * (2 * k + 1) ** 2 - 12 * k
    return total


if __name__ == "__main__":
    print(spiral_diagonal_sum(1001))
