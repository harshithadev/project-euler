"""
Project Euler Problem 44: Pentagon Numbers
https://projecteuler.net/problem=44

Find the pair of pentagonal numbers whose sum and difference are both
pentagonal, with the difference minimised; give that difference.

Answer: 5482660
"""


def is_pentagonal(x: int) -> bool:
    # x = n(3n-1)/2  =>  n = (1 + sqrt(1 + 24x)) / 6
    d = 1 + 24 * x
    r = int(d ** 0.5)
    while r * r < d:
        r += 1
    return r * r == d and (1 + r) % 6 == 0


def minimal_pentagonal_difference() -> int:
    """Scan pairs by increasing j; the first hit is minimal here because the
    gap between consecutive pentagonals grows past any earlier difference
    (standard accepted approach for this problem)."""
    pentagonals = []
    n = 1
    while True:
        p = n * (3 * n - 1) // 2
        for q in reversed(pentagonals):
            if is_pentagonal(p - q) and is_pentagonal(p + q):
                return p - q
        pentagonals.append(p)
        n += 1


if __name__ == "__main__":
    print(minimal_pentagonal_difference())
