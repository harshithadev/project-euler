"""
Project Euler Problem 104: Pandigital Fibonacci Ends
https://projecteuler.net/problem=104

Find the first Fibonacci index whose first nine and last nine digits are both
1-9 pandigital.

Answer: 329468
"""
from math import log10, sqrt

PANDIGITAL = set("123456789")


def pandigital_fibonacci_index() -> int:
    """Track only the final nine digits by recurrence.  For rare pandigital
    tails, Binet logarithms recover the leading nine digits in constant space."""
    modulus = 10 ** 9
    previous, current = 1, 1
    phi = (1 + sqrt(5)) / 2
    log_phi = log10(phi)
    log_sqrt_five = log10(5) / 2
    index = 2
    while True:
        previous, current = current, (previous + current) % modulus
        index += 1
        tail = f"{current:09d}"
        if set(tail) != PANDIGITAL:
            continue
        logarithm = index * log_phi - log_sqrt_five
        leading = int(10 ** (logarithm % 1 + 8))
        if set(str(leading)) == PANDIGITAL:
            return index


if __name__ == "__main__":
    print(pandigital_fibonacci_index())
