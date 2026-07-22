"""
Project Euler Problem 150: Sub-triangle Sums
https://projecteuler.net/problem=150

Find the minimum sum of a downward-pointing sub-triangle in the generated
one-thousand-row triangular array.

Answer: -271248680
"""


def minimum_subtriangle_sum(rows: int) -> int:
    """Store a prefix sum for each generated row, then extend every possible
    apex downward; each newly added base interval is obtained in O(1)."""
    triangle = []
    state = 0
    for row_length in range(1, rows + 1):
        prefix = [0]
        for _ in range(row_length):
            state = (615_949 * state + 797_807) % (1 << 20)
            prefix.append(prefix[-1] + state - (1 << 19))
        triangle.append(prefix)

    best = float("inf")
    for top in range(rows):
        for column in range(top + 1):
            total = 0
            width = 1
            for bottom in range(top, rows):
                prefix = triangle[bottom]
                total += prefix[column + width] - prefix[column]
                best = min(best, total)
                width += 1
    return int(best)


if __name__ == "__main__":
    print(minimum_subtriangle_sum(1000))
