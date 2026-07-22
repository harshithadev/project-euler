"""
Project Euler Problem 114: Counting Block Combinations I
https://projecteuler.net/problem=114

Count fillings of a fifty-unit row with red blocks of length at least three,
where consecutive red blocks require a black square between them.

Answer: 16475640049
"""


def block_fill_count(minimum_block: int, length: int) -> int:
    """Dynamic programming conditions on a leading black square or on the
    length of a leading red block plus its required separator."""
    ways = [1]
    for row_length in range(1, length + 1):
        total = ways[row_length - 1]
        for block in range(minimum_block, row_length + 1):
            total += 1 if block == row_length else ways[row_length - block - 1]
        ways.append(total)
    return ways[length]


if __name__ == "__main__":
    print(block_fill_count(3, 50))
