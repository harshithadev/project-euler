"""
Project Euler Problem 134: Prime Pair Connection
https://projecteuler.net/problem=134

For consecutive primes 5 <= p1 <= 10^6, sum the smallest multiples of p2
whose decimal suffix is p1.

Answer: 18613426663617118
"""
from sympy import primerange


def prime_pair_connection_sum(limit: int) -> int:
    """Write S=p1+k*10^d and solve its divisibility by p2 using one modular
    inverse for each consecutive-prime pair."""
    primes = list(primerange(2, limit + 1000))
    total = 0
    for first, second in zip(primes, primes[1:]):
        if first < 5:
            continue
        if first > limit:
            break
        place = 10 ** len(str(first))
        multiplier = (-first * pow(place, -1, second)) % second
        total += first + multiplier * place
    return total


if __name__ == "__main__":
    print(prime_pair_connection_sum(1_000_000))
