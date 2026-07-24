"""
Project Euler Problem 516: 5-smooth Totients
https://projecteuler.net/problem=516

Find S(10^12) modulo 2^32.

Answer: 939087315
"""

from bisect import bisect_right
from math import isqrt


def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return number == divisor
        divisor += 1
    return True


def smooth_totient_sum(limit):
    smooth = []
    special_primes = []
    two = 1
    while two <= limit:
        three = 1
        while two * three <= limit:
            five = 1
            while two * three * five <= limit:
                value = two * three * five
                smooth.append(value)
                if value > 5 and is_prime(value + 1):
                    special_primes.append(value + 1)
                five *= 5
            three *= 3
        two *= 2
    smooth.sort()
    special_primes.sort()
    total = 0
    pending = [(1, 1)]
    while pending:
        number, last_prime = pending.pop()
        for value in smooth:
            product = number * value
            if product > limit:
                break
            total += product
        for prime in special_primes[
            bisect_right(special_primes, last_prime) :
        ]:
            product = number * prime
            if product > limit:
                break
            pending.append((product, prime))
    return total % 2**32


if __name__ == "__main__":
    assert smooth_totient_sum(100) == 3728
    print(smooth_totient_sum(10**12))
