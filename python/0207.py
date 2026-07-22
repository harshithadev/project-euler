"""
Project Euler Problem 207: Integer Partition Equations
https://projecteuler.net/problem=207

Find the smallest m for which P(m) < 1/12345.

Answer: 44043947822
"""


def partition_threshold(max_numerator: int, denominator: int) -> int:
    """Find the first partition boundary below the requested proportion."""
    perfect = 0
    value = 2

    while True:
        if value & (value - 1) == 0:
            perfect += 1
        partitions = value - 1
        if perfect * denominator < max_numerator * partitions:
            return value * (value - 1)
        value += 1


if __name__ == "__main__":
    print(partition_threshold(1, 12_345))
