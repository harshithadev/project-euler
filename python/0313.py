"""
Project Euler Problem 313: Sliding Game
https://projecteuler.net/problem=313

Count grids whose minimum move count is p^2 for a prime p<10^6.

Answer: 2057774861813004
"""
from sympy import primerange


def square_move_grid_count(prime_limit: int) -> int:
    # For p>3, solving 6m+2n-13=p² over grid dimensions gives
    # (p²-1)/12 grids after accounting for orientation.  p=3 contributes 2.
    return 2 + sum((prime * prime - 1) // 12
                   for prime in primerange(5, prime_limit))


if __name__ == "__main__":
    print(square_move_grid_count(1_000_000))
