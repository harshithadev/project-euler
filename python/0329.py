"""
Project Euler Problem 329: Prime Frog
https://projecteuler.net/problem=329

Find the probability of hearing PPPPNNPPPNPPNPN.

Answer: 199740353/29386561536000
"""

from fractions import Fraction


def _prime_sieve(limit: int) -> list[bool]:
    is_prime = [True] * (limit + 1)
    is_prime[0:2] = [False, False]
    for prime in range(2, int(limit ** 0.5) + 1):
        if is_prime[prime]:
            is_prime[prime * prime:limit + 1:prime] = (
                [False] * ((limit - prime * prime) // prime + 1)
            )
    return is_prime


def croak_probability(sequence: str, limit: int = 500) -> Fraction:
    is_prime = _prime_sieve(limit)
    weights = [0] + [1] * limit
    denominator = limit

    for position, croak in enumerate(sequence):
        for square in range(1, limit + 1):
            matches = is_prime[square] == (croak == "P")
            weights[square] *= 2 if matches else 1
        denominator *= 3

        if position + 1 == len(sequence):
            break
        moved = [0] * (limit + 1)
        moved[1] = weights[2]
        moved[2] = 2 * weights[1] + weights[3]
        for square in range(3, limit - 1):
            moved[square] = weights[square - 1] + weights[square + 1]
        moved[limit - 1] = weights[limit - 2] + 2 * weights[limit]
        moved[limit] = weights[limit - 1]
        weights = moved
        denominator *= 2

    return Fraction(sum(weights), denominator)


if __name__ == "__main__":
    print(croak_probability("PPPPNNPPPNPPNPN"))
