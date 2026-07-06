"""
Project Euler Problem 3: Largest Prime Factor
https://projecteuler.net/problem=3

Find the largest prime factor of 600851475143.

Answer: 6857
"""


def largest_prime_factor(n: int) -> int:
    """Trial-divide out factors up to sqrt(n), shrinking n as factors are
    removed so the remaining loop bound keeps dropping. O(sqrt(n)) worst
    case, and any leftover n > 1 at the end is itself prime."""
    largest = 1
    factor = 2
    while factor * factor <= n:
        while n % factor == 0:
            largest = factor
            n //= factor
        factor += 1
    if n > 1:
        largest = n
    return largest


if __name__ == "__main__":
    print(largest_prime_factor(600_851_475_143))
