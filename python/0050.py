"""
Project Euler Problem 50: Consecutive Prime Sum
https://projecteuler.net/problem=50

Which prime below one million can be written as the sum of the most
consecutive primes?

Answer: 997651
"""
from sympy import isprime, primerange


def longest_consecutive_prime_sum(limit: int) -> int:
    primes = list(primerange(2, limit))
    prefix = [0]
    for p in primes:
        prefix.append(prefix[-1] + p)

    best_len, best_prime = 0, 0
    for start in range(len(primes)):
        # only lengths longer than the current best can improve
        for end in range(start + best_len + 1, len(prefix)):
            s = prefix[end] - prefix[start]
            if s >= limit:
                break
            if isprime(s):
                best_len, best_prime = end - start, s
    return best_prime


if __name__ == "__main__":
    print(longest_consecutive_prime_sum(1_000_000))
