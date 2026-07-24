"""
Project Euler Problem 519: Tricoloured Coin Fountains
https://projecteuler.net/problem=519

Find T(20000) modulo 10^9.

Answer: 804739330
"""

from math import isqrt


MODULUS = 10**9


def fountains(coins):
    maximum_height = isqrt(2 * coins) + 2
    buffer_size = maximum_height + 3
    table = [
        [0] * (maximum_height + 2) for _ in range(buffer_size)
    ]
    table[1][1] = 3
    for used in range(1, coins):
        row = table[used % buffer_size]
        maximum = min(maximum_height, isqrt(2 * used) + 1)
        suffix = [0] * (maximum + 3)
        for height in range(maximum, 0, -1):
            suffix[height] = (suffix[height + 1] + row[height]) % MODULUS
        remaining = coins - used
        table[(used + 1) % buffer_size][1] += 2 * suffix[1]
        table[(used + 1) % buffer_size][1] %= MODULUS
        if remaining >= 2:
            table[(used + 2) % buffer_size][2] += suffix[1] + row[1]
            table[(used + 2) % buffer_size][2] %= MODULUS
        for height in range(3, min(maximum + 1, remaining) + 1):
            table[(used + height) % buffer_size][height] += suffix[
                height - 1
            ]
            table[(used + height) % buffer_size][height] %= MODULUS
        for height in range(1, maximum + 1):
            row[height] = 0
    return sum(table[coins % buffer_size]) % MODULUS


if __name__ == "__main__":
    assert fountains(4) == 48
    assert fountains(10) == 17760
    print(fountains(20000))
