"""
Project Euler Problem 35: Circular Primes
https://projecteuler.net/problem=35

How many circular primes (all rotations prime) are there below one million?

Answer: 55
"""


def circular_prime_count(limit: int) -> int:
    sieve = bytearray([1]) * limit
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:: i] = bytearray(len(sieve[i * i:: i]))

    count = 0
    for n in range(2, limit):
        if not sieve[n]:
            continue
        s = str(n)
        if all(sieve[int(s[i:] + s[:i])] for i in range(1, len(s))):
            count += 1
    return count


if __name__ == "__main__":
    print(circular_prime_count(1_000_000))
