"""
Project Euler Problem 116: Red, Green or Blue Tiles
https://projecteuler.net/problem=116

Count replacements in a fifty-unit row using tiles of length two, three, or
four, without mixing tile lengths and using at least one coloured tile.

Answer: 20492570929
"""


def single_colour_replacements(length: int) -> int:
    """For each coloured tile length, a two-term tiling recurrence counts it
    alongside unit grey tiles; subtract the all-grey arrangement."""
    total = 0
    for tile in (2, 3, 4):
        ways = [1]
        for row_length in range(1, length + 1):
            ways.append(ways[-1] + (ways[row_length - tile] if row_length >= tile else 0))
        total += ways[length] - 1
    return total


if __name__ == "__main__":
    print(single_colour_replacements(50))
