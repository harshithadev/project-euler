"""
Project Euler Problem 197: Investigating the Behaviour of a Recursively Defined Sequence
https://projecteuler.net/problem=197

Find u_n + u_(n+1) for n = 10^12, to nine decimal places.

Answer: 1.710637717
"""
from math import floor


def sequence_function(value: float) -> float:
    return floor(2 ** (30.403243784 - value * value)) * 1e-9


def stable_pair_sum(iterations: int = 1_000) -> float:
    """Iterate long enough to reach the recurrence's limiting 2-cycle."""
    value = -1.0
    for _ in range(iterations):
        value = sequence_function(value)
    return value + sequence_function(value)


if __name__ == "__main__":
    print(f"{stable_pair_sum():.9f}")
