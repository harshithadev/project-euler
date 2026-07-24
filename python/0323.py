"""
Project Euler Problem 323: Bitwise-OR Operations on Random Integers
https://projecteuler.net/problem=323

Find the expected time until all 32 accumulated bits are one.

Answer: 6.3551758451
"""


def expected_or_time(bits: int) -> float:
    # E[N] = sum_{round>=0} P(N>round).  A bit is still zero after r
    # rounds with probability 2^-r, independently across the bit positions.
    total = 0.0
    rounds = 0
    while True:
        survival = 1.0 - (1.0 - 0.5 ** rounds) ** bits
        if survival < 1e-13:
            return total
        total += survival
        rounds += 1


if __name__ == "__main__":
    print(f"{expected_or_time(32):.10f}")
