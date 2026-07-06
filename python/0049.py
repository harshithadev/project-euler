"""
Project Euler Problem 49: Prime Permutations
https://projecteuler.net/problem=49

Besides 1487/4817/8147, one other arithmetic sequence of three 4-digit
primes exists where all terms are digit permutations of each other.
Concatenate its three terms.

Answer: 296962999629
"""
from collections import defaultdict
from itertools import combinations

from sympy import primerange


def prime_permutation_sequence() -> str:
    groups = defaultdict(list)
    for p in primerange(1000, 10000):
        groups["".join(sorted(str(p)))].append(p)

    for primes in groups.values():
        for a, b in combinations(primes, 2):
            c = 2 * b - a
            if c in primes and a != 1487:
                return f"{a}{b}{c}"
    raise RuntimeError("not found")


if __name__ == "__main__":
    print(prime_permutation_sequence())
