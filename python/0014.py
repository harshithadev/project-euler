"""
Project Euler Problem 14: Longest Collatz Sequence
https://projecteuler.net/problem=14

Which starting number under one million produces the longest Collatz chain?

Answer: 837799
"""


def longest_collatz(limit: int) -> int:
    """Memoize chain lengths below `limit` in a flat list; values above the
    limit are walked without caching (they are rare and shallow)."""
    lengths = [0] * limit
    lengths[1] = 1
    best_start, best_len = 1, 1
    for start in range(2, limit):
        n, steps = start, 0
        while n >= limit or lengths[n] == 0:
            n = n // 2 if n % 2 == 0 else 3 * n + 1
            steps += 1
        total = steps + lengths[n]
        lengths[start] = total
        if total > best_len:
            best_start, best_len = start, total
    return best_start


if __name__ == "__main__":
    print(longest_collatz(1_000_000))
