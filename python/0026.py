"""
Project Euler Problem 26: Reciprocal Cycles
https://projecteuler.net/problem=26

Find the value of d < 1000 for which 1/d contains the longest recurring
cycle in its decimal fraction part.

Answer: 983
"""


def longest_cycle_denominator(limit: int) -> int:
    """The cycle length of 1/d is the multiplicative order of 10 modulo the
    part of d coprime to 10; compute it by long-division remainder tracking."""

    def cycle_length(d: int) -> int:
        while d % 2 == 0:
            d //= 2
        while d % 5 == 0:
            d //= 5
        if d == 1:
            return 0
        # order of 10 mod d
        rem, length = 10 % d, 1
        while rem != 1:
            rem = rem * 10 % d
            length += 1
        return length

    return max(range(2, limit), key=cycle_length)


if __name__ == "__main__":
    print(longest_cycle_denominator(1000))
