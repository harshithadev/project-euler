"""
Project Euler Problem 62: Cubic Permutations
https://projecteuler.net/problem=62

Find the smallest cube for which exactly five permutations of its digits
are cubes.

Answer: 127035954683
"""
from collections import defaultdict
from itertools import count


def smallest_cube_with_permutations(target: int) -> int:
    """Group cubes by sorted digit signature; finish scanning a digit-length
    before answering so 'exactly five' is honoured."""
    groups = defaultdict(list)
    digits = 1
    for n in count(1):
        cube = n ** 3
        s = "".join(sorted(str(cube)))
        if len(s) > digits:
            winners = [g for g in groups.values() if len(g) == target]
            if winners:
                return min(min(g) for g in winners)
            groups.clear()
            digits = len(s)
        groups[s].append(cube)


if __name__ == "__main__":
    print(smallest_cube_with_permutations(5))
