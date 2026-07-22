"""
Project Euler Problem 127: abc-hits
https://projecteuler.net/problem=127

Sum c over all coprime a < b with a+b=c < 120000 and rad(abc) < c.

Answer: 18407904
"""
from math import gcd


def abc_hit_sum(limit: int) -> int:
    """Sieve radicals and consider a in radical order, breaking once even the
    smallest possible rad(b) makes the product too large."""
    radicals = [1] * limit
    radicals[0] = 0
    for prime in range(2, limit):
        if radicals[prime] == 1:
            for multiple in range(prime, limit, prime):
                radicals[multiple] *= prime
    by_radical = sorted((radicals[number], number) for number in range(1, limit))

    total = 0
    for c in range(3, limit):
        radical_c = radicals[c]
        for radical_a, a in by_radical:
            if radical_a * radical_c >= c:
                break
            b = c - a
            if a >= b:
                continue
            if radical_a * radicals[b] * radical_c < c and gcd(a, b) == 1:
                total += c
    return total


if __name__ == "__main__":
    print(abc_hit_sum(120_000))
