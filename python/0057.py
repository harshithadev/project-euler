"""
Project Euler Problem 57: Square Root Convergents
https://projecteuler.net/problem=57

In the first 1000 expansions of the continued fraction for sqrt(2), how
many fractions have a numerator with more digits than the denominator?

Answer: 153
"""


def convergents_with_longer_numerator(expansions: int) -> int:
    """Convergent recurrence: n' = n + 2d, d' = n + d, starting from 3/2."""
    n, d = 3, 2
    count = 0
    for _ in range(expansions):
        if len(str(n)) > len(str(d)):
            count += 1
        n, d = n + 2 * d, n + d
    return count


if __name__ == "__main__":
    print(convergents_with_longer_numerator(1000))
