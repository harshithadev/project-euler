"""
Project Euler Problem 15: Lattice Paths
https://projecteuler.net/problem=15

How many routes (only moving right and down) are there through a 20x20 grid?

Answer: 137846528820
"""
from math import comb


def lattice_paths(n: int) -> int:
    """Each route is a choice of which 20 of the 40 steps go right: C(2n, n)."""
    return comb(2 * n, n)


if __name__ == "__main__":
    print(lattice_paths(20))
