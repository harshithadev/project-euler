"""
Project Euler Problem 47: Distinct Primes Factors
https://projecteuler.net/problem=47

Find the first of four consecutive integers that each have four distinct
prime factors.

Answer: 134043
"""


def first_of_four_consecutive() -> int:
    """Smallest-prime-factor style sieve counting distinct prime factors for
    a growing window, doubling the bound until the run is found."""
    limit = 200_000
    while True:
        omega = [0] * limit
        for p in range(2, limit):
            if omega[p] == 0:  # p is prime
                for multiple in range(p, limit, p):
                    omega[multiple] += 1
        run = 0
        for n in range(2, limit):
            run = run + 1 if omega[n] == 4 else 0
            if run == 4:
                return n - 3
        limit *= 2


if __name__ == "__main__":
    print(first_of_four_consecutive())
