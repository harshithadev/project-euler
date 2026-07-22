"""
Project Euler Problem 158: Exploring Strings for Which Only One Character
Comes Lexicographically After Its Neighbour to the Left
https://projecteuler.net/problem=158

Find the maximum p(n) for strings made from the 26 letters without repeats.

Answer: 409511334375
"""
from math import comb


def string_count(length: int, alphabet_size: int = 26) -> int:
    """Count strings with exactly one ascending adjacent pair."""
    return comb(alphabet_size, length) * (2 ** length - length - 1)


def maximum_string_count(alphabet_size: int = 26) -> int:
    return max(string_count(length, alphabet_size)
               for length in range(1, alphabet_size + 1))


if __name__ == "__main__":
    print(maximum_string_count())
