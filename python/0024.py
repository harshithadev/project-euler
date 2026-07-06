"""
Project Euler Problem 24: Lexicographic Permutations
https://projecteuler.net/problem=24

What is the millionth lexicographic permutation of the digits 0-9?

Answer: 2783915460
"""
from math import factorial


def nth_permutation(digits: str, n: int) -> str:
    """Factorial number system: each digit index is n // (k-1)! into the
    remaining pool. O(k^2) versus generating 10! permutations."""
    n -= 1  # zero-based rank
    pool = list(digits)
    out = []
    for k in range(len(pool), 0, -1):
        idx, n = divmod(n, factorial(k - 1))
        out.append(pool.pop(idx))
    return "".join(out)


if __name__ == "__main__":
    print(nth_permutation("0123456789", 1_000_000))
