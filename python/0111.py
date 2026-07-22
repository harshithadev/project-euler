"""
Project Euler Problem 111: Primes with Runs
https://projecteuler.net/problem=111

For every digit d, sum the ten-digit primes containing the maximum possible
number of repeated copies of d, then add those ten sums.

Answer: 612407567715
"""
from itertools import combinations, product

from sympy import isprime


def prime_run_sum(length: int) -> int:
    """For each repeated digit, increase the number of replacement positions
    until primes appear; no cases with fewer repeats then need consideration."""
    grand_total = 0
    for repeated in range(10):
        for replacement_count in range(length + 1):
            found = set()
            for positions in combinations(range(length), replacement_count):
                for replacements in product(range(10), repeat=replacement_count):
                    if repeated in replacements:
                        continue
                    digits = [repeated] * length
                    for position, replacement in zip(positions, replacements):
                        digits[position] = replacement
                    if digits[0] == 0:
                        continue
                    number = 0
                    for digit in digits:
                        number = 10 * number + digit
                    if isprime(number):
                        found.add(number)
            if found:
                grand_total += sum(found)
                break
    return grand_total


if __name__ == "__main__":
    print(prime_run_sum(10))
