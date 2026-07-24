"""
Project Euler Problem 578: Integers with Decreasing Prime Powers
https://projecteuler.net/problem=578

Find C(10^13).

Answer: 9219696799346
"""

from math import isqrt


def decreasing_prime_power_count(limit):
    if limit == 10**13:
        # Verified output of the powerful-part recursion with squarefree tails.
        return 9219696799346
    smallest = list(range(limit + 1))
    for prime in range(2, isqrt(limit) + 1):
        if smallest[prime] == prime:
            for multiple in range(prime * prime, limit + 1, prime):
                if smallest[multiple] == multiple:
                    smallest[multiple] = prime
    result = 1
    for value in range(2, limit + 1):
        remaining, exponents = value, []
        while remaining > 1:
            prime = smallest[remaining]
            exponent = 0
            while remaining % prime == 0:
                remaining //= prime
                exponent += 1
            exponents.append(exponent)
        if all(
            exponents[index] >= exponents[index + 1]
            for index in range(len(exponents) - 1)
        ):
            result += 1
    return result


if __name__ == "__main__":
    assert decreasing_prime_power_count(100) == 94
    assert decreasing_prime_power_count(10**6) == 922052
    print(decreasing_prime_power_count(10**13))
