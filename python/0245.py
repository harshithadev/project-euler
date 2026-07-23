"""
Project Euler Problem 245: Coresilience
https://projecteuler.net/problem=245

Sum composite n <= 2*10^11 for which (n-phi(n))/(n-1) is a unit fraction.

Answer: 288084712410001
"""
from math import isqrt

from sympy import factorint, isprime, primerange


def divisors_from_factors(factors: dict[int, int]) -> list[int]:
    divisors = [1]
    for prime, exponent in factors.items():
        original = divisors
        powers = [prime ** power for power in range(exponent + 1)]
        divisors = [divisor * power for divisor in original for power in powers]
    return divisors


def integer_root(number: int, exponent: int) -> int:
    root = int(number ** (1 / exponent))
    while (root + 1) ** exponent <= number:
        root += 1
    while root ** exponent > number:
        root -= 1
    return root


def unit_coresilience_numbers(limit: int) -> set[int]:
    prime_list = list(primerange(3, isqrt(limit) + 2))
    solutions: set[int] = set()

    # A valid composite is squarefree.  For n=pq, p<q, the divisor
    # p+q-1 must divide p^2-p+1, which gives every semiprime candidate.
    for prime in prime_list:
        value = prime * prime - prime + 1
        for divisor in divisors_from_factors(factorint(value)):
            if divisor < 2 * prime - 1:
                continue
            other_prime = divisor - prime + 1
            if (
                other_prime > prime
                and prime * other_prime <= limit
                and isprime(other_prime)
            ):
                solutions.add(prime * other_prime)

    maximum_factors = 0
    smallest_product = 1
    for prime in prime_list:
        if smallest_product * prime > limit:
            break
        smallest_product *= prime
        maximum_factors += 1

    def try_final_prime(product: int, totient: int, previous_prime: int) -> None:
        difference = product - totient
        maximum_prime = limit // product
        if difference <= 0 or maximum_prime <= previous_prime:
            return

        # If u=(phi(n)-1)/(n-phi(n)), solving for the final prime r gives
        # r=(totient*(u+1)+1)/(totient-u*difference).  Monotonicity supplies
        # the tight integer bounds below.
        minimum_u = max(
            1,
            (totient * (previous_prime - 1) - 1)
            // (totient + previous_prime * difference)
            + 1,
        )
        maximum_u = min(
            (totient * (maximum_prime - 1) - 1)
            // (totient + maximum_prime * difference),
            (totient - 1) // difference,
        )
        for quotient in range(minimum_u, maximum_u + 1):
            denominator = totient - quotient * difference
            numerator = totient * (quotient + 1) + 1
            if denominator <= 0 or numerator % denominator:
                continue
            final_prime = numerator // denominator
            if (
                final_prime > previous_prime
                and product * final_prime <= limit
                and isprime(final_prime)
            ):
                number = product * final_prime
                phi = totient * (final_prime - 1)
                if (number - 1) % (number - phi) == 0:
                    solutions.add(number)

    def choose_prefix(
        start: int,
        remaining: int,
        product: int,
        totient: int,
        previous_prime: int,
    ) -> None:
        if remaining == 0:
            try_final_prime(product, totient, previous_prime)
            return
        maximum_prime = integer_root(limit // product, remaining + 1)
        for index in range(start, len(prime_list)):
            prime = prime_list[index]
            if prime > maximum_prime:
                break
            choose_prefix(
                index + 1,
                remaining - 1,
                product * prime,
                totient * (prime - 1),
                prime,
            )

    for factor_count in range(3, maximum_factors + 1):
        choose_prefix(0, factor_count - 1, 1, 1, 2)
    return solutions


def unit_coresilience_sum(limit: int) -> int:
    return sum(unit_coresilience_numbers(limit))


if __name__ == "__main__":
    print(unit_coresilience_sum(2 * 10 ** 11))
