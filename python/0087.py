"""
Project Euler Problem 87: Prime Power Triples
https://projecteuler.net/problem=87

How many numbers below fifty million are the sum of a prime square, prime
cube, and prime fourth power?

Answer: 1097343
"""
from sympy import primerange

LIMIT = 50_000_000


def prime_power_triple_count() -> int:
    primes = list(primerange(2, int(LIMIT ** 0.5) + 1))
    results = set()
    for p in primes:
        p4 = p ** 4
        if p4 >= LIMIT:
            break
        for q in primes:
            q3 = q ** 3
            if p4 + q3 >= LIMIT:
                break
            for r in primes:
                total = p4 + q3 + r * r
                if total >= LIMIT:
                    break
                results.add(total)
    return len(results)


if __name__ == "__main__":
    print(prime_power_triple_count())
