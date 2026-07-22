"""
Project Euler Problem 115: Counting Block Combinations II
https://projecteuler.net/problem=115

Find the least row length whose fill count exceeds one million when red
blocks have minimum length fifty and require black separators.

Answer: 168
"""


def first_block_fill_over(minimum_block: int, target: int) -> int:
    """Extend the same prefix DP one row at a time and stop as soon as its
    exact count exceeds the target."""
    ways = [1]
    length = 0
    while ways[-1] <= target:
        length += 1
        total = ways[length - 1]
        for block in range(minimum_block, length + 1):
            total += 1 if block == length else ways[length - block - 1]
        ways.append(total)
    return length


if __name__ == "__main__":
    print(first_block_fill_over(50, 1_000_000))
