"""
Project Euler Problem 179: Consecutive Positive Divisors
https://projecteuler.net/problem=179

Count n below 10^7 for which n and n+1 have equal divisor counts.

Answer: 986262
"""
from array import array


def consecutive_divisor_counts(limit: int) -> int:
    """Compute divisor counts through `limit` with a linear Euler sieve."""
    divisor_counts = array("H", [0]) * (limit + 1)
    prime_exponents = bytearray(limit + 1)
    primes = array("I")
    total = 0

    for number in range(2, limit + 1):
        if divisor_counts[number] == 0:
            primes.append(number)
            divisor_counts[number] = 2
            prime_exponents[number] = 1
        if number >= 3 and divisor_counts[number] == divisor_counts[number - 1]:
            total += 1

        for prime in primes:
            product = number * prime
            if product > limit:
                break
            if number % prime == 0:
                exponent = prime_exponents[number] + 1
                prime_exponents[product] = exponent
                divisor_counts[product] = (
                    divisor_counts[number] // exponent * (exponent + 1)
                )
                break
            prime_exponents[product] = 1
            divisor_counts[product] = divisor_counts[number] * 2
    return total


if __name__ == "__main__":
    print(consecutive_divisor_counts(10_000_000))
