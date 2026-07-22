"""
Project Euler Problem 169: Sums of Powers of Two
https://projecteuler.net/problem=169

Count representations of 10^25 using each power of two at most twice.

Answer: 178653872807
"""
from functools import lru_cache


@lru_cache(maxsize=None)
def representation_count(number: int) -> int:
    """Choose zero/one (odd n) or zero/two (even n) copies of 2^0."""
    if number == 0:
        return 1
    if number % 2:
        return representation_count(number // 2)
    return (
        representation_count(number // 2)
        + representation_count(number // 2 - 1)
    )


if __name__ == "__main__":
    print(representation_count(10 ** 25))
