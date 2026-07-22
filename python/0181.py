"""
Project Euler Problem 181: Grouping Two Different Coloured Objects
https://projecteuler.net/problem=181

Count unordered groupings of 60 black and 40 white objects.

Answer: 83735848679360680
"""


def grouping_count(black_objects: int, white_objects: int) -> int:
    """Multiply the bivariate generating factors for every group type."""
    ways = [[0] * (white_objects + 1) for _ in range(black_objects + 1)]
    ways[0][0] = 1
    for group_black in range(black_objects + 1):
        for group_white in range(white_objects + 1):
            if group_black == group_white == 0:
                continue
            for black in range(group_black, black_objects + 1):
                current = ways[black]
                previous = ways[black - group_black]
                for white in range(group_white, white_objects + 1):
                    current[white] += previous[white - group_white]
    return ways[black_objects][white_objects]


if __name__ == "__main__":
    print(grouping_count(60, 40))
