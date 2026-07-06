"""
Project Euler Problem 37: Truncatable Primes
https://projecteuler.net/problem=37

Find the sum of the only eleven primes that are both left- and
right-truncatable (2, 3, 5, 7 excluded).

Answer: 748317
"""
from sympy import isprime


def truncatable_prime_sum() -> int:
    """Grow right-truncatable primes digit by digit (a small tree), then keep
    those that are also left-truncatable — far smaller than sieving."""
    found = []
    frontier = [2, 3, 5, 7]
    while frontier:
        next_frontier = []
        for p in frontier:
            for d in (1, 3, 7, 9):  # other last digits can't stay prime
                candidate = p * 10 + d
                if isprime(candidate):
                    next_frontier.append(candidate)
                    s = str(candidate)
                    if all(isprime(int(s[i:])) for i in range(1, len(s))):
                        found.append(candidate)
        frontier = next_frontier
    assert len(found) == 11, found
    return sum(found)


if __name__ == "__main__":
    print(truncatable_prime_sum())
