"""
Project Euler Problem 293: Pseudo-Fortunate Numbers
https://projecteuler.net/problem=293

Sum distinct pseudo-Fortunate numbers for admissible N below 10^9.

Answer: 2209
"""
from sympy import nextprime


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)


def admissible_numbers(limit: int):
    result = []

    def extend(prime_index: int, value: int):
        if prime_index == len(PRIMES):
            return
        value *= PRIMES[prime_index]
        while value < limit:
            result.append(value)
            extend(prime_index + 1, value)
            value *= PRIMES[prime_index]

    extend(0, 1)
    return result


def pseudo_fortunate_sum(limit: int) -> int:
    fortunate = {
        int(nextprime(number + 1) - number)
        for number in admissible_numbers(limit)
    }
    return sum(fortunate)


if __name__ == "__main__":
    print(pseudo_fortunate_sum(1_000_000_000))
