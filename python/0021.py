"""
Project Euler Problem 21: Amicable Numbers
https://projecteuler.net/problem=21

Evaluate the sum of all amicable numbers under 10000.

Answer: 31626
"""


def amicable_sum(limit: int) -> int:
    """Sieve proper-divisor sums for the whole range at once, then scan for
    amicable pairs (d(a) = b, d(b) = a, a != b)."""
    d = [0] * limit
    for i in range(1, limit // 2):
        for j in range(2 * i, limit, i):
            d[j] += i
    total = 0
    for a in range(2, limit):
        b = d[a]
        if b != a and b < limit and d[b] == a:
            total += a
    return total


if __name__ == "__main__":
    print(amicable_sum(10_000))
