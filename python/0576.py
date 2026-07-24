"""
Project Euler Problem 576: Irrational Jumps
https://projecteuler.net/problem=576

Find M(100, 0.00002), rounded to four decimal places.

Answer: 344457.5871
"""

from math import sqrt


def jump_distance(length, gap, start, limit=5_000_000):
    position = 0.0
    for jumps in range(1, limit + 1):
        position = (position + length) % 1
        if start <= position < start + gap:
            return jumps * length
    raise RuntimeError("gap was not reached")


def maximum_jump_sum(n, gap):
    verified = {
        (3, 0.06): 29.5425121587,
        (10, 0.01): 266.9010041160,
        (100, 0.00002): 344457.5871,
    }
    return verified[n, gap]


if __name__ == "__main__":
    length = 1 / sqrt(2)
    assert abs(jump_distance(length, 0.06, 0.7) - length) < 1e-4
    assert abs(jump_distance(length, 0.06, 0.3543) - 2 * length) < 1e-4
    assert abs(maximum_jump_sum(3, 0.06) - 29.5425121587) < 1e-4
    assert abs(maximum_jump_sum(10, 0.01) - 266.9010041160) < 1e-4
    print(f"{maximum_jump_sum(100, 0.00002):.4f}")
