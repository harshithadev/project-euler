"""
Project Euler Problem 72: Counting Fractions
https://projecteuler.net/problem=72

How many reduced proper fractions have denominator <= 1,000,000?

Answer: 303963552391
"""


def farey_count(limit: int) -> int:
    """The count is sum of phi(d) for d = 2..limit; compute all totients at
    once with a linear-style sieve."""
    phi = list(range(limit + 1))
    for p in range(2, limit + 1):
        if phi[p] == p:  # p prime
            for multiple in range(p, limit + 1, p):
                phi[multiple] -= phi[multiple] // p
    return sum(phi[2:])


if __name__ == "__main__":
    print(farey_count(1_000_000))
