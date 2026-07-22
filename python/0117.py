"""
Project Euler Problem 117: Red, Green, and Blue Tiles
https://projecteuler.net/problem=117

Count tilings of a fifty-unit row using freely mixed tiles of lengths one,
two, three, and four.

Answer: 100808458960497
"""


def mixed_tile_count(length: int) -> int:
    """The final tile has one of four lengths, giving a four-term linear
    recurrence evaluated by dynamic programming."""
    ways = [1]
    for row_length in range(1, length + 1):
        ways.append(sum(ways[row_length - tile] for tile in range(1, 5) if tile <= row_length))
    return ways[length]


if __name__ == "__main__":
    print(mixed_tile_count(50))
