"""
Project Euler Problem 162: Hexadecimal Numbers
https://projecteuler.net/problem=162

Count hexadecimal numbers of at most 16 digits containing 0, 1, and A.

Answer: 3D58725572C62302
"""


def hexadecimal_count(maximum_digits: int) -> int:
    """Track which of the three required digits has appeared."""
    required_bits = {0: 1, 1: 2, 10: 4}
    states = [0] * 8
    total = 0
    for first in range(1, 16):
        states[required_bits.get(first, 0)] += 1
    total += states[7]

    for _ in range(1, maximum_digits):
        next_states = [0] * 8
        for mask, count in enumerate(states):
            for digit in range(16):
                next_states[mask | required_bits.get(digit, 0)] += count
        states = next_states
        total += states[7]
    return total


if __name__ == "__main__":
    print(f"{hexadecimal_count(16):X}")
