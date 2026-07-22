"""
Project Euler Problem 124: Ordered Radicals
https://projecteuler.net/problem=124

Order 1 <= n <= 100000 by radical and then by n, and find the element at
position 10000.

Answer: 21417
"""


def ordered_radical_element(limit: int, index: int) -> int:
    """A multiplicative sieve applies every distinct prime once to each of
    its multiples, after which tuple sorting implements both ordering keys."""
    radicals = [1] * (limit + 1)
    for prime in range(2, limit + 1):
        if radicals[prime] == 1:
            for multiple in range(prime, limit + 1, prime):
                radicals[multiple] *= prime
    ordered = sorted((radicals[number], number) for number in range(1, limit + 1))
    return ordered[index - 1][1]


if __name__ == "__main__":
    print(ordered_radical_element(100_000, 10_000))
