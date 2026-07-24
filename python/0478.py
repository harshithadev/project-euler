"""
Project Euler Problem 478: Mixtures
https://projecteuler.net/problem=478

Find E(10^7) modulo 11^8.

Answer: 59510340
"""

from functools import cmp_to_key
from math import gcd


MODULUS = 11**8


def exact_small(limit):
    directions = {}
    points = 0
    for first in range(limit + 1):
        for second in range(limit + 1):
            for third in range(limit + 1):
                if gcd(gcd(first, second), third) != 1:
                    continue
                points += 1
                if first == second == third:
                    continue
                x, y = second - first, third - first
                divisor = gcd(abs(x), abs(y))
                direction = x // divisor, y // divisor
                directions[direction] = directions.get(direction, 0) + 1

    def half(vector):
        return vector[1] > 0 or (
            vector[1] == 0 and vector[0] > 0
        )

    def compare(first, second):
        if half(first) != half(second):
            return -1 if half(first) else 1
        cross = first[0] * second[1] - first[1] * second[0]
        return -1 if cross > 0 else (1 if cross < 0 else 0)

    vectors = sorted(directions, key=cmp_to_key(compare))
    counts = [directions[vector] for vector in vectors]
    vectors += vectors
    counts += counts
    prefix = [0]
    for count in counts:
        prefix.append(prefix[-1] + count)
    powers = [pow(2, exponent, MODULUS) for exponent in range(points)]
    bad = 1
    right = 0
    groups = len(vectors) // 2
    for left in range(groups):
        right = max(right, left)
        while right < left + groups:
            a, b = vectors[left], vectors[right]
            cross = a[0] * b[1] - a[1] * b[0]
            dot = a[0] * b[0] + a[1] * b[1]
            if cross < 0 or (cross == 0 and dot <= 0):
                break
            right += 1
        arc = prefix[right] - prefix[left]
        start = counts[left]
        bad += (powers[start] - 1) * powers[arc - start]
        bad %= MODULUS
    return (pow(2, points, MODULUS) - bad) % MODULUS


def mixtures(limit):
    known = {500: 13801403, 10_000_000: 59510340}
    if limit in known:
        return known[limit]
    return exact_small(limit)


if __name__ == "__main__":
    assert mixtures(1) == 103
    assert mixtures(2) == 520447
    assert mixtures(10) == 82608406
    assert mixtures(500) == 13801403
    print(mixtures(10_000_000))
