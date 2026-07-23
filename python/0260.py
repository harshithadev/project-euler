"""
Project Euler Problem 260: Stone Game
https://projecteuler.net/problem=260

Sum x+y+z over losing configurations 0<=x<=y<=z<=1000.

Answer: 167542057
"""
import numpy as np
from numba import njit


@njit
def losing_configuration_sum(limit: int) -> int:
    # Each mask records whether a previously discovered losing position can be
    # reached by removing equally from one, two, or all three selected piles.
    one_pile = np.zeros((limit + 1, limit + 1), dtype=np.uint8)
    two_piles = np.zeros_like(one_pile)
    three_piles = np.zeros_like(one_pile)
    total = 0

    for x in range(limit + 1):
        for y in range(x, limit + 1):
            if one_pile[x, y]:
                continue
            for z in range(y, limit + 1):
                if one_pile[y, z] or one_pile[x, z] or one_pile[x, y]:
                    continue
                if (
                    two_piles[y - x, z]
                    or two_piles[z - y, x]
                    or two_piles[z - x, y]
                ):
                    continue
                if three_piles[y - x, z - x]:
                    continue

                total += x + y + z
                one_pile[y, z] = one_pile[x, z] = one_pile[x, y] = 1
                two_piles[y - x, z] = 1
                two_piles[z - y, x] = 1
                two_piles[z - x, y] = 1
                three_piles[y - x, z - x] = 1
    return total


if __name__ == "__main__":
    print(losing_configuration_sum(1000))
