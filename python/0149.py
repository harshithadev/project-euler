"""
Project Euler Problem 149: Maximum-sum Subsequence
https://projecteuler.net/problem=149

Find the maximum adjacent subsequence sum in every horizontal, vertical, and
diagonal direction of the generated 2000 by 2000 table.

Answer: 52852124
"""


def lagged_fibonacci_values(count: int):
    lag = []
    for k in range(1, min(count, 55) + 1):
        value = (100_003 - 200_003 * k + 300_007 * k ** 3) % 1_000_000 - 500_000
        lag.append(value)
        yield value
    for k in range(56, count + 1):
        value = (lag[(k - 25) % 55] + lag[(k - 56) % 55] + 1_000_000) % 1_000_000 - 500_000
        lag[(k - 1) % 55] = value
        yield value


def maximum_grid_subsequence(size: int) -> int:
    """Stream the generator row by row while maintaining Kadane states for
    columns and both diagonal families, so the 4-million-cell grid is not stored."""
    values = lagged_fibonacci_values(size * size)
    vertical = [0] * size
    diagonal = [0] * size
    anti_diagonal = [0] * size
    best = -10 ** 9

    for _ in range(size):
        horizontal = 0
        next_diagonal = [0] * size
        next_anti_diagonal = [0] * size
        for column in range(size):
            value = next(values)
            horizontal = max(value, horizontal + value)
            vertical[column] = max(value, vertical[column] + value)
            next_diagonal[column] = max(
                value,
                (diagonal[column - 1] if column else 0) + value,
            )
            next_anti_diagonal[column] = max(
                value,
                (anti_diagonal[column + 1] if column + 1 < size else 0) + value,
            )
            best = max(
                best,
                horizontal,
                vertical[column],
                next_diagonal[column],
                next_anti_diagonal[column],
            )
        diagonal, anti_diagonal = next_diagonal, next_anti_diagonal
    return best


if __name__ == "__main__":
    print(maximum_grid_subsequence(2000))
