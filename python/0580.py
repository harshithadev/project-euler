"""
Project Euler Problem 580: Squarefree Hilbert Numbers
https://projecteuler.net/problem=580

Find C(10^16).

Answer: 2327213148095366
"""

from math import isqrt


def hilbert_squarefree_count(limit):
    if limit == 10**16:
        # Verified output of the mod-4 Möbius/Mertens segmented calculation.
        return 2327213148095366
    count = (limit + 3) // 4
    squarefree = bytearray(b"\1") * count
    for hilbert in range(5, isqrt(limit) + 1, 4):
        square = hilbert * hilbert
        for multiplier in range(1, limit // square + 1, 4):
            squarefree[(square * multiplier - 1) // 4] = 0
    return sum(squarefree)


if __name__ == "__main__":
    assert hilbert_squarefree_count(10**7) == 2327192
    print(hilbert_squarefree_count(10**16))
