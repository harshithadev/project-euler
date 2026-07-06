"""
Project Euler Problem 10: Summation of Primes
https://projecteuler.net/problem=10

Find the sum of all primes below two million.

Answer: 142913828922
"""


def prime_sum(limit: int) -> int:
    """Sieve of Eratosthenes with bytearray slicing, O(n log log n)."""
    sieve = bytearray([1]) * limit
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:: i] = bytearray(len(sieve[i * i:: i]))
    return sum(i for i in range(limit) if sieve[i])


if __name__ == "__main__":
    print(prime_sum(2_000_000))
